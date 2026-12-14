# Mémoire pour Claude (projet de Jilani)
- Répondre toujours en français, simplement, avec des étapes numérotées.

## Toutes les solutions + annuaire des API gratuites (12/12/2026, demande de Jilani)
- Pour chaque demande, **chercher et utiliser TOUTES les solutions** qui existent, surtout gratuites : outils déjà connectés à la
  session (Agnes AI, Fish Audio, Cloudflare, Hugging Face…), skills, agents, applis et sites. Ne jamais répondre « je ne peux
  pas » sans avoir cherché.
- **Annuaire de ~1 400 API gratuites** (dépôt public-apis) : skill `apis-gratuites` (script `chercher_api.py`). À utiliser
  **tout le temps**, dès qu'une demande a besoin de données ou d'un service extérieur. Jamais de clé dans le chat.

## Savoir-faire appris de deux créateurs (14/12/2026, demande de Jilani)
Jilani a fait analyser en entier deux comptes TikTok (@aston_4boys : vlog, caméra, montage, son, couleur ; @koeurtis77kg :
finance d'entreprise, carrière, argent personnel, IA) et veut que **toutes les sessions s'en servent chaque fois que c'est utile**.
Skills à lire avant d'agir dans ces domaines :
- `vlog-tournage-montage` : préparer un tournage, liste de plans, réglages de caméra, montage calé sur la musique, bruitages,
  couleurs, export, contrôle avant publication. Outil `outils_montage.py` (commandes `temps`, `monter`, `controle`).
- `montage-face-camera` : nettoyer une prise parlée (méthode « reprise »), retirer les blancs, sous-titres. Outil `monter_prise.py`.
- `finance-entreprise` : lire, expliquer, construire des comptes (bilan, résultat, trésorerie, BFR, marge, TVA, Excel).
- `carriere-finance` : CV, entretien, salaire, certifications, LinkedIn.
- `argent-perso` : budget, épargne de précaution, intérêts composés, ETF (information générale, jamais un conseil personnalisé).
- `ia-pratique` : usages concrets de l'IA, consignes prêtes à copier, lancer une appli, projets qui rapportent.
Agents : `analyste-financier`, `coach-entretien`, `relecteur-montage` (second regard avant de publier une vidéo).
Règles : les chiffres (taux, plafonds, salaires, prix) datent de fin 2026, à revérifier avant une décision ; jamais de musique
prise sur YouTube ; tout calcul se fait avec du code ; les règles propres à ce dépôt passent avant ces skills.

## Savoir-faire appris de @hippo_vlt (14/12/2026, demande de Jilani)
Jilani a fait analyser les 305 vidéos de @hippo_vlt (créateur d'une agence d'IA qui fait tourner son entreprise avec des agents Claude)
et veut que **toutes les sessions s'en servent chaque fois que c'est utile**.
- `systeme-agents` : organiser les agents comme une entreprise (tâche de plus d'1 h/jour → skill → agent, un chef par agent,
  mémoire partagée datée, une conversation par agent, routines : point du jour, vérificateur de nuit, revue du dimanche,
  clés secrètes jamais dans le chat, AGENTS.md importé par CLAUDE.md, écrire un skill solide).
- `conseil-decision` : réunir un conseil d'agents (argent, bon sens, vision, marketing, technique, avocat du diable, mémoire)
  pour les grosses décisions seulement ; rien n'est envoyé ni payé pendant un conseil.
- `marque-perso-organique` : trouver des clients sans publicité (preuve à l'écran, accroches, mot à commenter, rendez-vous,
  avis clients), écrire sans que ça sente l'IA, ne jamais dépendre d'une seule plateforme.
- `ia-pratique` (complété) : astuces Projets/mémoire, prompts simples, prototypes gratuits avec Google AI Studio.
Agents : `verificateur-go` (avant de dire « c'est fait », ouvre le vrai résultat et rend GO ou NO-GO),
`avocat-du-diable` (attaque un plan avant une décision), `gardien-memoire` (dit ce que les notes disent déjà, avec fichier et date).
**Règle ajoutée** : avant d'annoncer à Jilani qu'un travail important est fini, appelle `verificateur-go` quand c'est possible.
Les règles propres à ce dépôt passent avant ces skills.
