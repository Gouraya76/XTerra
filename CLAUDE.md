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
Règles : les chiffres (taux, plafonds, salaires, prix) datent de fin 2026, à revérifier avant une décision ; musique de YouTube autorisée (décision de Jilani du 14/12/2026, y compris la bibliothèque audio de YouTube Studio) :
vérifier la licence du titre avant une vidéo monétisée (risque de réclamation Content ID) ; tout calcul se fait avec du code ; les règles propres à ce dépôt passent avant ces skills.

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

## Savoir-faire appris de @le_raphine (14/12/2026, demande de Jilani)
Jilani a fait analyser les 176 vidéos de @le_raphine (astuces IA, Claude, Gemini, ChatGPT, PC, téléphone, outils gratuits)
et veut que **toutes les sessions s'en servent chaque fois que c'est utile**.
- `astuces-numeriques` : astuces PC Windows 11, Android Samsung, Gmail, WhatsApp, YouTube, vie privée (effacer ses données, RGPD),
  sécurité des comptes, outils et sites gratuits, IA hors ligne. Chaque astuce a un statut ✅ vérifié / ⚠️ à vérifier / ❌ faux.
- `prompts-codes-ia` : ~130 prompts mot pour mot (Claude, ChatGPT, Gemini) et la vérité sur les « codes secrets » (ce sont des mots
  de style, pas des commandes : chacun a sa phrase claire) ; économiser son quota Claude (MarkItDown, Graphify, caveman).
- `video-astuce-tech` : faire des vidéos d'astuces IA/tech qui font des vues (chiffres réels : appli de tous les jours et démo
  visible = beaucoup de vues ; liste de plugins, sponsorisé, actu = peu ; republier la même vidéo ×0,44, nouvelle accroche ×1,18).
Agents : `inspecteur-outils` (AVANT d'installer un skill, plugin, dépôt, appli ou connecteur vu sur les réseaux : existe ? gratuit ?
doublon ? sûr ? → INSTALLER / PC SEULEMENT / OPTIONNEL / NON) et `verificateur-astuce` (AVANT d'utiliser ou de filmer une astuce
ou une promesse vue sur les réseaux → VRAI / VRAI MAIS… / FAUX / INVÉRIFIABLE).
106 skills de tiers vus chez lui, audités, sont dans `skills-et-agents` (design Emil Kowalski, Remotion officiel, YouTube `yt-*`,
Instagram `ig-*`, `founder-*`, `arena`, `logo-design`, `video-effects`, `motion-skill`, context engineering, juridique `legal-*`,
`stop-slop`, `karpathy-guidelines`). Les règles propres à ce dépôt passent avant ces skills.

## Outils gratuits appris de Simply Digital (14/12/2026, demande de Jilani)
Jilani a fait analyser toutes les vidéos TikTok du créateur « Simply Digital » (1 795 + 21, de 2020 à 2026 ;
sites, IA et applis gratuits). **Toutes les sessions doivent s'en servir dès qu'il cherche un outil.**
- `outils-gratuits-createur` : annuaire de 1 600+ outils (vidéo, son/voix, image/design, IA, sites/code, réseaux,
  revenus, apprentissage, jeux, outils pratiques), sites testés le 14/12/2026, liste des outils à ne jamais
  recommander, méthodes pas à pas, leçons de contenu, pièges des vidéos « sites gratuits ».
Agent : `chercheur-outils` (cherche dans l'annuaire puis vérifie sur le site, le jour même, le prix, la limite gratuite
et la licence commerciale ; rend 2 ou 3 choix avec preuve).
**Règle** : ne jamais recommander un outil de l'annuaire sans revérifier son prix et sa licence du jour.
Les règles propres à ce dépôt passent avant ce skill.

## Musculation appris de Jared Dupere (14/12/2026, demande de Jilani)
Jilani a fait analyser les 659 vidéos TikTok du coach Jared Dupere (@jaredduperefitness) pour obtenir un programme
« aesthetic » ultra détaillé (86 kg, 1,78 m, 7 séances par semaine, perdre du gras et prendre du muscle).
- `muscu-aesthetic` : son programme complet (5 séances de muscu + 2 légères, chaque séance détaillée, 12 semaines,
  nutrition chiffrée, suivi, sécurité) + tout le savoir de Jared avec les numéros de vidéos.
Agent : `coach-muscu` (bilan de la semaine à partir du carnet : quoi augmenter, garder, alléger, calories).
Jamais de charges extrêmes, de stéroïdes ni de produits. Les règles propres à ce dépôt passent avant ce skill.

## 3D gratuite appris de @zorkyz (15/12/2026, demande de Jilani)
Analyse des 127 publications TikTok de @zorkyz (= Instagram @zorkyz_, graphiste 3D/photo).
- `blender-3d-gratuit` : faire de la 3D gratuitement avec Blender (déjà installé sur le PC de Jilani et pilotable par
  Claude via MCP for Blender), extensions et ressources gratuites vérifiées le 15/12/2026 (prix, licence, installation),
  payantes signalées avec leur prix. Jamais de version piratée. Les règles propres à ce dépôt passent avant ce skill.
