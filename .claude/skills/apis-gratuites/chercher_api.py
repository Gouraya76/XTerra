#!/usr/bin/env python3
"""Cherche dans l'annuaire public-apis (https://github.com/public-apis/public-apis). Sans dépendance."""
import argparse, os, re, sys, time, urllib.request

URL = "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md"
CACHE = os.path.join(os.environ.get("TMPDIR", "/tmp"), "public-apis-README.md")

def annuaire():
    if not os.path.exists(CACHE) or time.time() - os.path.getmtime(CACHE) > 86400:
        try:
            with urllib.request.urlopen(URL, timeout=30) as r:
                open(CACHE, "wb").write(r.read())
        except Exception as e:
            if not os.path.exists(CACHE):
                sys.exit(f"Annuaire injoignable ({e}). Vérifier l'accès à raw.githubusercontent.com.")
    return open(CACHE, encoding="utf-8").read()

def lignes(texte):
    cat, section = None, None
    for l in texte.splitlines():
        if l.startswith("## "):
            section = l[3:].strip(); cat = None
        elif l.startswith("### "):
            cat = l[4:].strip()
        elif l.startswith("| [") and (cat or section == "MCP Servers"):
            cols = [c.strip() for c in l.strip().strip("|").split("|")]
            m = re.match(r"\[(.+?)\]\((.+?)\)", cols[0])
            if not m: continue
            yield {"categorie": cat or "MCP", "mcp": section == "MCP Servers", "nom": m.group(1), "lien": m.group(2),
                   "description": cols[1] if len(cols) > 1 else "", "auth": (cols[2] if len(cols) > 2 else "").strip("`")}

def main():
    p = argparse.ArgumentParser(description="Chercher une API gratuite dans l'annuaire public-apis")
    p.add_argument("mots", nargs="*", help="mots-clés (un seul suffit à trouver)")
    p.add_argument("--categorie", help="nom de catégorie (ex. Vehicle, Weather, Video)")
    p.add_argument("--categories", action="store_true", help="lister les catégories")
    p.add_argument("--sans-cle", action="store_true", help="seulement les API sans clé")
    p.add_argument("--mcp", action="store_true", help="chercher dans les serveurs MCP")
    p.add_argument("--max", type=int, default=40)
    a = p.parse_args()
    tout = list(lignes(annuaire()))
    if a.categories:
        from collections import Counter
        for c, n in sorted(Counter(x["categorie"] for x in tout if not x["mcp"]).items()): print(f"{c} ({n})")
        return
    res = [x for x in tout if x["mcp"] == a.mcp]
    if a.categorie: res = [x for x in res if a.categorie.lower() in x["categorie"].lower()]
    if a.sans_cle: res = [x for x in res if x["auth"].lower() == "no"]
    if a.mots:
        mots = [m.lower() for m in a.mots]
        res = [x for x in res if any(m in (x["nom"] + " " + x["description"] + " " + x["categorie"]).lower() for m in mots)]
    print(f"{len(res)} résultat(s)" + (f" (les {a.max} premiers)" if len(res) > a.max else ""))
    for x in res[:a.max]:
        print(f"- {x['nom']} [{x['categorie']}] · clé : {x['auth'] or '?'}\n  {x['description']}\n  {x['lien']}")

if __name__ == "__main__":
    main()
