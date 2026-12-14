# Leçons chiffrées de @le_raphine (176 vidéos, 28/04 → 14/12/2026)

Créateur : Raphaël, 21 ans, astuces IA et tech, face caméra avec micro-cravate tenu en main, écran en haut et visage en bas, puis décor « Matrix » (lunettes noires, fond de code vert). Phrase de fin : « Abonne-toi si tu veux maîtriser l'IA », puis « … sortir de la matrice ». Depuis fin novembre, ses liens passent par son site de guides.

## Méthode (pour refaire les calculs)
- Vues et durées : `sources/le_raphine/liste-videos.txt` (format `id|durée|vues|titre`). Dates : `sources/le_raphine/transcriptions.md` (les vidéos y sont numérotées 1 à 176 ; c'est cette numérotation qui est utilisée ici). Lot A = n° 1-36, B = 37-71, C = 72-106, D = 107-141, E = 142-176.
- Calcul fait avec Python (médianes, corrélation de rang de Spearman) le 14/12/2026. Médiane de tout le compte : **14 400 vues**. 30 vidéos dépassent 100 000 vues.
- Le thème de chaque vidéo est choisi à la main d'après les fiches des lots (liste complète en bas de ce fichier). Dans les tableaux par thème, les 8 vidéos sponsorisées et les 12 republications à l'identique sont retirées (elles ont leurs propres lignes).
- Les vues montent avec la taille du compte et avec le temps : une vidéo d'hier a moins de vues qu'une vidéo de juin. Comparer des vidéos proches dans le temps.

## 1. Vues par thème
| Thème | Nb | Médiane | Min | Max |
|---|---|---|---|---|
| Jeux / émulateurs gratuits | 2 | 344 600 | 250 200 | 439 000 |
| Assistant « Jarvis » (guide gratuit) | 2 | 159 000 | 47 400 | 270 600 |
| Appli du quotidien (WhatsApp, Gmail, YouTube, Maps, sonnerie) | 6 | 129 050 | 2 533 | 1 400 000 |
| Claude Code : résultat visible (site, télé, maison, effets) | 8 | 102 400 | 3 818 | 224 200 |
| Astuce PC Windows | 6 | 38 850 | 10 400 | 199 900 |
| Claude (chat : prompts, projets, connecteurs) | 40 | 37 850 | 2 833 | 394 900 |
| Vie privée / sécurité | 8 | 14 750 | 4 408 | 440 700 |
| Photo / visuel Gemini-ChatGPT | 22 | 8 157 | 1 284 | 267 300 |
| Claude Code : liste de plugins, skills, outils | 23 | 7 655 | 2 132 | 222 100 |
| Site ou logiciel gratuit hors IA | 8 | 7 608 | 5 033 | 261 900 |
| Autres IA (ChatGPT/Gemini en texte, Google, IA chinoises…) | 20 | 4 374 | 1 346 | 224 500 |
| Actu Anthropic / IA | 9 | 2 668 | 1 338 | 42 900 |
| Vlog / perso | 2 | 1 721 | 1 421 | 2 021 |
| **Tout Claude réuni** (3 lignes Claude) | 71 | 31 100 | 2 132 | 394 900 |
| **Sponsorisé** | 8 | 7 978 | 302 | 74 200 |
| Non sponsorisé, même période (depuis le 17/07) | 119 | 16 100 | 1 338 | 1 400 000 |

Depuis le 01/08 seulement (compte déjà grand) : appli du quotidien 226 400 (5 vidéos) ; Claude Code résultat visible 98 950 (6) ; Claude chat 45 800 (15) ; astuce PC 38 850 (6) ; vie privée 16 100 (5) ; photo 10 700 (17) ; Claude Code liste 7 557 (19) ; autres IA 6 646 (8) ; actu 2 323 (8). Le classement ne change pas.

Photo, deux familles : **améliorer sa photo ou son produit** (bokeh, netteté, photo pro, restaurer, visuels produit ; vidéos 3, 22, 81, 85, 86, 94, 95, 98, 100, 104, 145, 153) = **14 800** de médiane ; **effet gadget** (lévitation, apesanteur, séries, Minecraft, note du visage ; vidéos 13, 14, 29, 97, 99, 101, 102, 103, 113) = **3 943**. Même décor, même montage, même durée : vidéo 104 « 6 codes secrets pour ChatGPT » (bokeh, peau, angles, avant/après sur des célébrités) 267 300 contre vidéo 99 « 5 codes secrets pour Gemini » (apesanteur, surréaliste) 3 884.

Par mois (toutes vidéos) : avril 9 480 (3 vidéos) · mai 3 497 (13) · juin 26 300 (25) · juillet 45 800 (19) · août 38 950 (14) · septembre 14 700 (23) · octobre 5 376 (31) · novembre 25 600 (31) · décembre 5 015 (17). En octobre il publie 31 vidéos dont beaucoup d'actus Anthropic et de listes de skills : médiane la plus basse depuis mai.

## 2. Durée
| Durée | Vidéos | Médiane | Vidéos ≥ 100 000 |
|---|---|---|---|
| ≤ 20 s | 12 | 10 687 | 4 |
| 21-30 s | 31 | 9 480 | 3 |
| 31-45 s | 51 | 13 400 | 10 |
| 46-60 s | 41 | 14 700 | 4 |
| > 60 s | 21 | 45 800 | 6 |
Corrélation de rang durée/vues : **0,1** (presque rien). Les vidéos de plus de 60 s qui marchent sont des listes riches (WhatsApp 74 s, maison 101 s, effacer sa vie 69 s, IA chinoises 66 s). Les très courtes qui marchent sont **une seule astuce** : Claude gratuit 12 s (126 000), YouTube tiret 16 s (339 000), shell:appsfolder 18 s (199 900), outils gratuits 19 s (261 900). Une très courte sans enjeu reste basse : réparer sa voiture 15 s (6 975), looksmaxxing 18 s (4 582).

## 3. Accroches : texte exact et vues
**Problème de tout le monde + geste gratuit**
- « Gmail te cache une fonctionnalité qui vide ta boîte mail » (alerte « compte presque plein, 97 % » à l'écran) — 226 400
- « Un tiret et plus aucune pub sur YouTube » — 339 000
- « L'astuce PC que personne ne connaît » (Windows + R → shell:appsfolder) — 199 900
- « Ton écran devient noir en jeu ? Fais ça » — 63 400
- « Claude a atteint sa limite ? Fais ça » — 45 800

**Nouveautés d'une appli que tout le monde a**
- « 4 nouveautés WhatsApp que presque personne n'a encore vues » — 1 400 000 (fin : « Enregistre la vidéo et partage-la dans ton groupe WhatsApp ! »)

**Gratuit**
- « Game over pour les consoles ? Des émulateurs gratuits et open source » — 439 000
- « Les MEILLEURS outils business GRATUITS en 2026 » (listes défilant trop vite pour être lues : on enregistre pour relire) — 261 900
- « Des dizaines de jeux cultes jouables directement dans ton navigateur » — 250 200
- « 6 alternatives chinoises aux IA payantes » — 224 500
- « Comment avoir Claude gratuitement pendant 6 mois » (12 s) — 126 000
- « Google vient de sortir 5 outils d'IA entièrement gratuits » — 9 964 (sans démo forte : « gratuit » seul ne suffit pas ; vidéos qui disent « gratuit » dans le titre ou la 1re phrase : médiane 9 291 sur 22)

**Première personne avec un résultat** (9 vidéos, médiane 45 800)
- « Claude a effacé ma vie d'internet » — 440 700
- « J'ai demandé à Claude de vendre tous les objets qui traînent chez moi » — 94 000
- « Comment j'ai hacké ma télé avec l'IA pour qu'elle devienne ultra rapide » — 71 900
- « J'ai demandé à Claude de construire tout mon arbre généalogique » — 65 300
- « J'ai demandé à Claude de me faire gagner 200 € de plus par jour » — 32 900

**Ordre** (11 vidéos, médiane 26 900)
- « N'ouvre plus jamais Claude sans ces 4 connecteurs » (métaphores : « un grand cru dans un gobelet en plastique ») — 336 300
- « Arrête de ruiner tes quotas de tokens avec des PDF ! » — 210 400
- « Ne jette pas ton vieux téléphone Android » — 51 400
- « Arrête de payer PowerPoint » (actu) — 1 768

**« X vient de tuer Y »** (17 vidéos dont le titre le dit, médiane 13 400 : ça dépend de la démo)
- Marche : « Claude vient de tuer les webdesigners » (dit à l'oral, 3 sites animés dès la 1re seconde) 511 300 · « Claude vient de tuer les architectes » (plan papier → maison 3D visitable, « 2 100 € » économisés) 259 000 · « Claude tue les concepteurs de sites » 224 200 · « Claude vient de tuer le métier de coach sportif » (agenda qui se décale) 193 400 · « Claude fait ton métré BTP sur Excel » 145 500 · « … les avocats » 71 400 · « … la finance » 61 100.
- Ne marche pas : « … Google Meet » (Claude Meetings, offres entreprises seulement) 1 978 · « Claude vient de tuer Canva, Figma… » (Claude Design, mai) 3 568 · « … Instagram » 4 387 · « … LinkedIn » 5 376 · « … les agences marketing » 6 693 · « Ce site tue les profs » 6 943 · « … les mécaniciens » 6 975 · « … YouTube » 7 557.
- Leçon : il faut un **résultat spectaculaire visible tout de suite**, une fonction **accessible au spectateur**, et un métier qui parle au **public du compte**.

**Liste numérotée** (titre qui commence par un chiffre : 35 vidéos, médiane 26 400, contre 14 400 pour le compte)
« Codes secrets » (24 vidéos, médiane 21 450) : Claude 6 vidéos → 45 150 (« 7 codes secrets pour Claude » 394 900 ; « 5 codes qui changent… Claude » 260 200) ; ChatGPT 4 → 90 615 (« 10 codes secrets qui rendent ChatGPT 10x meilleur » 172 900) ; Gemini 14 → 12 550 (« 4 codes pour rendre Gemini bien meilleur » 136 200, mais 3 884 à 4 489 pour les styles gadgets). Attention : ces « codes » ne sont pas de vraies commandes (vérité et prompts : skill `prompts-codes-ia`).

**Peur + action**
- « Ton PC a été piraté ? Vérifie ça » (3 vérifications) — 157 900
- « COMMENT UN HACKER VOLE TON MOT DE PASSE » — 41 000
- « Ton téléphone t'écoute, voilà comment l'arrêter » — 16 100 (et l'explication était exagérée)
- « Ton PC est-il en train de mourir ? » — 14 300
- « L'anonymat sur Internet, c'est terminé » — 13 400
La peur seule plafonne autour de 15 000 ; elle monte quand il y a un geste simple et que la menace touche tout le monde (piratage).

**Argent ou limite d'usage**
- « Fini la limite de tokens sur Claude » (Graphify, « 20 $ = 100 $ ») — 222 100
- « Arrête de ruiner tes quotas de tokens avec des PDF » — 210 400
- « 500 € par mois d'IA, et c'est rentable » — 2 021 (dépenser n'attire pas ; économiser, si)

## 4. Recette de forme qu'il répète
- 1re seconde : « Ok, … » + bulle de titre blanche + logo de l'outil (tenu devant lui ou incrusté) + résultat montré.
- Sous-titres mot à mot, un mot en italique ou en gras ; cadres rouges sur le bouton à toucher ; cartons AVANT (rouge) / APRÈS (vert).
- Écran en haut, visage en bas ; téléphone en grand au centre sur fond uni (vert, violet, dégradé rose).
- Relance au milieu d'une liste : « Et maintenant les 5 meilleurs… mais avant ça abonne-toi et enregistre ».
- Fin : « Le lien est en description » + phrase signature, ou « Enregistre / Partage ».
- Décor et phrase de fin fixes = on le reconnaît ; le décor change, la recette reste.
- La vidéo est sa propre preuve : « 7 effets de montage en une seule vidéo » (montée avec les effets) 71 000.

## 5. Description
- Modèle qui revient (101 vidéos sur 176) : « [titre] 👇 » puis les étapes avec des flèches : « Windows + R → tape : shell:appsfolder → clic droit → Désinstaller ».
- Prompt complet dans la description = raison d'enregistrer (CV, coach, prof de langue, codes).
- Chiffres : médiane 12 300 avec 👇, 25 600 sans. Ce n'est pas le 👇 qui fait baisser : il l'utilise surtout après juillet, quand il publie beaucoup plus de vidéos de niche. Aucune preuve que le 👇 ajoute des vues ; il sert à faire enregistrer et à donner les étapes.
- « Commente MOT » (au moins 5 vidéos : CV 52 800, codes 2 988, Maps 4 252, main 3 997, LinkedIn 5 376 ; médiane 4 252) : n'apporte pas de vues.

## 6. Republier
**Republication à l'identique (même vidéo ou même script)**
| Original → repost | Vues | Rapport | Écart |
|---|---|---|---|
| 152 → 159 WhatsApp | 1 400 000 → 203 300 | × 0,15 | 5 j |
| 130 → 137 shell:appsfolder | 199 900 → 25 600 | × 0,13 | 6 j |
| 144 → 161 sonnerie iPhone | 31 700 → 2 087 | × 0,07 | 15 j |
| 15 → 27 sites Claude Code (re-tourné, nouveau décor) | 167 800 → 511 300 | × 3,05 | 16 j |
| 82 → 111 Jarvis 9 étapes | 270 600 → 111 000 | × 0,41 | 30 j |
| 20 → 43 5 codes Claude | 2 988 → 43 000 | × 14,4 | 32 j |
| 19 → 44 4 codes Gemini | 136 200 → 93 100 | × 0,68 | 34 j |
| 18 → 45 QI | 9 433 → 74 500 | × 7,9 | 37 j |
| 35 → 62 Graphify | 222 100 → 96 100 | × 0,43 | 43 j |
| 32 → 64 coach sportif | 193 400 → 86 900 | × 0,45 | 48 j |
| 26 → 63 PDF → Markdown | 210 400 → 36 900 | × 0,18 | 54 j |
| 90 → 157 « tue les profs » | 6 943 → 3 713 | × 0,53 | 67 j |
Médiane : **× 0,44**. Ce qui monte : les vidéos ratées quand le compte était petit (n° 18, 20) et un re-tournage complet (n° 27).

**Même sujet retravaillé (nouvelle accroche ou nouvelle démo)**
| Original → nouvelle version | Vues | Rapport | Écart |
|---|---|---|---|
| 37 « Effacer son identité » → 110 « Claude a effacé ma vie d'internet » | 9 023 → 440 700 | × 48,8 | 105 j |
| 71 → 151 outils Google gratuits | 9 964 → 26 500 | × 2,66 | 90 j |
| 51 métré BTP → 173 plan → maison 3D | 145 500 → 259 000 | × 1,78 | 145 j |
| 125 → 139 télé (avec le dépôt et l'avant/après) | 71 900 → 126 000 | × 1,75 | 14 j |
| 21 → 60 prof de langue | 12 000 → 14 200 | × 1,18 | 56 j |
| 12 CV Claude → 33 CV ChatGPT | 52 800 → 46 600 | × 0,88 | 26 j |
| 79 4 connecteurs → 131 5 connecteurs | 336 300 → 81 300 | × 0,24 | 58 j |
| 26 PDF → 154 PDF (3e fois) | 210 400 → 21 500 | × 0,10 | 170 j |
| 130 → 166 shell:appsfolder (3e fois) | 199 900 → 12 300 | × 0,06 | 35 j |
Médiane : **× 1,18**. Un sujet déjà usé deux fois ne repart pas.

## 7. Ce qui fait peu de vues (les 25 plus basses, extraits)
CapCut sponsorisé 302 · couleurs/coiffure ChatGPT 1 284 · « Une IA a appelé la police » 1 338 · Cicada 1 346 · vlog Barcelone 1 421 · « Interdit d'insulter Claude » 1 519 · « La bonne IA au bon moment » 1 562 · « ChatGPT se souvient de tout » 1 729 · « Arrête de payer PowerPoint » 1 768 · « Que sais-tu de moi » 1 815 · « Un seul outil IA pour tout » 1 971 · Claude Meetings 1 978 · Minecraft 2 020 · « 500 € par mois d'IA » 2 021 · sonnerie (repost) 2 087 · logo skill 2 132 · Gemma 4 en local 2 223 · Pollo Motion 2 399 · YouTube sans Shorts 2 533 · Claude dans Excel 2 668 · 6 plugins Claude Code 2 694 · MiroFish 2 744 · « Gemini change ton visage » 2 773 · Brand Brain 2 833 · 5 codes Claude (juin) 2 988.
Points communs : rien à faire tout de suite pour le spectateur, public trop étroit (développeurs, entreprises), fonction payante ou réservée, sponsor, ou effet sans utilité.

## 8. Pièges (avec preuves)
- **Sponsorisé** (n° 50, 73, 96, 112, 123, 134, 175, 176) : Pollo AI (crédits, code promo PolloFR10, liens cutt.ly), Klap (1 essai puis environ 14,5 $/mois), Emergent (10 crédits/mois, hébergement 50 crédits), CapCut AI Edit (crédits). Médiane 7 978. Le même sujet Jarvis : guide gratuit 270 600 contre version sponsorisée Emergent 8 538.
- **Promesses fausses ou cachées** : Claude gratuit 6 mois (programme réservé aux grands mainteneurs open source, choix au cas par cas) ; Claude Corps 85 000 $ (autorisation de travailler aux États-Unis) ; « 5 certificats gratuits » (Google AI Essentials payant, examen Claude Architect réservé aux partenaires, 125 $) ; « postuler à 500 offres » (connecteur Indeed = recherche seulement) ; « Claude revient vérifier chaque semaine » (il faut une tâche programmée) ; santé + coach (États-Unis seulement) ; « 70x moins de tokens », « 85 % », « Wi-Fi ×8 » (chiffres de démonstration) ; « passe les détecteurs d'IA » (aucune garantie).
- **Démos mises en scène** : tableau « DONNÉES FICTIVES » visible à 33 s (vidéo 37) ; liens de photos qui ont l'air inventés (vidéo 53) ; « candidatures envoyées » fausses (vidéo 40).
- **Outils « gratuits » qui ne le sont pas** : 21st.dev Magic (clé API, peu de crédits puis abonnement), Sandcastles (39 $/mois), Perplexity en connecteur (clé payante), Higgsfield (crédits), MiroFish (API payante).
- **À ne jamais faire** : jailbreak (G0DM0D3, « God Mode » 33 600 vues, compte banni possible) ; jeux et émulateurs piratés ou « GTA VI » trompeur ; retoucher des célébrités ; chercher le visage ou l'e-mail d'autres personnes (PimEyes, FaceCheck, IntelBase) ; agent qui publie ou négocie seul sur Leboncoin ou Facebook (robots interdits) ; clé API visible à l'écran (21st.dev).

## 9. Classement des 176 vidéos (numéros de `transcriptions.md`)
- Claude chat : 1, 9, 12, 18, 20, 21, 24, 26, 28, 30, 31, 32, 34, 38, 39, 40, 42, 43, 45, 51, 52, 54, 55, 57, 58, 59, 60, 61, 63, 64, 67, 77, 78, 79, 83, 92, 96, 106, 108, 131, 132, 141, 148, 154, 173, 175
- Claude Code résultat visible : 15, 27, 47, 50, 91, 125, 139, 146, 147, 170
- Claude Code liste : 35, 36, 41, 48, 62, 70, 74, 75, 76, 80, 88, 107, 109, 115, 124, 127, 128, 133, 140, 143, 156, 158, 163, 168
- Photo / visuel : 3, 13, 14, 22, 29, 65, 81, 85, 86, 94, 95, 97, 98, 99, 100, 101, 102, 103, 104, 113, 145, 153
- Astuce PC : 130, 137, 164, 166, 169, 172, 174
- Appli du quotidien : 49, 69, 93, 116, 144, 152, 159, 161
- Vie privée : 37, 53, 56, 66, 105, 110, 122, 126
- Jeux : 136, 138
- Autres IA : 2, 4, 6, 7, 8, 10, 11, 16, 17, 19, 23, 33, 44, 71, 72, 73, 84, 112, 117, 134, 142, 151, 165, 171, 176
- Jarvis : 82, 111, 123, 155
- Site ou logiciel gratuit hors IA : 25, 46, 87, 89, 90, 129, 149, 150, 157
- Actu : 5, 68, 118, 119, 120, 121, 135, 160, 162
- Vlog / perso : 114, 167
- Sponsorisées (en plus de leur thème) : 50, 73, 96, 112, 123, 134, 175, 176
- Republications à l'identique (retirées des médianes par thème) : 27, 43, 44, 45, 62, 63, 64, 111, 137, 157, 159, 161
