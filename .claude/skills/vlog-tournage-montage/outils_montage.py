#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
outils_montage.py : trois outils pour monter une vidéo d'images sur une musique.

  temps     trouve le tempo et les temps (battements) d'une musique
  monter    assemble des plans, chaque coupe posée sur un temps de la musique
  controle  mesure un montage fini et signale ce qui cloche

Besoins : ffmpeg, ffprobe, numpy. Rien n'est envoyé sur Internet.
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np

FREQ = 22050      # fréquence de travail pour l'analyse du son
PAS = 256         # pas d'analyse (11,6 ms)
FENETRE = 1024
IMAGES_PAR_S = FREQ / PAS
DECALAGE = 0.034   # retard entre le début d'analyse d'une tranche et l'attaque qu'elle révèle (calé sur des essais)
EXT_VIDEO = (".mp4", ".mov", ".mkv", ".m4v", ".avi", ".webm", ".mts")
EXT_IMAGE = (".jpg", ".jpeg", ".png", ".webp")
FORMATS = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080), "4:5": (1080, 1350)}


def stop(message):
    print("ERREUR : " + message, file=sys.stderr)
    sys.exit(1)


def lancer(cmd, capture=True):
    r = subprocess.run(cmd, capture_output=capture, text=False)
    if r.returncode != 0:
        fin = (r.stderr or b"").decode("utf-8", "replace")[-800:]
        stop("la commande a échoué : " + " ".join(cmd[:6]) + " …\n" + fin)
    return r


def infos(chemin):
    """Renvoie les informations utiles d'un fichier (durée, taille, cadence, présence de son)."""
    r = lancer(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", chemin])
    d = json.loads(r.stdout.decode("utf-8", "replace"))
    video = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    son = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
    duree = float(d.get("format", {}).get("duration") or 0)
    res = {"duree": duree, "son": son is not None, "video": video is not None}
    if video:
        largeur, hauteur = int(video.get("width", 0)), int(video.get("height", 0))
        rotation = 0
        for cote in video.get("side_data_list", []) or []:
            if "rotation" in cote:
                rotation = int(cote["rotation"])
        if abs(rotation) in (90, 270):
            largeur, hauteur = hauteur, largeur
        num, _, den = (video.get("avg_frame_rate") or "0/1").partition("/")
        cadence = float(num) / float(den) if float(den or 0) else 0.0
        res.update({"largeur": largeur, "hauteur": hauteur, "cadence": cadence})
    return res


# ---------------------------------------------------------------- analyse du son

def lire_son(chemin, debut=None, duree=None):
    cmd = ["ffmpeg", "-v", "error"]
    if debut:
        cmd += ["-ss", str(debut)]
    cmd += ["-i", chemin]
    if duree:
        cmd += ["-t", str(duree)]
    cmd += ["-vn", "-ac", "1", "-ar", str(FREQ), "-f", "s16le", "-"]
    brut = lancer(cmd).stdout
    return np.frombuffer(brut, dtype=np.int16).astype(np.float32) / 32768.0


def _bandes():
    """Regroupe les 513 fréquences en bandes de largeur croissante (comme l'oreille)."""
    bords = np.unique(np.round(np.geomspace(1, FENETRE // 2, 41)).astype(int))
    freqs = np.fft.rfftfreq(FENETRE, 1.0 / FREQ)
    centres = np.array([freqs[bords[i]:bords[i + 1]].mean() for i in range(len(bords) - 1)])
    return bords, centres


def _normaliser(flux):
    largeur = int(0.5 * IMAGES_PAR_S) | 1
    noyau = np.ones(largeur, dtype=np.float32) / largeur
    flux = np.maximum(flux - np.convolve(flux, noyau, mode="same"), 0)
    ecart = float(flux.std())
    return flux / ecart if ecart > 0 else flux


def enveloppe_attaques(x):
    """Force des attaques sonores au fil du temps : (toutes fréquences, graves seulement)."""
    n = 1 + max(0, (len(x) - FENETRE)) // PAS
    if n < 50:
        stop("le son est trop court pour être analysé.")
    fen = np.hanning(FENETRE).astype(np.float32)
    bords, centres = _bandes()
    graves = centres < 200.0
    tout = np.zeros(n, dtype=np.float32)
    bas = np.zeros(n, dtype=np.float32)
    precedent = None
    bloc = 2000
    for d in range(0, n, bloc):
        f = min(n, d + bloc)
        idx = np.arange(FENETRE)[None, :] + PAS * np.arange(d, f)[:, None]
        mag = np.abs(np.fft.rfft(x[idx] * fen, axis=1)).astype(np.float32)
        bandes = np.stack([mag[:, bords[i]:bords[i + 1]].mean(axis=1) for i in range(len(bords) - 1)], axis=1)
        spectre = np.log1p(20.0 * bandes)
        if precedent is not None:
            diff = np.maximum(np.diff(np.vstack([precedent[None, :], spectre]), axis=0), 0)
            tout[d:f] = diff.sum(axis=1)
            bas[d:f] = diff[:, graves].sum(axis=1)
        else:
            diff = np.maximum(np.diff(spectre, axis=0), 0)
            tout[d + 1:f] = diff.sum(axis=1)
            bas[d + 1:f] = diff[:, graves].sum(axis=1)
        precedent = spectre[-1]
    return _normaliser(tout), _normaliser(bas)


def estimer_periode(env, bpm_min=80.0, bpm_max=160.0):
    """Période du temps en pas d'analyse.

    Autocorrélation de l'enveloppe, notée en « peigne » : la bonne période se répète aussi
    à 2, 4 et 8 fois sa durée (une mesure, puis deux mesures de 4 temps). Sans cela, sur les
    rythmes pointés (rap, afro, reggaeton), on trouve souvent les deux tiers du vrai tempo.
    Réglé sur 14 vidéos réelles dont le tempo était connu par la grille de leurs coupes.
    """
    e = env - env.mean()
    n = len(e)
    taille = 1 << int(math.ceil(math.log2(2 * n)))
    spectre = np.fft.rfft(e, taille)
    auto = np.fft.irfft(spectre * np.conj(spectre))[:n]
    auto = auto / (auto[0] + 1e-9)
    lag_min = IMAGES_PAR_S * 60.0 / bpm_max
    lag_max = IMAGES_PAR_S * 60.0 / bpm_min
    if lag_max >= 0.5 * n or lag_max <= lag_min:
        stop("le son est trop court pour trouver un tempo.")
    multiples = [m for m in (1, 2, 4, 8) if m * lag_max < 0.5 * n]
    periodes = np.arange(lag_min, lag_max, 0.05)
    positions = np.arange(n)
    note = np.zeros(len(periodes))
    for m in multiples:
        note += np.interp(periodes * m, positions, auto)
    note /= len(multiples)
    return float(periodes[int(np.argmax(note))])


def suivre_temps(env, periode, raideur=100.0):
    """Suivi des temps par programmation dynamique (méthode d'Ellis)."""
    n = len(env)
    sigma = max(1.0, periode / 32.0)
    demi = int(3 * sigma)
    noyau = np.exp(-0.5 * (np.arange(-demi, demi + 1) / sigma) ** 2)
    local = np.convolve(env, noyau / noyau.sum(), mode="same")
    score = local.copy()
    prec = -np.ones(n, dtype=np.int64)
    recul_max = int(round(2 * periode))
    recul_min = max(1, int(round(periode / 2)))
    reculs = np.arange(recul_min, recul_max + 1)
    penalite = -raideur * (np.log(reculs / periode)) ** 2
    for t in range(recul_min, n):
        cand = t - reculs
        ok = cand >= 0
        if not ok.any():
            continue
        vals = score[cand[ok]] + penalite[ok]
        j = int(np.argmax(vals))
        if vals[j] > 0:
            score[t] = local[t] + vals[j]
            prec[t] = cand[ok][j]
    debut_fin = max(0, n - int(round(periode)) - 1)
    t = debut_fin + int(np.argmax(score[debut_fin:]))
    temps = []
    while t >= 0:
        temps.append(t)
        t = int(prec[t])
    return np.array(temps[::-1], dtype=np.int64)


def _force_autour(env, positions, rayon=3):
    n = len(env)
    return float(np.mean([env[max(0, p - rayon):min(n, p + rayon + 1)].max() for p in positions])) if len(positions) else 0.0


def trouver_temps(chemin, debut=None, duree=None, bpm_min=80.0, bpm_max=160.0):
    """Renvoie (bpm, liste des temps en secondes, durée analysée)."""
    x = lire_son(chemin, debut, duree)
    tout, bas = enveloppe_attaques(x)
    env = tout + bas          # les graves (grosse caisse, basse) comptent double
    periode = estimer_periode(env, bpm_min, bpm_max)
    idx = suivre_temps(env, periode)
    # si les graves tombent plutôt entre les temps trouvés, on décale d'un demi-temps
    if len(idx) >= 8:
        milieux = ((idx[:-1] + idx[1:]) // 2).astype(np.int64)
        if _force_autour(bas, milieux) > 1.5 * _force_autour(bas, idx) and _force_autour(bas, milieux) > 0.5:
            idx = suivre_temps(env + 2.0 * bas, periode)
            milieux2 = ((idx[:-1] + idx[1:]) // 2).astype(np.int64)
            if _force_autour(bas, milieux2) > 1.5 * _force_autour(bas, idx):
                idx = milieux
    # on écarte les temps du début et de la fin où il n'y a pas de musique
    energie = np.sqrt(np.convolve(x ** 2, np.ones(FREQ // 2) / (FREQ // 2), mode="same"))
    seuil = 0.05 * float(np.percentile(energie, 95))
    garde = [i for i in idx if energie[min(len(energie) - 1, int(i * PAS + FENETRE // 2))] > seuil]
    temps = [round(i * PAS / FREQ + DECALAGE + (debut or 0.0), 3) for i in garde]
    if len(temps) >= 4:
        # pente de la droite « instant du temps = rang x période » : plus précis que l'écart entre deux temps
        ecarts = np.diff(temps)
        normaux = np.abs(ecarts - np.median(ecarts)) < 0.2 * np.median(ecarts)
        bpm = 60.0 / float(ecarts[normaux].mean()) if normaux.any() else 60.0 / float(np.median(ecarts))
    else:
        bpm = 60.0 * IMAGES_PAR_S / periode
    return bpm, temps, len(x) / FREQ


# ---------------------------------------------------------------- commande : temps

def cmd_temps(a):
    bpm, temps, duree = trouver_temps(a.musique, bpm_min=a.bpm_min, bpm_max=a.bpm_max)
    sortie = a.sortie or (os.path.splitext(a.musique)[0] + ".temps.json")
    with open(sortie, "w", encoding="utf-8") as f:
        json.dump({"fichier": os.path.basename(a.musique), "bpm": round(bpm, 1), "duree": round(duree, 2),
                   "temps": temps}, f, ensure_ascii=False, indent=1)
    print(f"Tempo : {bpm:.1f} battements par minute (un temps toutes les {60 / bpm:.2f} s)")
    print(f"Temps trouvés : {len(temps)} sur {duree:.1f} s de musique")
    print("Premiers temps (s) : " + ", ".join(f"{t:.2f}" for t in temps[:12]))
    print("Repères : 1 temps = %.2f s ; 2 temps = %.2f s ; 4 temps = %.2f s" % (60 / bpm, 120 / bpm, 240 / bpm))
    print("Fichier écrit : " + sortie)
    print("À vérifier à l'oreille. Le tempo est cherché entre %d et %d : une musique plus lente ou plus rapide" % (a.bpm_min, a.bpm_max))
    print("sortira au double ou à la moitié (les coupes restent en rythme). Réglage : --bpm-min et --bpm-max.")


# ---------------------------------------------------------------- commande : monter

def lister_plans(entrees):
    plans = []
    for e in entrees:
        if os.path.isdir(e):
            for nom in sorted(os.listdir(e)):
                if nom.lower().endswith(EXT_VIDEO + EXT_IMAGE):
                    plans.append(os.path.join(e, nom))
        elif os.path.isfile(e):
            plans.append(e)
        else:
            stop("plan introuvable : " + e)
    if not plans:
        stop("aucun plan (vidéo ou image) trouvé.")
    return plans


def cmd_monter(a):
    if a.format not in FORMATS:
        stop("format inconnu. Choix : " + ", ".join(FORMATS))
    largeur, hauteur = FORMATS[a.format]
    plans = lister_plans(a.plans)
    bpm, temps, duree_musique = trouver_temps(a.musique, bpm_min=a.bpm_min, bpm_max=a.bpm_max)
    temps = [t for t in temps if t >= a.debut_musique]
    if len(temps) < 3:
        stop("pas assez de temps trouvés dans la musique à partir de cet instant.")
    try:
        motif = [int(v) for v in str(a.motif or a.temps_par_plan).split(",")]
    except ValueError:
        stop("--motif attend des nombres entiers séparés par des virgules, par exemple 2,2,1,1,4")
    if any(v < 1 for v in motif):
        stop("chaque plan doit durer au moins 1 temps.")
    # instants de coupe, tous posés sur un temps
    coupes, i, k = [temps[0]], 0, 0
    while len(coupes) <= len(plans):
        i += motif[k % len(motif)]
        k += 1
        if i >= len(temps):
            break
        if a.duree and temps[i] - coupes[0] > a.duree + 1e-6:
            break
        coupes.append(temps[i])
    nb = len(coupes) - 1
    if nb < 1:
        stop("la musique est trop courte pour poser un seul plan.")
    if nb < len(plans):
        print(f"Attention : seulement {nb} plans sur {len(plans)} tiennent dans la durée disponible.")
    # frontières en nombre d'images, sans dérive
    bornes = [int(round((c - coupes[0]) * a.cadence)) for c in coupes]
    if a.cadrage == "remplir":
        filtre_image = (f"scale={largeur}:{hauteur}:force_original_aspect_ratio=increase,"
                        f"crop={largeur}:{hauteur}")
    else:
        filtre_image = (f"scale={largeur}:{hauteur}:force_original_aspect_ratio=decrease,"
                        f"pad={largeur}:{hauteur}:(ow-iw)/2:(oh-ih)/2")
    dossier = tempfile.mkdtemp(prefix="montage_")
    rapport = []
    try:
        morceaux = []
        for n in range(nb):
            plan = plans[n]
            images = bornes[n + 1] - bornes[n]
            besoin = images / a.cadence
            est_image = plan.lower().endswith(EXT_IMAGE)
            inf = {"duree": 0, "son": False} if est_image else infos(plan)
            if est_image:
                depart = 0.0
                entree = ["-loop", "1", "-t", f"{besoin + 1:.3f}", "-i", plan]
            else:
                dispo = inf["duree"]
                if a.prendre == "debut" or dispo <= besoin:
                    depart = 0.0
                elif a.prendre == "fin":
                    depart = max(0.0, dispo - besoin - 0.05)
                else:
                    depart = max(0.0, (dispo - besoin) / 2)
                entree = ["-ss", f"{depart:.3f}", "-i", plan]
            garder_son = (not est_image) and inf["son"] and a.son_des_plans > 0
            filtre_v = (f"[0:v]{filtre_image},fps={a.cadence},setsar=1,format=yuv420p,"
                        f"tpad=stop_mode=clone:stop_duration=30,trim=end_frame={images},setpts=PTS-STARTPTS[v]")
            if garder_son:
                filtre_a = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={a.son_des_plans},"
                            f"apad,atrim=duration={besoin:.6f},asetpts=PTS-STARTPTS[a]")
                cmd = ["ffmpeg", "-v", "error", "-y"] + entree
            else:
                filtre_a = f"[1:a]atrim=duration={besoin:.6f},asetpts=PTS-STARTPTS[a]"
                cmd = ["ffmpeg", "-v", "error", "-y"] + entree + ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            sortie = os.path.join(dossier, f"m{n:04d}.mkv")
            cmd += ["-filter_complex", filtre_v + ";" + filtre_a, "-map", "[v]", "-map", "[a]",
                    "-frames:v", str(images), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                    "-c:a", "pcm_s16le", sortie]
            lancer(cmd)
            morceaux.append(sortie)
            court = (not est_image) and inf["duree"] < besoin - 0.04
            rapport.append((n + 1, os.path.basename(plan), coupes[n] - coupes[0], besoin, depart, court))
        liste = os.path.join(dossier, "liste.txt")
        with open(liste, "w", encoding="utf-8") as f:
            for m in morceaux:
                f.write("file '" + m.replace("'", "'\\''") + "'\n")
        total = bornes[nb] / a.cadence
        fondu = min(0.6, total / 4)
        filtre = (f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={a.volume_musique},"
                  f"afade=t=out:st={total - fondu:.3f}:d={fondu:.3f}[m];"
                  f"[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]")
        sortie = a.sortie or "montage.mp4"
        lancer(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste,
                "-ss", f"{coupes[0]:.3f}", "-t", f"{total:.3f}", "-i", a.musique,
                "-filter_complex", filtre, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{total:.3f}", sortie])
    finally:
        shutil.rmtree(dossier, ignore_errors=True)
    base = os.path.splitext(sortie)[0]
    with open(base + ".plan.json", "w", encoding="utf-8") as f:
        json.dump({"musique": os.path.basename(a.musique), "bpm": round(bpm, 1),
                   "debut_dans_la_musique": coupes[0], "format": a.format, "cadence": a.cadence,
                   "plans": [{"numero": n, "fichier": nom, "debut": round(d, 3), "duree": round(b, 3),
                              "pris_a_partir_de": round(dep, 3), "trop_court": bool(c)}
                             for n, nom, d, b, dep, c in rapport]}, f, ensure_ascii=False, indent=1)
    print(f"Tempo : {bpm:.1f} battements par minute. Format {a.format} ({largeur} x {hauteur}), {a.cadence} images/s.")
    for n, nom, d, b, dep, c in rapport:
        note = "  (plan trop court : dernière image figée)" if c else ""
        print(f"  plan {n:2d}  à {d:6.2f} s  pendant {b:4.2f} s  {nom}{note}")
    print(f"Durée totale : {total:.2f} s, {nb} plans, {total / nb:.2f} s par plan en moyenne.")
    print("Fichier monté : " + sortie)
    print("Plan écrit : " + base + ".plan.json")
    print("C'est une maquette : la regarder en entier, puis ajuster l'ordre, les durées et les bruitages.")


# ---------------------------------------------------------------- commande : controle

def sortie_filtre(chemin, options):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", chemin] + options + ["-f", "null", "-"],
                       capture_output=True)
    return r.stderr.decode("utf-8", "replace")


def trouver_coupes(chemin, seuil):
    texte = sortie_filtre(chemin, ["-an", "-vf", f"scale=320:-2,select='gt(scene,{seuil})',showinfo"])
    return [float(v) for v in re.findall(r"pts_time:([0-9.]+)", texte)]


def horo(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def cmd_controle(a):
    inf = infos(a.video)
    if not inf["video"]:
        stop("ce fichier ne contient pas d'image.")
    lignes, alertes = [], []
    duree = inf["duree"]
    largeur, hauteur, cadence = inf["largeur"], inf["hauteur"], inf["cadence"]
    sens = "vertical" if hauteur > largeur else ("carré" if hauteur == largeur else "horizontal")
    lignes.append(f"Fichier : {os.path.basename(a.video)}")
    lignes.append(f"Durée : {duree:.1f} s. Image : {largeur} x {hauteur} ({sens}), {cadence:.2f} images/s.")
    if a.plateforme in ("tiktok", "reels", "shorts"):
        if sens != "vertical":
            alertes.append(f"Format {sens} : pour TikTok, Reels et Shorts, le standard est le vertical 9:16 (1080 x 1920).")
        elif min(largeur, hauteur) < 1080:
            alertes.append("Définition sous 1080 x 1920 : la plateforme va agrandir l'image.")
    elif a.plateforme == "youtube" and sens != "horizontal":
        alertes.append(f"Format {sens} : pour une vidéo YouTube classique, le standard est l'horizontal 16:9.")
    if cadence and min(abs(cadence - c) for c in (24, 25, 30, 50, 60)) > 0.6:
        alertes.append(f"Cadence inhabituelle ({cadence:.2f} images/s).")

    coupes = [c for c in trouver_coupes(a.video, a.seuil) if 0.15 < c < duree - 0.15]
    bornes = [0.0] + coupes + [duree]
    plans = np.diff(bornes)
    lignes.append(f"Plans : {len(plans)} ({len(coupes)} coupe{'s' if len(coupes) > 1 else ''} détectée{'s' if len(coupes) > 1 else ''}, sensibilité {a.seuil}).")
    if len(plans) > 1:
        lignes.append(f"Durée d'un plan : moyenne {plans.mean():.2f} s, médiane {np.median(plans):.2f} s, "
                      f"le plus court {plans.min():.2f} s, le plus long {plans.max():.2f} s.")
        longs = [(bornes[i], plans[i]) for i in range(len(plans)) if plans[i] > a.plan_long]
        for d, p in longs[:8]:
            alertes.append(f"Plan long de {p:.1f} s à partir de {horo(d)} : vérifier qu'il se passe quelque chose à l'image.")
        if coupes and coupes[0] > 3.0:
            alertes.append(f"Première coupe à {coupes[0]:.1f} s : les 3 premières secondes doivent déjà accrocher.")
    else:
        lignes.append("Un seul plan détecté (plan séquence, ou coupes trop douces pour la détection).")

    if inf["son"]:
        texte = sortie_filtre(a.video, ["-vn", "-af", "loudnorm=print_format=json"])
        m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", texte, re.S)
        if m:
            mesure = json.loads(m.group(0))
            niveau, crete = float(mesure["input_i"]), float(mesure["input_tp"])
            lignes.append(f"Son : niveau moyen {niveau:.1f} LUFS, crête {crete:.1f} dBTP, "
                          f"écart fort/faible {float(mesure['input_lra']):.1f} LU.")
            if niveau < -19:
                alertes.append(f"Son faible ({niveau:.1f} LUFS). Repère pour les réseaux : entre -16 et -13 LUFS.")
            elif niveau > -11:
                alertes.append(f"Son très fort ({niveau:.1f} LUFS) : risque d'écrasement. Repère : entre -16 et -13 LUFS.")
            if crete > -0.1:
                alertes.append(f"Crête à {crete:.1f} dBTP : le son sature peut-être. Viser -1 dBTP au plus.")
        texte = sortie_filtre(a.video, ["-vn", "-af", f"silencedetect=noise=-38dB:d={a.blanc}"])
        debuts = [float(v) for v in re.findall(r"silence_start: ([0-9.\-]+)", texte)]
        durees = [float(v) for v in re.findall(r"silence_duration: ([0-9.]+)", texte)]
        blancs = list(zip(debuts, durees))
        lignes.append(f"Blancs dans le son (plus de {a.blanc} s) : {len(blancs)}.")
        for d, p in blancs[:8]:
            alertes.append(f"Blanc de {p:.1f} s dans le son à {horo(max(0, d))}.")
    else:
        lignes.append("Son : aucun.")
        alertes.append("La vidéo n'a pas de son.")

    texte = sortie_filtre(a.video, ["-an", "-vf", "scale=320:-2,blackdetect=d=0.25:pix_th=0.10"])
    noirs = re.findall(r"black_start:([0-9.]+) black_end:([0-9.]+)", texte)
    lignes.append(f"Passages noirs : {len(noirs)}.")
    for d, f in noirs[:5]:
        alertes.append(f"Image noire de {horo(float(d))} à {horo(float(f))} : voulu ?")

    source_temps = a.musique or (a.video if inf["son"] else None)
    if source_temps and len(coupes) >= 4:
        try:
            if a.musique:
                bpm, temps, _ = trouver_temps(a.musique, bpm_min=a.bpm_min, bpm_max=a.bpm_max)
                temps = [t - a.debut_musique for t in temps]
            else:
                bpm, temps, _ = trouver_temps(a.video, bpm_min=a.bpm_min, bpm_max=a.bpm_max)
            temps = np.array(temps)
            if len(temps) >= 4:
                periode = 60.0 / bpm
                demis = np.sort(np.concatenate([temps, temps[:-1] + np.diff(temps) / 2]))
                dans = [c for c in coupes if temps[0] - periode <= c <= temps[-1] + periode]
                if dans:
                    sur_temps = np.mean([np.min(np.abs(temps - c)) <= a.tolerance for c in dans])
                    sur_demi = np.mean([np.min(np.abs(demis - c)) <= a.tolerance for c in dans])
                    hasard = min(1.0, 2 * a.tolerance / periode)
                    hasard_demi = min(1.0, 4 * a.tolerance / periode)
                    origine = "la musique fournie" if a.musique else "le son de la vidéo (moins précis s'il y a une voix)"
                    lignes.append(f"Rythme : tempo {bpm:.0f} battements par minute, mesuré sur {origine}.")
                    lignes.append(f"Coupes posées sur un temps : {100 * sur_temps:.0f} % "
                                  f"(au hasard on aurait environ {100 * hasard:.0f} %). "
                                  f"Sur un temps ou un demi-temps : {100 * sur_demi:.0f} % "
                                  f"(hasard : {100 * hasard_demi:.0f} %).")
                    if sur_demi < min(0.95, hasard_demi + 0.15):
                        alertes.append("Les coupes ne suivent pas nettement le rythme de la musique : les recaler sur les temps.")
        except SystemExit:
            lignes.append("Rythme : tempo non mesurable sur ce son.")

    lignes.append("")
    if alertes:
        lignes.append("À VÉRIFIER :")
        lignes += [" - " + x for x in alertes]
    else:
        lignes.append("Aucune alerte automatique.")
    lignes.append("")
    lignes.append("Ce contrôle ne remplace pas le visionnage : accroche, histoire, bruitages, couleurs,")
    lignes.append("sous-titres et droits de la musique se vérifient en regardant la vidéo en entier.")
    texte = "\n".join(lignes)
    print(texte)
    if not a.sans_fichier:
        sortie = os.path.splitext(a.video)[0] + ".controle.txt"
        with open(sortie, "w", encoding="utf-8") as f:
            f.write(texte + "\n")
        print("\nRapport écrit : " + sortie)


# ---------------------------------------------------------------- lancement

def main():
    for outil in ("ffmpeg", "ffprobe"):
        if not shutil.which(outil):
            stop(outil + " est introuvable. Installer ffmpeg (gratuit) puis relancer.")
    p = argparse.ArgumentParser(description="Outils de montage sur musique : temps, monter, controle.")
    sous = p.add_subparsers(dest="commande", required=True)

    t = sous.add_parser("temps", help="trouver le tempo et les temps d'une musique")
    t.add_argument("musique")
    t.add_argument("--sortie", help="fichier .json à écrire")
    t.set_defaults(fonction=cmd_temps)

    m = sous.add_parser("monter", help="assembler des plans sur les temps d'une musique")
    m.add_argument("--musique", required=True)
    m.add_argument("--plans", required=True, nargs="+", help="dossier(s) ou fichiers, pris dans l'ordre des noms")
    m.add_argument("--format", default="9:16", help="9:16, 16:9, 1:1 ou 4:5")
    m.add_argument("--temps-par-plan", type=int, default=2, help="nombre de temps par plan")
    m.add_argument("--motif", help="suite de durées en temps, répétée : par exemple 2,2,1,1,4")
    m.add_argument("--debut-musique", type=float, default=0.0, help="instant de départ dans la musique (s)")
    m.add_argument("--duree", type=float, help="durée maximale du montage (s)")
    m.add_argument("--prendre", choices=("milieu", "debut", "fin"), default="milieu",
                   help="partie de chaque plan à garder")
    m.add_argument("--cadrage", choices=("remplir", "adapter"), default="remplir",
                   help="remplir = recadrer au centre ; adapter = bandes noires")
    m.add_argument("--son-des-plans", type=float, default=0.0, help="volume du son d'origine des plans (0 = coupé)")
    m.add_argument("--volume-musique", type=float, default=1.0)
    m.add_argument("--cadence", type=int, default=30, help="images par seconde")
    m.add_argument("--sortie", help="fichier vidéo à écrire")
    m.set_defaults(fonction=cmd_monter)

    c = sous.add_parser("controle", help="mesurer un montage fini")
    c.add_argument("video")
    c.add_argument("--musique", help="la musique seule, pour un contrôle du rythme plus précis")
    c.add_argument("--debut-musique", type=float, default=0.0,
                   help="instant de la musique qui correspond au début de la vidéo (s)")
    c.add_argument("--plateforme", choices=("tiktok", "reels", "shorts", "youtube", "aucune"), default="tiktok")
    c.add_argument("--seuil", type=float, default=0.30, help="sensibilité de détection des coupes (0.2 à 0.5)")
    c.add_argument("--tolerance", type=float, default=0.09, help="écart accepté entre une coupe et un temps (s)")
    c.add_argument("--plan-long", type=float, default=5.0, help="durée à partir de laquelle un plan est signalé (s)")
    c.add_argument("--blanc", type=float, default=0.8, help="durée à partir de laquelle un blanc est signalé (s)")
    c.add_argument("--sans-fichier", action="store_true", help="ne pas écrire le rapport dans un fichier")
    c.set_defaults(fonction=cmd_controle)

    for q in (t, m, c):
        q.add_argument("--bpm-min", type=float, default=80.0, help="tempo le plus lent accepté")
        q.add_argument("--bpm-max", type=float, default=160.0, help="tempo le plus rapide accepté")
    a = p.parse_args()
    for nom in ("musique", "video"):
        chemin = getattr(a, nom, None)
        if chemin and not os.path.isfile(chemin):
            stop("fichier introuvable : " + chemin)
    a.fonction(a)


if __name__ == "__main__":
    main()
