#!/usr/bin/env python3
"""Mesure un script de vidéo courte. Usage : python3 verifier_script.py script.txt [mots_par_minute]
Signale des endroits à relire. Ne juge pas l'idée, ne prédit pas les vues."""
import re, statistics as st, sys

FORMULES = {
    "« ce n'est pas X, c'est Y »": r"\b(?:ce n'est|c'est) pas (?:juste |seulement |qu')?[^.!?,]{2,60}[,.] ?(?:c'est|mais)\b",
    "« plus qu'un X »": r"\bbien plus qu'une?\b|\bplus qu'une? simple\b",
    "ouverture usée": r"\b(?:imagine[sz]?|et si je te disais|dans un monde où|à l'ère d[eu]|plongeons|accroche-toi)\b",
    "mot de communiqué": r"\b(?:véritable|incontournable|révolutionn\w+|fascinant\w*|captivant\w*|emblématique\w*|au cœur d[eu]|témoigne\w* d|souligne\w* l|incarne\w*|s'inscri\w+ dans|un tournant|laisse\w* une empreinte|sans précédent)\b",
    "liaison d'écrit": r"\b(?:cependant|toutefois|néanmoins|en outre|de plus|par ailleurs|ainsi,|en conclusion|en somme|force est de|il convient)\b",
    "drame creux": r"\b(?:rien ne sera plus jamais|tout bascule|tout va basculer|l'impensable|le silence est assourdissant|le reste appartient à l'histoire|et ça change tout)\b",
    "question-réponse éclair": r"\b(?:le résultat|la raison|le problème|le pire|la suite|son secret) ?\? ",
}
TOURNANT = r"\b(?:mais|donc|sauf que|pourtant|alors|du coup|par contre|parce que|or|jusqu'à ce que|sinon)\b"
EMPILE = r"\b(?:et puis|ensuite|puis|après ça|et après)\b"

def phrases(t):
    return [p.strip() for p in re.findall(r"[^.!?…]+[.!?…]*", t) if re.search(r"\w", p)]

def mots(t):
    return re.findall(r"\d+(?:[ .,]\d{1,3})*|\w+(?:['’-]\w+)*", t)

def main():
    if len(sys.argv) < 2: sys.exit("Usage : python3 verifier_script.py script.txt [mots_par_minute]")
    brut = open(sys.argv[1], encoding="utf-8").read().strip()
    debit = float(sys.argv[2]) if len(sys.argv) > 2 else 190
    if debit <= 0: sys.exit("Le débit doit être supérieur à 0.")
    t = brut.replace("’", "'")
    ph, w = phrases(t), mots(t)
    if not w:
        sys.exit("Script vide.")
    n = len(w); L = [len(mots(p)) for p in ph]; alertes = []
    sec = lambda k: f"{k / debit * 60:.0f} s"
    print(f"{n} mots, environ {sec(n)} à {debit:.0f} mots/min, {len(ph)} phrases, médiane {st.median(L):.0f} mots (min {min(L)}, max {max(L)})")
    print(f"1re phrase ({L[0]} mots) : {ph[0]}")
    if L[0] > 20: alertes.append(f"1re phrase longue ({L[0]} mots) : le sujet arrive-t-il dans les 10 premiers ?")

    if len(L) > 8 and st.median(L) < 8: alertes.append(f"médiane de {st.median(L):.0f} mots par phrase : haché ; à l'oral une personne tourne autour de 14, avec des courtes et des longues mélangées")

    # Suites de phrases hachées, ou toutes de la même longueur
    i = 0
    while i < len(L):
        j = i
        while j < len(L) and L[j] <= 6: j += 1
        if j - i >= 4: alertes.append(f"{j-i} phrases de 6 mots ou moins à la suite (haché) : « {' '.join(ph[i:j])[:140]} »")
        i = max(j, i + 1)
    for i in range(len(L) - 4):
        s = L[i:i+5]
        if min(s) > 6 and max(s) - min(s) <= 2:
            alertes.append(f"5 phrases de même longueur à partir de « {ph[i][:60]} »"); break
    for p, l in zip(ph, L):
        if l > 35: alertes.append(f"phrase de {l} mots, à dire d'un souffle ? « {p[:90]} »")

    # Cause et conséquence
    pos = 0; dernier = 0; trous = []
    for p, l in zip(ph, L):
        if re.search(TOURNANT, p, re.I):
            if pos - dernier > 45: trous.append((dernier, pos))
            dernier = pos + l
        pos += l
    if n - dernier > 45: trous.append((dernier, n))
    a, b = len(re.findall(TOURNANT, t, re.I)), len(re.findall(EMPILE, t, re.I))
    print(f"Liens cause/obstacle : {a} ({a/n*100:.1f} pour 100 mots) ; empilements (et puis, ensuite) : {b}")
    for x, y in trous: alertes.append(f"aucun mais / donc / parce que de {sec(x)} à {sec(y)} : vérifier que chaque phrase entraîne la suivante")

    # Zone de relance
    pos = 0; zone = []
    for p, l in zip(ph, L):
        if 0.33 <= pos / n <= 0.5: zone.append(p)
        pos += l
    print(f"Zone 33-50 % (relance attendue ici) : {' '.join(zone)[:330]}")

    for nom, r in FORMULES.items():
        for m in re.finditer(r, t, re.I): alertes.append(f"{nom} : « {t[max(0,m.start()-15):m.end()+25].strip()} »")
    if t.count("—") + t.count("–"): alertes.append("tiret long : une virgule ou un point se dit mieux")
    if re.search(r"\n\s*\n", brut): alertes.append("ligne vide : le générateur de voix veut un seul bloc")
    if re.search(r"\bM\. |\bMme\b", t): alertes.append("écrire « monsieur » / « madame » en toutes lettres")
    print(f"\n{len(alertes)} point(s) à relire" + (" :" if alertes else "."))
    for x in alertes: print(" -", x)

if __name__ == "__main__":
    main()
