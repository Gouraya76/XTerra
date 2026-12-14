#!/usr/bin/env python3
"""Montage automatique d'une prise face caméra, méthode « reprise ».

Au tournage : une seule prise continue. Quand on se trompe : silence, dire
« reprise », silence, puis redire la phrase entière depuis son début.
Ce script transcrit la prise (Whisper, instant de chaque mot), retire chaque
phrase ratée (du début de la phrase jusqu'au mot « reprise »), raccourcit les
blancs, puis fabrique la vidéo coupée, un rapport des coupes à réécouter et,
si demandé, les sous-titres de la vidéo finale.

Exemples :
  python3 monter_prise.py prise.mp4
  python3 monter_prise.py prise.mp4 --srt --silence 0.5
  python3 monter_prise.py prise.mp4 --plan-seulement      (ne fabrique pas la vidéo)

Besoins : ffmpeg, et « pip install faster-whisper » (gratuit, tourne sans carte graphique).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import wave


def normaliser(mot):
    return re.sub(r"[^\w]", "", mot.lower(), flags=re.UNICODE)


def transcrire(chemin_wav, modele, langue):
    try:
        import numpy as np
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("Il manque faster-whisper : pip install faster-whisper")
    w = wave.open(chemin_wav)
    audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    m = WhisperModel(modele, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    segments, _ = m.transcribe(audio, language=langue, beam_size=5, word_timestamps=True,
                               vad_filter=True, condition_on_previous_text=False)
    mots, phrases = [], []
    for s in segments:
        phrases.append({"debut": s.start, "fin": s.end, "texte": s.text.strip()})
        for x in s.words or []:
            if normaliser(x.word):
                mots.append({"brut": x.word.strip(), "n": normaliser(x.word), "debut": x.start, "fin": x.end})
    return mots, phrases, len(audio) / 16000, audio


def silences_reels(audio, duree_min=0.2):
    """Blancs mesurés sur le son lui-même (les horaires de Whisper débordent souvent sur les silences)."""
    import numpy as np
    pas = 320  # 20 ms à 16 kHz
    n = len(audio) // pas
    if n == 0:
        return []
    rms = np.sqrt((audio[:n * pas].reshape(n, pas) ** 2).mean(axis=1))
    bruit, voix = np.percentile(rms, 10), np.percentile(rms, 90)
    seuil = bruit + 0.12 * (voix - bruit)
    blancs, debut = [], None
    for i, calme in enumerate(rms < seuil):
        if calme and debut is None:
            debut = i
        if not calme and debut is not None:
            if (i - debut) * 0.02 >= duree_min:
                blancs.append((debut * 0.02, i * 0.02))
            debut = None
    if debut is not None and (n - debut) * 0.02 >= duree_min:
        blancs.append((debut * 0.02, n * 0.02))
    return blancs


def recaler_mots(mots, blancs):
    """Retire des bords de chaque mot la partie qui est en réalité du silence."""
    for m in mots:
        for a, b in blancs:
            if b <= m["debut"] or a >= m["fin"]:
                continue
            if a <= m["debut"] < b:                      # le mot commence dans un blanc
                m["debut"] = min(b, m["fin"] - 0.05)
            elif a < m["fin"] <= b:                      # le mot finit dans un blanc
                m["fin"] = max(a, m["debut"] + 0.05)
            elif b - a >= 0.3:                           # blanc au milieu : garder le côté le plus long
                if a - m["debut"] >= m["fin"] - b:
                    m["fin"] = max(a, m["debut"] + 0.05)
                else:
                    m["debut"] = min(b, m["fin"] - 0.05)
    return mots


def trouver_coupes(mots, mot_cle, pause_mot, coupure_phrase):
    """Renvoie les mots à retirer et la liste des coupes : (i_debut, i_fin, raison)."""
    cles = {normaliser(mot_cle), normaliser(mot_cle) + "s"}
    retire = [False] * len(mots)
    coupes = []
    for i, m in enumerate(mots):
        if m["n"] not in cles:
            continue
        avant = m["debut"] - mots[i - 1]["fin"] if i > 0 else 9
        apres = mots[i + 1]["debut"] - m["fin"] if i + 1 < len(mots) else 9
        isole = avant >= pause_mot or apres >= pause_mot
        suite = [x["n"] for x in mots[i + 1:i + 6] if x["n"] not in cles][:3]
        debut = None
        if len(suite) >= 2:
            for j in range(i - 1, max(-1, i - 80), -1):
                if retire[j]:
                    break
                fenetre = [x["n"] for x in mots[j:j + len(suite)]]
                pareils = sum(1 for a, b in zip(fenetre, suite) if a == b)
                if fenetre[0] == suite[0] and pareils >= 2 and j + len(suite) <= i + 1:
                    debut, raison = j, "phrase redite reconnue"
                    break
        if debut is None:
            if not isole:
                continue      # le mot fait partie d'une phrase normale (« la reprise économique »)
            # pas de phrase jumelle : on remonte au début de la phrase en cours
            j = i
            while j > 0 and not retire[j - 1]:
                fin_phrase = mots[j - 1]["brut"][-1:] in ".?!…" and j < i
                if fin_phrase or (j < i and mots[j]["debut"] - mots[j - 1]["fin"] >= coupure_phrase):
                    break
                j -= 1
            debut, raison = j, "début de phrase estimé, à réécouter"
        for k in range(debut, i + 1):
            retire[k] = True
        coupes.append((debut, i, raison))
    return retire, coupes


def construire_segments(mots, retire, duree, silence_max, pause_gardee, marge):
    """Tranches de temps à garder, sans les phrases ratées ni les longs blancs."""
    bord = max(marge, pause_gardee / 2)
    segs, i, n = [], 0, len(mots)
    while i < n:
        if retire[i]:
            i += 1
            continue
        j = i
        while j + 1 < n and not retire[j + 1] and mots[j + 1]["debut"] - mots[j]["fin"] <= silence_max:
            j += 1
        debut = mots[i]["debut"] - bord
        fin = mots[j]["fin"] + bord
        if i > 0:                       # ne pas mordre sur ce qui précède (mot retiré ou mot gardé avant un blanc)
            debut = max(debut, mots[i - 1]["fin"] + 0.01 if retire[i - 1] else (mots[i - 1]["fin"] + mots[i]["debut"]) / 2)
        if j + 1 < n:
            fin = min(fin, mots[j + 1]["debut"] - 0.01 if retire[j + 1] else (mots[j]["fin"] + mots[j + 1]["debut"]) / 2)
        debut, fin = max(0.0, min(debut, mots[i]["debut"])), min(duree, max(fin, mots[j]["fin"]))
        if segs and debut <= segs[-1][1]:
            segs[-1][1] = fin
        else:
            segs.append([debut, fin])
        i = j + 1
    return [[round(a, 3), round(b, 3)] for a, b in segs if b - a >= 0.05]


def a_de_la_video(chemin):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=codec_type", "-of", "csv=p=0", chemin], capture_output=True, text=True)
    return "video" in r.stdout


def fabriquer(entree, sortie, segs):
    expr = "+".join(f"between(t,{a},{b})" for a, b in segs)
    video = a_de_la_video(entree)
    filtres = []
    if video:
        filtres.append(f"[0:v]select='{expr}',setpts=N/FRAME_RATE/TB[v]")
    filtres.append(f"[0:a]aselect='{expr}',asetpts=N/SR/TB[a]")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write(";".join(filtres))
        script = f.name
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", entree, "-filter_complex_script", script]
    if video:
        cmd += ["-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", sortie]
    else:
        cmd += ["-map", "[a]", sortie]
    r = subprocess.run(cmd, capture_output=True, text=True)
    os.unlink(script)
    if r.returncode != 0:
        sys.exit("ffmpeg a échoué :\n" + r.stderr[-800:])


def horodatage(t, srt=False):
    h, reste = divmod(max(t, 0), 3600)
    m, s = divmod(reste, 60)
    if srt:
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
    return f"{int(h * 60 + m)}:{s:05.2f}"


def extraire_wav(entree, wav):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", entree, "-vn", "-ar", "16000", "-ac", "1", wav],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("Impossible de lire le son de ce fichier :\n" + r.stderr[-400:])


def main():
    p = argparse.ArgumentParser(description="Montage automatique d'une prise face caméra (méthode « reprise »).")
    p.add_argument("entree", help="vidéo ou fichier son de la prise")
    p.add_argument("--sortie", help="fichier final (par défaut : <nom>-monte.<ext>)")
    p.add_argument("--mot", default="reprise", help="mot dit après une erreur (défaut : reprise)")
    p.add_argument("--silence", type=float, default=0.6, help="blanc maximum gardé tel quel, en secondes (défaut 0.6)")
    p.add_argument("--pause", type=float, default=0.25, help="durée laissée à la place d'un long blanc (défaut 0.25)")
    p.add_argument("--marge", type=float, default=0.10, help="marge avant/après chaque coupe (défaut 0.10)")
    p.add_argument("--pause-mot", type=float, default=0.30, help="silence minimum autour du mot pour le compter comme signal")
    p.add_argument("--modele", default="small", help="modèle Whisper : tiny, base, small, medium, large-v3 (défaut small)")
    p.add_argument("--langue", default="fr")
    p.add_argument("--srt", action="store_true", help="écrire aussi les sous-titres de la vidéo finale (2e passage)")
    p.add_argument("--plan-seulement", action="store_true", help="écrire le plan et le rapport sans fabriquer la vidéo")
    a = p.parse_args()

    base, ext = os.path.splitext(a.entree)
    sortie = a.sortie or f"{base}-monte{ext}"
    racine = os.path.splitext(sortie)[0]

    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "son.wav")
        extraire_wav(a.entree, wav)
        mots, _, duree, audio = transcrire(wav, a.modele, a.langue)
    if not mots:
        sys.exit("Aucune parole reconnue dans ce fichier.")

    mots = recaler_mots(mots, silences_reels(audio))
    retire, coupes = trouver_coupes(mots, a.mot, a.pause_mot, max(a.silence, 0.6))
    segs = construire_segments(mots, retire, duree, a.silence, a.pause, a.marge)
    garde = sum(b - x for x, b in segs)

    rapport = [f"Prise : {a.entree}", f"Durée de départ : {horodatage(duree)}   Durée gardée : {horodatage(garde)}",
               f"Phrases ratées retirées : {len(coupes)}   Morceaux gardés : {len(segs)}", "",
               "COUPES À RÉÉCOUTER (l'IA peut se tromper : vérifier chacune dans la vidéo finale)"]
    def position_finale(t):
        pos = 0.0
        for (x, b) in segs:
            if t <= x:
                return pos
            pos += min(t, b) - x
        return pos
    for n, (d, f, raison) in enumerate(coupes, 1):
        texte = " ".join(m["brut"] for m in mots[d:f + 1])
        suite = " ".join(m["brut"] for m in mots[f + 1:f + 9])
        rapport += [f"{n}. retiré de {horodatage(mots[d]['debut'])} à {horodatage(mots[f]['fin'])} ({raison})",
                    f"   texte retiré : {texte}", f"   la suite gardée : {suite}",
                    f"   à réécouter dans la vidéo finale vers {horodatage(position_finale(mots[d]['debut']))}"]
    rapport += ["", "TEXTE GARDÉ", " ".join(m["brut"] for i, m in enumerate(mots) if not retire[i])]
    with open(racine + ".coupes.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(rapport) + "\n")
    with open(racine + ".plan.json", "w", encoding="utf-8") as f:
        json.dump({"entree": a.entree, "duree": duree, "segments_gardes": segs,
                   "coupes": [{"de": mots[d]["debut"], "a": mots[f_]["fin"], "raison": r,
                               "texte": " ".join(m["brut"] for m in mots[d:f_ + 1])} for d, f_, r in coupes]},
                  f, ensure_ascii=False, indent=1)
    print("\n".join(rapport[:4]))
    print(f"Rapport : {racine}.coupes.txt")
    if a.plan_seulement:
        return

    fabriquer(a.entree, sortie, segs)
    print(f"Fichier monté : {sortie}")

    if a.srt:
        with tempfile.TemporaryDirectory() as tmp:
            wav = os.path.join(tmp, "final.wav")
            extraire_wav(sortie, wav)
            _, phrases, _, _ = transcrire(wav, a.modele, a.langue)
        with open(racine + ".srt", "w", encoding="utf-8") as f:
            for n, ph in enumerate(phrases, 1):
                f.write(f"{n}\n{horodatage(ph['debut'], True)} --> {horodatage(ph['fin'], True)}\n{ph['texte']}\n\n")
        restes = [ph["texte"] for ph in phrases if normaliser(a.mot) in [normaliser(x) for x in ph["texte"].split()]]
        print(f"Sous-titres : {racine}.srt")
        if restes:
            print("ATTENTION : le mot « %s » s'entend encore dans la vidéo finale : %s" % (a.mot, " | ".join(restes)))


if __name__ == "__main__":
    main()
