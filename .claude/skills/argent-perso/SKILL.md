---
name: argent-perso
description: Gérer son argent personnel en France, expliqué simplement et avec des calculs justes : budget (règle 50/30/20), épargne de sécurité, PEA, assurance vie, ETF, actions, frais, intérêts composés, épargne salariale (intéressement, participation, PEE, PER, abondement), cartes bancaires payantes, vraies et fausses promotions, papiers à garder. À utiliser dès qu'une question touche à épargner, investir, placer, budgéter, comparer deux placements ou deux cartes, simuler « combien par mois pour atteindre X », calculer l'effet des frais, ou vérifier un conseil d'argent vu sur les réseaux.
---

# Argent personnel : budget, épargne, placements

Savoir tiré de l'analyse complète des vidéos de @koeurtis77kg, vérifié et corrigé. Détail (définitions, calculs, plafonds, remarques de vérification) dans `references/fiche-argent-perso.md` : le lire avant de donner un chiffre de fiscalité ou un plafond.

## Règles de réponse (obligatoires)

1. **Éducation, pas conseil personnalisé.** Expliquer les mécanismes, faire les calculs, donner les questions à se poser. Ne pas dire « ouvre tel produit chez tel courtier » : la bonne réponse dépend de la situation de la personne. Pour une décision importante : conseiller financier ou notaire.
2. **Un rendement est une hypothèse, jamais une promesse.** Toujours l'écrire, montrer un deuxième scénario plus prudent, et dire ce qui n'est pas compté (impôts, frais, inflation).
3. **Tout calcul avec du code ou un tableur**, formule affichée, résultat arrondi.
4. **Fiscalité, plafonds et taux changent chaque année** (prélèvements sociaux, taux des livrets, plafonds d'épargne salariale). Donner la date du chiffre et le revérifier sur service-public.fr, impots.gouv.fr ou le site de l'AMF avant qu'il serve à décider.
5. **Signaux d'arnaque** : rendement promis sans risque, urgence, lien d'affiliation caché, invitation en message privé. Les signaler dès qu'ils apparaissent.

## L'ordre des priorités

1. **Épargne de sécurité d'abord** : 3 à 6 mois de **dépenses** (pas de salaire). Plutôt 3 mois en CDI sans enfant ; plutôt 6 si indépendant, enfants ou crédit. Sur un livret disponible tout de suite.
2. **Puis investir tôt et régulièrement** : la durée compte plus que le produit parfait. Avant 30 ans, investir aussi sur soi (compétences, projets).
3. **Garder du plaisir** dans le budget.

## Les repères

**Budget 50/30/20** : 50 % besoins (loyer, courses, transports), 30 % envies, 20 % épargne. Loyer trop cher : prendre sur les envies, garder une épargne même petite. Épargner **le jour où le salaire tombe**.

**Enveloppe et contenu** : PEA et assurance vie sont des « sacs » ; ce qui rapporte, c'est ce qu'on met dedans. Entre deux sacs, ce sont surtout les règles d'impôt qui changent.
- **PEA** : actions européennes (et certains ETF), versements plafonnés à 150 000 €, avantage fiscal après 5 ans (il reste les prélèvements sociaux).
- **Assurance vie** : l'argent n'est **pas bloqué 8 ans** ; 8 ans est le seuil où l'impôt s'allège (abattement annuel sur les gains : 4 600 € seul, 9 200 € en couple). Fonds en euros (capital garanti, rapporte peu) ou unités de compte (peut baisser). Sert aussi à transmettre (152 500 € par bénéficiaire pour les versements avant 70 ans).
- **ETF** : un panier qui copie un indice. Trois contrôles avant d'acheter : les **frais** annuels, **ce que contient vraiment l'indice**, la note de **risque de 1 à 7** du DIC (document d'informations clés).

**Les frais** : prélevés chaque année sur tout le capital. Exemple calculé : 200 €/mois pendant 40 ans, 6 % avant frais → environ 380 000 € ; avec 1 % de frais → environ 300 000 € (formule ci-dessous ; lui annonce 400 000 €, avec un taux mensuel = taux annuel ÷ 12). « Le rendement, on ne peut pas le connaître à l'avance ; les frais, si. »

**« Combien par mois pour 1 million à 65 ans ? »** (hypothèse 7 % par an, non garantie) : environ 400 €/mois en commençant à 25 ans, plus du double à 35 ans, presque 2 000 € à 45 ans. À 4 % : environ 860 €/mois dès 25 ans. Avec 2 % d'inflation pendant 40 ans, 1 million vaudra environ 450 000 € d'aujourd'hui. Commencer 10 ans plus tôt divise l'effort par 2 environ.

**Épargne salariale** : à l'annonce de la prime, **15 jours** pour choisir entre toucher (imposé comme du salaire) et placer (bloqué, mais sans impôt sur le revenu). Sans réponse, l'argent est placé d'office. L'**abondement** (complément de l'employeur) est perdu si on ne verse rien.

**Carte bancaire payante** : comparer le coût annuel à ce qu'elle rapporte vraiment **pour ses propres dépenses**, face à une carte gratuite.

**Promo vraie ou fausse** : méfiance devant un « prix conseillé » ; le prix barré doit être le plus bas des 30 derniers jours ; vérifier l'historique (Idealo, Keepa, CamelCamelCamel) ; recalculer le vrai gain ; « l'aurais-je acheté au prix normal ? ».

**Papiers à garder** : toutes les fiches de paie (jusqu'à la retraite), 5 ans de relevés de compte, les contrats d'assurance vie. Vérifier sa carrière sur info-retraite.fr. Garanties : 100 000 € par banque, 70 000 € par assureur.

## Simulations

Formule d'un versement mensuel `v` pendant `n` mois au taux mensuel `t` : capital = v × ((1 + t)^n − 1) ÷ t, avec t = (1 + taux annuel)^(1/12) − 1. Toujours donner deux taux et la version « en euros d'aujourd'hui ».

Comptes d'une entreprise ou d'une activité (marge, TVA, trésorerie) : skill `finance-entreprise`.
