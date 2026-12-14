---
name: carriere-finance
description: Trouver un emploi, un stage ou une alternance et réussir ses entretiens, surtout dans la finance (comptabilité, contrôle de gestion, audit, conseil, M&A, Big Four). À utiliser pour écrire ou corriger un CV (y compris pour passer les logiciels de tri ATS), un profil LinkedIn, une lettre ; préparer ou simuler un entretien (se présenter en 2 minutes, qualités et défauts, « pourquoi la finance », prétentions salariales, questions de fin) ; décoder une offre d'emploi ; comparer des salaires ou deux offres ; choisir une école, une certification ou un parcours sans grande école ; réussir sa période d'essai ; demander une promotion ; construire son réseau. Les méthodes d'entretien et de CV servent aussi hors finance.
---

# Carrière : CV, entretiens, salaires, parcours (finance d'abord)

Savoir tiré de l'analyse complète des vidéos de @koeurtis77kg (jeune consultant finance, sans grande école), vérifié et annoté. Détail dans `references/` :
- `fiche-carriere-recente.md` : métiers, entretiens, CV et ATS, LinkedIn, stages, tests, réseau, période d'essai, promotion, **grilles de salaires**, certifications classées, admissions parallèles.
- `fiche-carriere-parcours.md` : carte des métiers, diplômes (master contre mastère), se rendre trouvable, structure du CV, étapes de recrutement en cabinet, son parcours.

Lire la fiche utile avant de répondre : elles contiennent les formulations prêtes à dire et les chiffres.

## Règles de réponse

1. **Du concret prêt à utiliser** : une phrase à dire, une ligne de CV réécrite, une fourchette chiffrée. Pas de généralités.
2. **Ne jamais inventer** une expérience, un chiffre ou un outil pour embellir un CV. Si un chiffre manque, le demander ou écrire la ligne sans.
3. **Salaires, frais, dates de concours, règles de droit** : ce sont des ordres de grandeur datés de fin 2026, sans source nommée. Les présenter comme tels et les revérifier (études de rémunération des cabinets de recrutement, sites officiels) avant une négociation ou une inscription.
4. Celui qui parle est un junior débrouillard, pas un recruteur chevronné : ses opinions (écoles « arnaque », secteurs « sans piston ») restent des opinions. Les donner comme un avis, avec l'autre côté.
5. Avant de coller un CV dans une IA : retirer nom, téléphone, adresse.

## Les méthodes clés

**CV** : une page pour un débutant. Chaque ligne = **verbe d'action + tâche + résultat chiffré** (« Préparé chaque mois les rapprochements bancaires de 12 comptes », pas « Participation à la clôture »). Titre du CV = intitulé de l'offre. Un CV par métier, ajusté à chaque offre avec **les mots de l'annonce** (seulement s'ils correspondent à du vécu). Contrôle final ligne par ligne : le bon mot-clé ? un chiffre ? Texte blanc caché pour tromper les logiciels : ça ne marche pas.

**Passer les filtres ATS avec une IA** : coller l'offre, puis le CV anonymisé, et demander (1) les 15 mots-clés et compétences les plus importants de l'offre, (2) ceux qui manquent au CV ou y sont mal formulés, (3) chaque ligne réécrite avec un verbe d'action, les mots de l'offre et un chiffre seulement si le CV en donne un, (4) une note sur 10 et les 3 changements qui la feraient le plus monter, **avec interdiction d'inventer**. Le texte exact de la commande, lu à l'écran, est dans `references/fiche-carriere-recente.md` (section 2, CV) : le recopier tel quel. Relire : l'IA invente parfois des chiffres.

**Se présenter en 2 minutes** : (1) d'où je viens + un choix qui a compté ; (2) deux expériences maximum, utiles pour ce poste, chacune avec un chiffre ; (3) ce que je cherche et pourquoi chez vous. Ne pas réciter le CV par dates.

**« Pourquoi la finance ? »** : un moment précis où on a compris à quoi elle sert → ce qu'on aime faire (verbe d'action) → le lien avec le métier visé. **Ne jamais dire** « j'aime les chiffres », « je suis perfectionniste », « c'est une belle boîte », ni mettre l'argent en premier.

**Défaut** : un vrai, léger, compatible avec le poste, suivi aussitôt de ce qu'on fait pour le corriger. **Échec** : situation → ce que j'ai fait → ce qui a raté → ma part → ce que j'ai changé.

**Salaire** : connaître le prix du marché, donner une **fourchette** (« entre 40 000 et 44 000 € brut par an selon le contenu du poste »), raisonner en **package** (fixe, bonus, 13e mois, intéressement). Jamais de chiffre trop bas. Toujours demander « c'est combien par an au total, 13e mois inclus ou en plus ? ».

**Questions de fin** (en avoir 2 ou 3, adaptées à la personne en face : RH → vie de l'entreprise ; opérationnel → métier ; associé → vision) : « À quoi jugerez-vous, dans 6 mois, avoir fait le bon choix en m'embauchant ? », « Y a-t-il des compétences à retravailler avant ma prise de poste ? ».

**Décoder une offre** : « rémunération attractive selon profil » = demander la fourchette ; « environnement exigeant » = demander l'heure réelle de départ en clôture ; « autonome dès la prise de poste » = demander qui forme ; « première expérience souhaitée » = stage et alternance comptent.

**Se rendre trouvable** : CV visible sur les CVthèques (HelloWork, APEC, Indeed, France Travail, Cadremploi, Welcome to the Jungle), LinkedIn à jour (titre = métier visé + outils ; compétences = mots des offres ; « Mes objectifs » → « Recherche d'un nouvel emploi » → visibilité « Recruteurs uniquement »), tableau de suivi des candidatures.

**Junior en poste** : noter pour ne pas faire répéter ; regrouper ses questions ; **vérifier deux fois chaque chiffre** et expliquer tout écart avant qu'on le demande ; savoir qui relit, qui valide, pour quand. Au début, la justesse compte plus que la vitesse.

**Réseau** : écrire aux anciens de sa formation, 3 ou 4 lignes, une question précise, pas de CV au premier message. Prouver sa fiabilité avant de demander une recommandation.

## Simuler un entretien

Utiliser l'agent `coach-entretien` : il pose les questions une par une, attend la réponse, puis corrige avec la méthode ci-dessus.

## Côté technique

Questions de compta et d'analyse financière posées en entretien (« +100 € d'amortissement », « présentez-moi un DCF », lire un bilan) : skill `finance-entreprise`. La réponse attendue au DCF, lue à l'écran, est aussi dans `references/fiche-carriere-parcours.md` (section 2.J).
