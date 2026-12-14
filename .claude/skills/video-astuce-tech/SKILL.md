---
name: video-astuce-tech
description: Faire des vidéos courtes d'astuces IA et tech qui font des vues (TikTok, Reels, Shorts), pour le compte jilani_ia et pour tout format « astuce » (PC, téléphone, appli, outil gratuit, prompt). Donne ce qui marche prouvé par les vues des 176 vidéos de @le_raphine (thèmes, accroches exactes, 2 premières secondes, démo d'écran, description avec étapes et 👇, republier un sujet), ce qui fait peu de vues, les pièges, une liste de contrôle et 10 idées adaptées à Jilani. À utiliser quand Jilani dit « idée de vidéo IA », « vidéo astuce », « tuto rapide », « fais-moi un script jilani_ia », « pourquoi ma vidéo astuce n'a pas marché », « je reposte ? », ou prépare une vidéo qui montre un outil, un réglage ou un prompt.
---

# Vidéos « astuce IA / tech » qui font des vues

Source : les 176 vidéos de @le_raphine (28/04 → 14/12/2026, de 302 à 1 400 000 vues, médiane 14 400). Vues lues dans `sources/le_raphine/liste-videos.txt` et calculées avec du code. Le classement par thème est fait à la main d'après les fiches `lotA.md` à `lotE.md`. Détail, tableaux et numéros des vidéos : `references/lecons-le-raphine.md`.

**Déjà ailleurs, ne pas répéter ici :** formules générales d'accroche, personnage, rythme, mot à commenter et message privé, texte qui ne sent pas l'IA, écran à nettoyer avant de filmer → skill `marque-perso-organique`. Montage d'une prise parlée → `montage-face-camera`. Contrôle technique de la vidéo → `vlog-tournage-montage` et agent `relecteur-montage`. Matière vérifiée pour les vidéos (astuces PC, Android, Google, vie privée) → skill `astuces-numeriques` ; prompts exacts et vérité sur les « codes secrets » → skill `prompts-codes-ia`.
Avant de parler d'une astuce ou d'une « nouveauté » : agent `verificateur-astuce`. Avant de montrer ou de conseiller un outil à installer : agent `inspecteur-outils`.

## 1. Les thèmes qui font des vues (mesuré)
Médiane des vues par thème (sans les vidéos sponsorisées ni les republications à l'identique) :

| Thème | Vidéos | Médiane |
|---|---|---|
| Jeux / émulateurs gratuits | 2 | 344 600 |
| Appli que tout le monde a (WhatsApp, Gmail, YouTube, Maps) | 6 | 129 050 |
| Claude Code avec un **résultat visible** (site, télé, maison, effets vidéo) | 8 | 102 400 |
| Astuce PC Windows (une commande, un réglage) | 6 | 38 850 |
| Claude (prompts, projets, connecteurs) | 40 | 37 850 |
| Vie privée / sécurité | 8 | 14 750 |
| Photo Gemini/ChatGPT | 22 | 8 157 |
| Claude Code : **liste** de plugins ou de skills | 23 | 7 655 |
| Autres IA (ChatGPT/Gemini en texte, outils Google…) | 20 | 4 374 |
| Sponsorisé | 8 | 7 978 |
| Actu Anthropic / IA | 9 | 2 668 |
| Vlog / perso | 2 | 1 721 |

Ce qu'il faut en retenir :
1. **Le grand public bat le public développeur.** Même outil (Claude Code), résultat visible = 102 400 de médiane ; liste de plugins = 7 655. WhatsApp (1 400 000) fait 520 fois plus que « 6 plugins Claude Code » (2 694).
2. **Améliorer SA photo** marche, l'effet gadget non : bokeh, netteté, photo pro = 14 800 de médiane (12 vidéos) ; lévitation, apesanteur, séries = 3 943 (9 vidéos).
3. **L'actu sans geste à faire** ne prend pas (2 668), même sur Claude.
4. Les vues montent avec la taille du compte : comparer des vidéos proches dans le temps.

## 2. La durée ne décide pas
Lien durée/vues presque nul (corrélation de rang 0,1). Les 30 vidéos à plus de 100 000 vues durent de 12 s à 101 s. Exemples : « Claude gratuit 6 mois » 12 s → 126 000 ; « Un tiret et plus de pub YouTube » 16 s → 339 000 ; WhatsApp 74 s → 1 400 000 ; maison intelligente 101 s → 144 800.
Règle : **une seule astuce = 15 à 30 s ; une liste = le temps de montrer chaque point**, sans temps mort.

## 3. Accroches qui ont marché (texte exact → vues)
- Problème de tout le monde + geste gratuit : « Gmail te cache une fonctionnalité qui vide ta boîte mail » 226 400 · « Un tiret et plus aucune pub sur YouTube » 339 000 · « L'astuce PC que personne ne connaît » 199 900.
- Nouveautés d'une appli que tout le monde a : « 4 nouveautés WhatsApp que presque personne n'a encore vues » 1 400 000.
- Première personne avec un résultat : « Claude a effacé ma vie d'internet » 440 700 · « J'ai demandé à Claude de vendre tous les objets qui traînent chez moi » 94 000.
- Ordre : « N'ouvre plus jamais Claude sans ces 4 connecteurs » 336 300 · « Arrête de ruiner tes quotas de tokens avec des PDF » 210 400.
- « X vient de tuer [métier] » **avec la démo** : architectes 259 000 · concepteurs de sites 224 200 · coach sportif 193 400.
- Liste numérotée + outil connu : « 7 codes secrets pour Claude » 394 900 · « 6 codes secrets pour ChatGPT » (avant/après de photos) 267 300.
- Gratuit + nostalgie : « Game over pour les consoles ? Des émulateurs gratuits » 439 000.
- Peur + action : « Ton PC a été piraté ? Vérifie ça » 157 900.
Écrire 10 accroches, garder celle qui annonce **le résultat** en moins de 2 s (méthode complète dans `marque-perso-organique`, partie 2).

## 4. Les 2 premières secondes
1. Le **résultat ou la preuve** est à l'écran dès la 1re image : site animé, avant/après, agenda rempli, télé nettoyée.
2. **Titre écrit en gros** (bulle blanche, 4 à 7 mots) + **logo de l'outil** (Claude, Gemini, WhatsApp, Windows).
3. Une phrase parlée qui entre directement dans le sujet (lui : « Ok, … ») : pas de bonjour, pas de « dans cette vidéo ».
4. Sous-titres mot à mot, un mot-clé mis en valeur.

## 5. La démo d'écran
- Filmer le vrai geste, clic par clic, avec un **cadre rouge** sur ce qu'il faut taper ou toucher, et zoomer dessus.
- Téléphone **en grand au centre** : la version WhatsApp avec le téléphone en grand a fait 1 400 000 ; la republication avec un téléphone plus petit, 203 300.
- Montrer le résultat final en entier (l'appli qui marche, la photo nette).
- Démo sur **Android et Windows** (le matériel de Jilani et de son public) ; une astuce iPhone seulement exclut une partie du public.
- Écran nettoyé avant de filmer : aucune clé, aucun mot de passe, aucune notification (une clé API de 21st.dev est lisible en clair dans une de ses vidéos). Règles complètes : `marque-perso-organique`, partie 8.

## 6. Description et fin
- Description : 1re ligne = le titre + 👇, puis **les étapes exactes** (chemin des menus, commande, prompt complet), puis 3 à 5 hashtags. Exemple : « Ton écran devient noir en jeu ? Fais ça 👇 Windows + I → Système → Affichage → Graphiques → … » (63 400).
- Honnêteté : le 👇 ne fait pas les vues à lui seul (médiane 12 300 avec, 25 600 sans, car il l'utilise surtout depuis juillet). Il sert à faire **enregistrer** la vidéo, ce qui la pousse.
- Fin : un seul appel. « Enregistre la vidéo et partage-la dans ton groupe WhatsApp » a fini la vidéo à 1 400 000.
- Mot à commenter (« commente CV ») : les vidéos qui l'utilisent n'ont pas plus de vues (médiane 4 252). Il sert à récupérer des contacts en message privé, pas à faire des vues (voir `marque-perso-organique`, partie 5).

## 7. Republier : retravailler oui, reposter tel quel non
- **Repost brut** (même vidéo ou même script, 12 cas) : médiane **× 0,44**. Une semaine après un gros succès, c'est l'effondrement : WhatsApp 1 400 000 → 203 300 (5 jours), astuce PC 199 900 → 25 600 (6 jours), sonnerie 31 700 → 2 087.
- **Même sujet retravaillé** (nouvelle accroche, nouvelle démo, 9 cas) : médiane **× 1,18**. « Effacer son identité » 9 023 → « Claude a effacé ma vie d'internet » 440 700 (105 jours plus tard) ; métré BTP 145 500 → « Claude vient de tuer les architectes » 259 000.
- Seule exception au repost brut : une vidéo **ratée au début du compte**, republiée quand le compte a grandi (« 5 codes Claude » 2 988 → 43 000).
- Un 3e passage sur le même sujet s'use : PDF 210 400 → 36 900 → 21 500.
Règle : attendre **au moins un mois**, changer l'accroche et la démo, ne jamais republier tel quel un succès de moins de 2 semaines.

## 8. Ce qui fait peu de vues
Actu Anthropic sans geste (1 338 à 1 768), vlog (1 421), vidéo sponsorisée (CapCut 302, Pollo 2 399), « quelle IA pour quoi » sans démo (1 562 ; 1 971), introspection ChatGPT (1 815), fonction réservée aux entreprises (« Claude vient de tuer Google Meet » 1 978), listes de plugins pour développeurs (2 694), effet photo gadget (3 884), voyance (3 997), « X tue les profs / les mécaniciens » hors du public du compte (6 943 ; 6 975).

## 9. Pièges
- **Sponsorisé** : médiane 7 978 contre 16 100 pour ses vidéos non sponsorisées de la même période, et les outils sont à crédits (Pollo, Klap, Emergent, CapCut). En France, une collaboration doit être signalée clairement (« Publicité » ou « Collaboration commerciale »). Jilani ne présente jamais un outil à crédits comme « gratuit ».
- **Promesses fausses qui ont fait des vues** : « Claude gratuit 6 mois » (réservé aux mainteneurs open source importants), « Anthropic te paie 85 000 $ » (personnes autorisées à travailler aux États-Unis), « postule à 500 offres » (le connecteur Indeed ne fait que chercher), « codes secrets » (pas de vraies commandes), « passe les détecteurs d'IA ». Pour Jilani : interdit (règle « pas de promesse non vérifiée »). Chaque promesse passe par `verificateur-astuce`.
- **Démo mise en scène** : un tableau marqué « DONNÉES FICTIVES » est visible à 33 s dans sa vidéo « effacer son identité ». Ne montrer que de vrais résultats.
- **« X vient de tuer Y » sans démo** ou avec une fonction inaccessible : 1 978 (Google Meet), 7 557 (YouTube). La formule ne marche que si l'image tient la promesse.
- **Jailbreak, piratage, célébrités** : « God Mode » (G0DM0D3, 33 600 vues, risque de compte banni), jeux et émulateurs douteux, photos retouchées de Mbappé ou Zidane (droit à l'image). Jilani ne fait pas ces sujets.

## 10. Liste de contrôle avant de publier
- [ ] L'astuce est vérifiée par `verificateur-astuce` (date, marche en France, conditions) ; l'outil montré, par `inspecteur-outils` (vraiment gratuit).
- [ ] Elle marche sur Android ou Windows, pas seulement sur iPhone.
- [ ] Résultat visible + titre écrit + logo dans les 2 premières secondes.
- [ ] Une seule astuce, ou une liste numérotée où chaque point est montré.
- [ ] Démo réelle, cadre rouge sur ce qu'il faut faire, aucune donnée fictive présentée comme vraie.
- [ ] Description : titre + 👇 + étapes exactes ; fin : un seul appel (enregistre / partage).
- [ ] Pas un repost tel quel d'une vidéo de moins d'un mois.
- [ ] Pas de « gratuit » sur un outil à crédits ; collaboration signalée s'il y en a une.
- [ ] Écran nettoyé (aucune clé, aucun mot de passe), images vérifiées une par une.
- [ ] Second regard de `relecteur-montage` ; Jilani valide avant publication.

## 11. 10 idées pour Jilani (son angle à lui)
1. **« Les codes secrets de ChatGPT n'existent pas : je teste »** — `/godmode` contre une phrase claire, côte à côte, à l'écran. Reprend le format « codes » (Claude : médiane 45 150) en disant la vérité.
2. **Série « Vrai ou faux ? »** — une astuce virale de la semaine testée en direct (le tiret YouTube, « ton téléphone t'écoute »), verdict en gros à la fin.
3. **« Image d'actu : vraie ou IA ? »** pour le public de TERA 24 — test sur synthid.com en 20 s, avec la limite : « aucun filigrane » ne prouve pas que l'image est vraie.
4. **« Je fais un What if avec 0 € d'IA »** — l'avant/après d'un plan de sa niche What if, du prompt au rendu.
5. **« Claude Code a monté ma vidéo tout seul »** — la vidéo est elle-même la preuve (les « 7 effets » montés avec les effets ont fait 71 000).
6. **« Une IA sur mon PC, Wi-Fi coupé »** — LM Studio + Gemma sur sa RTX 3050 6 Go, l'icône Wi-Fi barrée à l'écran comme preuve.
7. **« 4 réglages cachés du Galaxy S25 Ultra »** — l'angle « appli du quotidien » sur son vrai téléphone, chaque réglage vérifié.
8. **« Ma photo de profil pro avec une IA gratuite, mon visage reste le mien »** — avant/après sur sa propre photo (le thème « améliorer SA photo »).
9. **« Les outils vraiment gratuits que j'utilise pour sortir 4 vidéos par jour »** — sa vraie chaîne, sans crédits cachés, chaque outil passé par `inspecteur-outils`.
10. **« Le prompteur qui flotte sur mon écran »** — créé avec Claude puis installé comme une appli, montré pendant qu'il tourne une vidéo.
