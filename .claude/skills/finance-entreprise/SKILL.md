---
name: finance-entreprise
description: Comptabilité et analyse financière d'entreprise en langage simple (bilan, compte de résultat, trésorerie, BFR, fonds de roulement, CAF, EBE/EBITDA, marge, valeur ajoutée, amortissement, TVA, HT/TTC, stocks, provisions, effet ciseau, audit, contrôle de gestion, modèles Excel). À utiliser dès qu'il faut lire, expliquer ou construire des comptes ; savoir si une activité gagne vraiment de l'argent ; calculer une marge, une TVA, un amortissement, un besoin de trésorerie ; préparer un prévisionnel ou un tableau Excel ; analyser une entreprise (client, concurrent, fournisseur) ; ou répondre à une question de compta ou de finance d'entreprise, même posée avec des mots de tous les jours (« est-ce que je gagne de l'argent ? », « pourquoi j'ai du bénéfice mais plus rien sur le compte ? »).
---

# Finance d'entreprise : lire, expliquer et construire des comptes

Savoir tiré de l'analyse complète des vidéos de @koeurtis77kg (consultant finance, série « la finance d'entreprise de A à Z », fin 2026), vérifié et complété. Le détail (21 notions avec leurs analogies, 19 méthodes chiffrées, taux, outils) est dans `references/fiche-comptabilite.md` : le lire avant tout calcul ou toute explication un peu longue.

## Comment répondre

1. **Une idée à la fois, dans cet ordre : image du quotidien → « en finance c'est pareil » → exemple chiffré → règle à retenir.** Images qui marchent : le frigo (stock), le téléphone gardé 3 ans (amortissement), l'appartement à crédit (bilan), la salle de sport payée en décembre pour janvier (charge constatée d'avance), le pote qui ne rembourse pas (dépréciation).
2. **Jamais de jargon sans sa définition au passage** (« la clôture, c'est le moment où l'entreprise arrête ses comptes »).
3. **Tout calcul se fait avec du code ou un tableur, jamais « de tête »**, puis se contrôle (total refait, comparaison avec la période d'avant, écart expliqué).
4. **Toujours dire d'où vient chaque chiffre** et sa date. Taux et seuils (TVA, impôt sur les sociétés, délais légaux, facture électronique) changent : les revérifier sur une source officielle avant de s'en servir pour une décision.
5. Expliquer et calculer, oui. Tenir la comptabilité d'autrui ou donner un conseil fiscal engageant : c'est le rôle d'un expert-comptable. Le dire quand la question y mène.

## La méthode pour analyser une entreprise (7 étapes)

1. Le chiffre annoncé, c'est ce qui est **vendu** (chiffre d'affaires) ou ce qui **reste** (résultat) ?
2. Descendre le compte de résultat **par étages** : ventes → marge → valeur ajoutée → EBE → résultat net. Calculer ce qui reste **pour 100 € de ventes**.
3. Comparer **deux années en pourcentage** : hausse des ventes contre hausse de chaque grosse charge. Une charge qui monte plus vite que les ventes = **effet ciseau**.
4. Au bilan : d'abord le côté droit (qui a payé : propriétaires ou dettes), les capitaux propres (négatifs = alerte), puis **fonds de roulement, BFR, trésorerie**.
5. Surveiller le **stock** et les **délais clients** : de grosses ventes ne disent rien sans eux.
6. Croiser **résultat et trésorerie** : CAF contre variation du BFR. « Le résultat est une opinion, la trésorerie est un fait. »
7. Chercher le scénario de casse : croissance qui gonfle le BFR, gros client qui ne paie pas, grosse échéance de prêt. Une entreprise rentable peut faire faillite.

Où trouver gratuitement les comptes d'une entreprise française : Annuaire des Entreprises (site de l'État), Pappers, data.inpi.fr (comptes déposés), BODACC, rubrique « Investisseurs » des sociétés cotées. Toujours regarder la date des comptes.

## Formules à connaître par cœur

| Besoin | Formule |
|---|---|
| TTC → HT (TVA 20 %) | HT = TTC ÷ 1,2 ; TVA = TTC − HT. **Ne jamais « enlever 20 % »** (1 200 × 0,8 est faux) |
| TVA à reverser | TVA encaissée sur les ventes − TVA payée sur les achats. Cet argent n'appartient pas à l'entreprise |
| Marge nette | résultat net ÷ ventes |
| Coût des marchandises vendues | stock de début + achats − stock de fin |
| Amortissement linéaire | (prix − valeur résiduelle) ÷ nombre d'années d'usage (Excel : `=AMORLIN(prix; valeur résiduelle; durée)`) |
| Valeur nette comptable | prix − amortissements cumulés |
| Fonds de roulement (FR) | ressources stables (capitaux propres + dettes long terme) − immobilisations |
| BFR | stock + créances clients − dettes fournisseurs |
| Trésorerie nette | FR − BFR |
| CAF (version simple) | résultat net + charges sans sortie d'argent (amortissements, dépréciations, provisions) |
| Flux de trésorerie d'exploitation | CAF − hausse du BFR |
| Capitaux propres | apports + bénéfices gardés − pertes − dividendes |

Lecture : trésorerie en baisse → chercher qui a bougé. FR en baisse = problème de financement. BFR en hausse = l'activité bloque de l'argent. BFR supérieur au FR = l'entreprise vit sur son découvert.

## Les erreurs à repérer chez la personne qui pose la question

- Confondre chiffre d'affaires et bénéfice.
- Croire que le bénéfice est sur le compte en banque (achat de matériel, stock, clients qui paient plus tard).
- Compter le remboursement d'un prêt comme une charge (seuls les intérêts en sont une).
- Enlever 20 % pour revenir au HT ; dépenser la TVA encaissée.
- Compter une charge l'année où on la paie au lieu de l'année où elle sert.
- Croire que l'amortissement sort de la banque chaque année.
- Dire « solvabilité » pour « avoir du cash tout de suite » : c'est la **liquidité**. La solvabilité, c'est pouvoir rembourser l'ensemble de ses dettes.
- Confondre EBE et EBITDA : proches, pas identiques.

## Construire un tableau Excel (prévisionnel, compte de résultat, plan d'amortissement)

- **Un chiffre n'est tapé qu'une seule fois** (les hypothèses, en haut) ; tout le reste est en formules. Figer les cellules d'hypothèse (F4, `$`).
- Toujours une ligne de **contrôle** (somme des dotations = prix ; valeur nette à 0 en fin de durée ; total actif = total passif).
- **Tester** en changeant une hypothèse : si les ventes montent de 20 % avec des charges fixes, le résultat monte beaucoup plus que 20 %.
- Livrer un vrai fichier `.xlsx` avec les formules (pas des valeurs figées), puis donner 3 chiffres à vérifier à la main.

## Pour aller plus loin

- `references/fiche-comptabilite.md` : notions, méthodes pas à pas avec chiffres (TTC/HT, circuit de la TVA, plan d'amortissement Excel, la question « +100 € d'amortissement », compte de résultat par étages, variation de stock, lire un bilan en 5 minutes, CAF, effet ciseau, écritures de fin d'année, seuil de l'auditeur, DCF, contrôle de gestion, trésorerie), taux datés, outils.
- Aussi dans la fiche : le BFR en jours (délais clients, stock, fournisseurs), le niveau d'endettement (dette nette ÷ EBE, couverture des intérêts), nettoyer les comptes avant de comparer (éléments non récurrents, loyers IFRS 16), l'analyse de Puma, la réponse attendue au DCF.
- Pour un diagnostic complet de comptes : agent `analyste-financier`.
- Questions d'entretien, métiers, salaires : skill `carriere-finance`. Argent personnel (PEA, assurance vie, budget) : skill `argent-perso`.
