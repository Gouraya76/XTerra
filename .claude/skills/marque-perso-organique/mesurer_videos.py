#!/usr/bin/env python3
"""Feuille de multiplicateurs (méthode de Caleb Ralston) pour un compte.

Entrée : un fichier CSV avec les colonnes  date,vues,format,titre
  - date   : AAAA-MM-JJ (jour de publication)
  - vues   : nombre de vues
  - format : ex. reel, short, carrousel (une médiane par format)
  - titre  : libre
Exemple : python3 mesurer_videos.py tiktok_cinema.csv --jours 90 --attente 11

Ce que ça fait :
  1. Garde les vidéos des N derniers jours (75 à 90 conseillés).
  2. Ne juge pas les vidéos de moins de 11 jours (elles peuvent encore décoller).
  3. Calcule la MÉDIANE des vues par format (pas la moyenne : un gros succès fausserait tout).
  4. Donne à chaque vidéo son « x » = vues / médiane (1,5x = 50 % au-dessus de la normale du compte).
  5. Liste le top 10 % : chercher ce que ces vidéos ont TOUTES en commun (sujet, accroche, durée,
     première image) et le remettre dans les suivantes. Ne pas apprendre des pires.
Refaire chaque mois : la médiane monte toute seule si le compte progresse.
"""
import argparse, csv, datetime as dt, statistics, sys


def lire(chemin):
    lignes = []
    with open(chemin, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            try:
                lignes.append({
                    "date": dt.date.fromisoformat(r["date"].strip()),
                    "vues": int(float(str(r["vues"]).replace(" ", "").replace(",", "."))),
                    "format": (r.get("format") or "video").strip().lower() or "video",
                    "titre": (r.get("titre") or "").strip(),
                })
            except (KeyError, ValueError) as e:
                print(f"Ligne ignorée ({e}) : {r}", file=sys.stderr)
    return lignes


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("csv")
    a.add_argument("--jours", type=int, default=90)
    a.add_argument("--attente", type=int, default=11, help="jours avant de juger une vidéo")
    a.add_argument("--aujourdhui", help="AAAA-MM-JJ (par défaut : aujourd'hui)")
    o = a.parse_args()
    auj = dt.date.fromisoformat(o.aujourdhui) if o.aujourdhui else dt.date.today()
    debut, limite = auj - dt.timedelta(days=o.jours), auj - dt.timedelta(days=o.attente)
    toutes = lire(o.csv)
    jugees = [v for v in toutes if debut <= v["date"] <= limite]
    trop_recentes = [v for v in toutes if v["date"] > limite]
    if not jugees:
        sys.exit("Aucune vidéo entre %s et %s." % (debut, limite))
    formats = sorted({v["format"] for v in jugees})
    for fmt in formats:
        lot = [v for v in jugees if v["format"] == fmt]
        med = statistics.median(v["vues"] for v in lot)
        for v in lot:
            v["x"] = v["vues"] / med if med else 0.0
        lot.sort(key=lambda v: v["x"], reverse=True)
        n_top = max(1, round(len(lot) * 0.10))
        print(f"\n=== {fmt} : {len(lot)} vidéos du {debut} au {limite} · médiane {med:,.0f} vues".replace(",", " "))
        print("Top 10 % (chercher ce qu'elles ont TOUTES en commun) :")
        for v in lot[:n_top]:
            print(f"  {v['x']:.1f}x  {v['vues']:>9,}  {v['date']}  {v['titre']}".replace(",", " "))
        print("Toutes :")
        for v in lot:
            print(f"  {v['x']:.1f}x  {v['vues']:>9,}  {v['date']}  {v['titre']}".replace(",", " "))
    if trop_recentes:
        print(f"\nPas encore jugées (moins de {o.attente} jours) : " + ", ".join(v["titre"] or str(v["date"]) for v in trop_recentes))


if __name__ == "__main__":
    main()
