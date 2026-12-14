# Prompts et « codes » photo et visuels (Gemini et ChatGPT), par usage

Source : vidéos de @le_raphine (« C23 » = lot C, vidéo 23). Statuts : ✅ utile · ⚠️ avec prudence · ❌ risqué ou inutile.

**Rappel important.** `/restore`, `/bokeh`, `/exploded view`… ne sont **pas** des commandes de Gemini ou ChatGPT. Ce sont des mots de style que l'IA interprète. Le résultat change d'un essai à l'autre. La **phrase claire** (colonne de droite) marche aussi bien, en français. Si le résultat ne colle pas : ajouter le style, le décor et le format voulus (E4).

**Comment faire** : ouvrir Gemini (outil « Images » activé) ou ChatGPT → importer la photo → coller le prompt ou la phrase claire. Gratuit avec quota par jour.

**Vie privée** : envoyer son visage = donnée personnelle chez Google ou OpenAI. Seulement ses propres photos ; jamais la photo de quelqu'un sans son accord. Ne pas publier de retouches de célébrités ni vendre des visuels d'univers protégés (séries, films) : droit à l'image et droits d'auteur.

---

## 1. Restaurer, rendre net, améliorer une photo

### Image floue → nette (Gemini) ✅ (A22, lot A)
> « Restauration et amélioration d'image ultra réaliste. Restaure l'image floue/de mauvaise qualité téléchargée en un résultat net, propre, très détaillé et photoréaliste, tout en préservant exactement l'original. Préserve à 100 % l'identité, la structure du visage, l'âge, la couleur de peau, l'expression, le regard, les cheveux, la barbe, les dents, la pose, les proportions du corps, les vêtements, les accessoires, l'arrière-plan, le cadrage, l'angle de caméra, la direction de la lumière et la composition. Ne redessine pas, n'embellis pas, ne stylise pas, ne remplace pas, ne retire pas, n'ajoute pas, ne réinterprète pas et ne modifie pas l'apparence de la personne. N'invente pas de caractéristiques artificielles, de faux détails, une peau trop parfaite, des textures typiques de l'IA ou une reconstruction synthétique. Améliore uniquement la qualité technique : netteté naturelle, clarté, détails réalistes du visage et des textures, pores de peau, mèches de cheveux, yeux, lèvres, texture des vêtements, contours, réduction du flou, du bruit, de la compression et de la pixellisation, contraste, profondeur, plage dynamique et équilibre de la lumière, sans modifier l'ambiance originale. Photoréaliste uniquement. Aucun filtre beauté, aucune peau plastique, aucun excès de netteté, aucun HDR exagéré ni faux détails. Garde absolument tout identique. Améliore uniquement la qualité de l'image. »

- Limite : l'IA **invente** forcément des détails. Pour TERA 24 : ne jamais présenter une image restaurée comme une vraie photo d'archive sans le dire.

### Garder son visage identique (Gemini) ✅ (E12, lot E)
1. « Pose Edit : change uniquement l'angle de cette photo, comme si elle avait été prise en contre-plongée et de trois quarts. Garde mon visage strictement identique (traits, yeux, nez, bouche, barbe, grain de peau, lunettes), mes cheveux, mes vêtements et la lumière. Ne retouche pas et n'embellis pas mon visage. »
2. « Studio Quality : transforme cette photo en portrait de qualité studio. Améliore la netteté, la qualité et la lumière (éclairage doux type softbox, ombres propres, couleurs naturelles). Ne touche pas à mon visage : mes traits, ma peau, ma barbe et mon expression doivent rester exactement les mêmes. Pas de lissage, pas de filtre beauté. »
3. « Upscale : augmente la résolution de cette image en 4K. Garde exactement le même cadrage et le même format. Récupère les détails, enlève le flou et le bruit, sans rien inventer ni modifier. Mon visage, mes proportions et mes couleurs doivent rester identiques à l'original. »
- Ce qui marche, c'est la liste « garde X, Y, Z identiques », pas le mot « Pose Edit ».

### Codes de retouche

| Code (outil, vidéo) | Ce que ça fait | Phrase claire à écrire | Statut |
|---|---|---|---|
| `/restore` (Gemini, C23) | Répare une photo floue ou pixelisée | « Restaure cette photo floue : nette et détaillée, sans rien changer au contenu. » | ✅ |
| `/colorize` (Gemini, C23) | Colorise le noir et blanc | « Colorise cette photo noir et blanc avec des couleurs naturelles et réalistes de l'époque. » | ✅ vieilles photos de famille |
| `/hdreal` (Gemini, C27) | Vieille photo floue → HD | « Passe cette vieille photo en haute définition, sans changer les visages. » | ✅ |
| `/proshot` (Gemini, C27) | Qualité appareil photo pro | « Rends cette photo comme si elle avait été prise avec un appareil pro : netteté, lumière, couleurs, sans changer mon visage. » | ✅ |
| `/newbg` (Gemini, C27) | Nouvel arrière-plan naturel | « Remplace l'arrière-plan par [une forêt], lumière cohérente, garde la personne identique. » | ✅ |
| `/outfit` (Gemini, C27) | Tenue plus stylée | « Change seulement ma tenue pour [une tenue plus stylée], garde mon visage et ma pose. » | ✅ |
| `/together` (Gemini, C27) | Photo de couple à partir de deux photos | « Réunis ces deux personnes sur une même photo naturelle. » | ⚠️ jamais sans l'accord de l'autre personne |
| `/bokeh` (ChatGPT, C33) | Arrière-plan flou, sujet net | « Floute l'arrière-plan comme avec un objectif à grande ouverture, garde-moi net. » | ✅ miniatures |
| `/skinpro` (ChatGPT, C33) | Améliore la peau | « Atténue les imperfections de peau légèrement, sans effet plastique. » | ⚠️ retouche visible |
| `/topview` (ChatGPT, C33) | Vue du dessus | « Refais cette photo vue du dessus. » | ✅ |
| `/lowangle` (ChatGPT, C33) | Contre-plongée | « Refais cette photo en contre-plongée (vue d'en bas), même personne. » | ✅ |
| `/aesthetic` (ChatGPT, C33) | Rendu plus soigné | « Donne un rendu soigné et harmonieux à cette photo (couleurs, lumière). » | ✅ |
| `/mirrorselfie` (ChatGPT, C33) | Selfie classique → selfie miroir | « Transforme ce selfie en selfie pris devant un miroir. » | ✅ |

## 2. Portrait pro et photo de profil

### Portrait LinkedIn (ChatGPT) ✅ (A3, lot A)
Importer 3 photos de soi, puis : « Génère un portrait corporate ultra-réaliste en 4K au format 1:1 avec un éclairage de studio, et garde le visage de la personne exactement identique. »
- On peut changer le fond selon son secteur, la tenue (formelle ou décontractée), ou demander un rendu cinéma. Le visage n'est jamais « exactement » identique.

### Analyse couleurs et coiffures (ChatGPT) ✅ (A13, lot A)
> « En utilisant ce portrait, crée une analyse de couleur personnelle avec un diagramme en premier. Montre quelles couleurs de vêtements vont bien au sujet via une comparaison visuelle. Garde le texte minimal et évite les paragraphes. Utilise les mêmes photos pour construire la palette de couleurs. Ensuite, crée un graphique d'analyse de coiffures en utilisant ce portrait. Montre des comparaisons côte à côte de coiffures et de coupes pour mettre en valeur quels styles valorisent le plus la personne portraiturée et lesquels doivent être évités. Considère que différentes courbures et couleurs peuvent être appliquées et ne limite pas ton analyse de coiffure aux caractéristiques actuelles des cheveux. Fais-le de manière visuelle en premier lieu, uniquement avec des étiquettes courtes et sans paragraphes, crée une image. »

### Rapport « note ton visage sur 10 » ❌ (A14, lot A ; version anglaise D7, lot D)
> « Crée un rapport d'esthétique faciale propre, minimaliste et haut de gamme à partir de la photo importée, en utilisant un design éditorial noir et blanc avec des lignes fines, des cartes arrondies, un espacement généreux, une typographie moderne et une esthétique luxueuse et raffinée. Inclus une image isolée du visage de face, présentée comme un diagramme analytique d'évaluation de l'attractivité. Fournis une analyse honnête et objective du potentiel esthétique du visage, sans flatterie excessive, en te concentrant sur la symétrie, les tiers du visage, les proportions globales, l'espacement et la forme des yeux, l'harmonie du nez, les proportions des lèvres, la mâchoire, le menton, la structure des pommettes, la texture et le teint de la peau, la ligne capillaire, la coiffure, le grooming, l'harmonie générale du visage ainsi que le potentiel photogénique. Attribue des notes claires et réalistes à chaque grande catégorie, ainsi qu'une note globale de potentiel d'attractivité, en gardant des évaluations crédibles, utiles et non artificiellement gonflées. Inclus également des recommandations pratiques et réalisables afin d'améliorer le potentiel esthétique, notamment concernant le grooming, la coupe de cheveux, la barbe/pilosité faciale, la skincare, la forme des sourcils, la posture, la perte de poids, de légères procédures esthétiques, le style vestimentaire et la présentation en photo. Garde un ton raffiné, direct et constructif, élégant, crédible et facile à comprendre, avec un accent mis sur des améliorations concrètes qui s'appuient sur les points forts déjà existants du sujet. »

Version anglaise « looksmaxxing » (D7) :
> « Create a clean, minimal, high-end facial aesthetic report based on the uploaded photo, using a black-on-white editorial design with thin linework, rounded cards, generous spacing, modern typography, and a refined luxury feel. Include an isolated front-facing image of the face, presented as an analytical attractiveness-assessment diagram. Provide an honest, objective evaluation of facial attractiveness potential, avoiding excessive flattery and focusing on symmetry, facial thirds, overall proportions, eye spacing and shape, nose harmony, lip proportions, jawline, chin, cheekbone structure, skin texture and tone, hairline, hairstyle, grooming, overall facial harmony, and photogenic potential. Assign clear, realistic scores to each major category, along with one overall attractiveness-potential score, keeping the ratings grounded, useful, and not artificially inflated. Include practical, achievable recommendations to improve attractiveness potential, covering grooming, haircut, facial hair, skincare, eyebrow shaping, posture, weight loss, minor aesthetic procedures, styling, and photo presentation. Maintain a refined, direct, constructive tone that feels elegant, credible, and easy to understand, with an emphasis on actionable improvements that build on the subject's existing strengths. »

- Pourquoi ❌ : la « note » n'a **aucune valeur scientifique**, et le prompt pousse vers « perte de poids, procédures esthétiques » : peut faire du mal (surtout à des ados). Gardé pour mémoire seulement ; idée de contenu « l'IA me note » à manier avec prudence.

## 3. Changer de décor ou d'univers en gardant la personne

### Toi dans Minecraft (ChatGPT) ✅ (A29, lot A) : modèle réutilisable « garde la personne, change tout le décor »
> « En utilisant l'image fournie comme référence de sujet principal, préservez l'intégrité anatomique, l'expression, la tenue vestimentaire et la pose exacte de la personne au premier plan. Substituez intégralement l'environnement d'arrière-plan par une reconstitution complexe et fidèlement rendue d'un biome de Minecraft généré de manière procédurale. Ce biome doit être composé exclusivement de blocs de voxel distincts, adhérant strictement à la grille de textures 16x16 pixels caractéristique du moteur de rendu de Minecraft. Incluez des éléments structurels spécifiques comme des blocs d'herbe, de terre, de pierre, des troncs d'arbres à base de blocs de chêne, et des structures de feuillage. Assurez-vous qu'une structure notable, telle qu'une maison de villageois en pavés ou une entrée de mine, soit visible à mi-distance. Appliquez un modèle d'éclairage d'ombrage dynamique (type shaders OptiFine) avec une lumière du jour douce et directionnelle provenant d'un soleil carré dans le ciel. Le ciel doit être bleu clair avec des nuages volumétriques cubiques. Le premier plan (la personne) doit être parfaitement intégré à cet environnement de blocs, avec un léger éclairage réfléchi (ambient light) des blocs adjacents sur leur peau et leurs vêtements, mais sans pixeliser le sujet. »

### Codes de style (fun, cinéma, séries)

| Code (outil, vidéo) | Ce que ça fait | Phrase claire | Statut |
|---|---|---|---|
| `/movieposter` (ChatGPT, C26) | Affiche de film | « Fais de cette photo une affiche de film [genre], avec titre "[titre]" et typographie de cinéma. » | ✅ niche cinéma |
| `/levitation` (ChatGPT, C26) | Tu flottes en méditation | « Montre-moi en lévitation, en position de méditation. » | ⚠️ gadget |
| `/tinyplanet` (ChatGPT, C26) | Effet petite planète | « Transforme ce paysage en effet "petite planète" à 360°. » | ⚠️ gadget |
| `/ghostwalk` (ChatGPT, C30) | Silhouette fantôme floue | « Fais de moi une silhouette fantôme avec flou de mouvement, comme si je traversais le décor. » | ✅ visuels What if |
| `/underglasseditorial` (ChatGPT, C30) | Portrait derrière une vitre | « Portrait derrière une vitre avec reflets et condensation, style magazine. » | ✅ |
| `/secretgarden` (ChatGPT, C30) | Jardin luxuriant | « Place-moi dans un jardin luxuriant et secret. » | ⚠️ |
| `/photobooth` (ChatGPT, C30) | Bande de photomaton | « Fais une bande de photomaton avec 4 poses différentes de moi. » | ✅ |
| `/royalpalace` (ChatGPT, C30) | Palais, dorures, couronne | « Place-moi dans un palais royal : dorures, marbre, couronne. » | ⚠️ |
| `/timecollapse` (ChatGPT, C30) | Plusieurs époques superposées | « Superpose plusieurs époques sur cette photo (passé, présent, futur). » | ✅ histoires, What if |
| `/griffondor`, `/squidgame`, `/thewalkingdead`, `/strangerthings`, `/casadepapel` (ChatGPT, C31) | Toi dans une série | « Mets-moi dans l'univers de [série], avec la tenue et le décor typiques. » | ⚠️ pour le fun, pas pour vendre |
| `/thebeatles`, `/rollingstone`, `/peakyblinders`, `/bettercallsaul`, `/jackreacher` (Gemini, C32) | Pochette années 60, couverture rock, gangster années 20, avocat, héros imposant | « Refais ma photo dans le style de [film/série/pochette] : tenue, lumière, grain d'époque. » | ⚠️ niche cinéma, droits |
| `/gravityshift`, `/surreal`, `/fashionscrapbook`, `/doublexposure`, `/1985` (Gemini, C28) | Apesanteur, tableau surréaliste, carnet de mode, double exposition, photo années 80 | « Fais une double exposition : mon portrait mêlé à [un décor]. » / « Donne-lui le grain et les couleurs d'une photo de 1985. » | ⚠️ gadget (sauf `/doublexposure` pour une affiche) |

Pour la niche cinéma de Jilani : `/movieposter`, `/peakyblinders`, `/bettercallsaul`, `/thewalkingdead`, `/strangerthings`, `/timecollapse`, `/doublexposure`.

## 4. Visuels produit pour l'e-commerce (photo du produit + mot)

| Code (outil, vidéo) | Ce que ça fait | Phrase claire | Statut |
|---|---|---|---|
| `/meta ads` (Gemini, C14) | Pub complète pour les réseaux | « Fais une pub prête à publier sur Instagram pour ce produit : accroche, mise en scène, format carré. » | ✅ |
| `/blueprint` (Gemini, C14, C23) | Plan technique façon schéma bleu | « Dessine ce produit comme un plan d'ingénieur sur fond bleu, avec cotes et légendes. » | ✅ (cotes inventées) |
| `/professional showcase`, `/showcase`, `/premium showcase` (Gemini, C14, C15, C23) | Shooting studio, vitrine haut de gamme | « Photo studio haut de gamme de ce produit : fond uni, lumière douce, reflets propres. » | ✅ |
| `/3D billboard` (Gemini, C14) | Affiche géante dans une ville | « Montre ce produit sur une affiche publicitaire géante en 3D dans une grande ville. » | ✅ |
| `/360view` (Gemini, C15) | Produit sous plusieurs angles | « Montre ce produit sous 4 angles différents sur une même image. » | ✅ |
| `/Xray` (Gemini, C15) | Rendu rayon X | « Montre l'intérieur de ce produit façon radiographie. » | ⚠️ intérieur inventé |
| `/explode`, `/exploded view` (Gemini, C15, E4) | Vue éclatée pièce par pièce | « Fais une vue éclatée technique de ce produit, chaque pièce séparée et légendée, fond blanc » (texte exact de l'analyse E4) | ⚠️ pièces inventées |
| `/teardown pièce par pièce` (Gemini, E4) | « Rapport de démontage » | « Fais un rapport de démontage de ce produit, pièce par pièce, avec des étiquettes. » | ⚠️ pièces inventées |
| `/reveal en mode pub cinématique` (Gemini, E4) | Affiche pub studio | « Fais une affiche publicitaire cinématique de ce produit, lumière dramatique, slogan court. » | ✅ |
| `/droneview` (Gemini, C15) | Vue aérienne façon drone | « Montre ce produit vu du ciel, comme filmé par un drone. » | ✅ |
| `/adcreative` (Gemini, C15) | Pub prête à poster | « Crée une pub prête à poster pour ce produit, avec texte court et appel à l'action. » | ✅ |
| `/newspaper ad` (Gemini, C23) | Pub façon presse écrite | « Fais une pub de ce produit comme dans un journal imprimé. » | ✅ |
| `/minimal poster` (Gemini, C24) | Visuel minimaliste | « Affiche minimaliste de ce produit : beaucoup de vide, une couleur, un titre. » | ✅ |
| `/herooffer minimal` (Gemini, C24) | Visuel promo du produit | « Visuel promo épuré : le produit au centre, l'offre en gros, rien d'autre. » | ✅ |
| `/cleanflyer` (Gemini, C24) | Flyer épuré | « Flyer épuré pour ce produit, qui ne fait pas "généré par IA". » | ✅ |

❌ **Pièces et cotes inventées** (vue éclatée, démontage, rayon X) : ne jamais s'en servir comme fiche technique de vente (publicité trompeuse).

## 5. Schémas, explications, révisions (Gemini)
Méthode (C10) : écrire une **demande précise**, puis ajouter le mot de format à la fin. Exemples exacts de la vidéo C10 (lot C) ✅ :
- « Un chat qui essaie de convaincre son humain qu'il n'a pas encore mangé. Six cases, avec les dialogues, le chat qui déploie une stratégie de plus en plus élaborée, et une chute à la dernière case. /comic-strip »
- « Compare le chat, le chien, le furet, le perroquet et le poisson rouge comme animal de compagnie en appartement. Critères : bruit, coût mensuel, temps d'entretien, tolérance à l'absence, capacité d'affection. Note sur 10 et classement final. /decision-matrix »
- « Explique pourquoi le café te réveille. L'adénosine, les récepteurs, l'effet rebond de l'après-midi, et pourquoi ça marche moins bien avec le temps. Souligne les mots clés et fais des flèches entre les étapes. /handwritten »
- « Un garage encombré transformé en atelier de menuiserie. Montre l'état actuel avec le bazar, les vieux cartons et l'espace perdu, puis l'après avec l'établi, le rangement mural, l'éclairage et la zone de découpe. /before-after »
- « Pourquoi une équipe de foot perd tous ses matchs. En surface : les défaites, les buts encaissés, les sifflets. En dessous : la préparation physique, les tensions dans le vestiaire, le recrutement, le style de jeu, la gestion du club. /iceberg »
- « Le parcours d'un client dans une salle de sport, de la pub Instagram jusqu'au réabonnement à un an. Cinq étapes, avec le pourcentage de gens perdus à chaque niveau et la raison principale de l'abandon. /funnel »
- « Place les tâches ménagères sur deux axes : à quel point c'est chiant, et à quel point ça se voit quand c'est fait. Vaisselle, aspirateur, lessive, poussière, vitres, frigo, joints de douche, ranger le placard. Nomme les quatre cases. /quadrant »

| Code (vidéo) | Phrase claire | Statut |
|---|---|---|
| `/comic-strip` (C10) | « Fais-en une BD de [6] cases avec dialogues et une chute. » | ✅ |
| `/decision-matrix` (C10) | « Tableau de décision : notes sur 10 selon mes critères, puis le gagnant. » | ✅ |
| `/handwritten` (C10) | « Présente-le comme des notes manuscrites : mots soulignés, flèches. » | ✅ |
| `/roadmap` (C10) | « Feuille de route en phases, avec objectifs et tâches. » | ✅ |
| `/before-after` (C10) | « Image avant / après côte à côte. » | ✅ |
| `/iceberg` (C10) | « Schéma iceberg : ce qu'on voit en surface, les causes cachées dessous. » | ✅ |
| `/one-pager` (C10) | « Le projet résumé sur une seule page. » | ✅ |
| `/funnel` (C10) | « Entonnoir par étapes avec le % de pertes à chaque niveau. » | ✅ |
| `/infographic` (C10) | « Infographie claire avec chiffres et icônes. » | ✅ TERA 24 |
| `/quadrant` (C10) | « Matrice à 4 cases sur deux axes, nomme les cases. » | ✅ |
| `/cheatsheet` (C23) | « Fiche récap d'une page sur [sujet]. » | ✅ |
| `/flashcard`, `/flashcards` (C23, C29) | « Cartes de révision question / réponse. » | ✅ |
| `/mindmap` (C23, C29) | « Carte mentale des idées principales. » | ✅ |
| `/sketchnotes` (C29) | « Notes visuelles dessinées (sketchnotes). » | ✅ |
| `/educationalcomics` (C29) | « Raconte-le en BD éducative. » | ✅ |

⚠️ **Livres** (C29 : photo de la couverture + `/mindmap`, `/sketchnotes`, `/flashcards`, `/educationalcomics`) : à partir de la seule couverture, Gemini résume de mémoire et peut inventer. Lui donner des pages ou un résumé fiable.

## 6. Logo animé avec Google Flow ✅ (C13, lot C)
Étapes : labs.google/flow → Nouveau projet → Paramètres de l'agent : vidéo **9:16**, x1, modèle (Omni 1.1 Flash a été **retiré le 05/12/2026** : prendre Omni 1.2 Flash ou Veo 3.1 Lite) → Enregistrer → « + » → importer le logo → « Ajouter au prompt » → coller le prompt → Approuver → 3 petits points → Télécharger (720p, 1080p…). 50 crédits gratuits par jour.
Prompt exact (anglais) :
> « Vertical 9:16 clean 3D motion design animation of the Domino's Pizza logo. A red square panel slides in from the left and a blue square panel slides in from the right. They snap together in the center, then rotate 45 degrees into a diamond. Three white dots appear on the red side, one white dot on the blue side. Studio lighting, soft shadows, dark charcoal background that turns warm off-white. Colors: Domino's red and Domino's blue only, pure white dots. Smooth snappy motion, no camera shake. Logo centered, held still at the end. Negative: no text, no pizza, no people, no particles, no glitch, no distortion, no horizontal format. »

- Modèle à adapter : remplacer le nom du logo, décrire ses formes et ses couleurs, **garder la ligne « Negative »**. Jilani a aussi le skill `logo-animation`.

## 7. Gemini en mode texte : les « codes » (A19, lot A ; B8, lot B)

| Code | Exemple de la vidéo | Phrase claire | Statut |
|---|---|---|---|
| `/PROMAX` (au début) | « /promax Comment réussir sa dissertation sur le marketing digital en années de master ? » | « Réfléchis en profondeur, comme un expert, avant de répondre. » | ❌ comme commande |
| `/raw` (au début) | « /raw Est-ce que tu penses que je peux vraiment vivre de la création de contenus vidéos ? » | « Sois franc, ne me donne pas raison pour me faire plaisir. » | ❌ comme commande |
| `TLDR` (à la fin) | | « Résume en 3 lignes sans perdre l'essentiel. » | ✅ abréviation connue |
| `/sources` (au début) | « /source L'IA va-t-elle vraiment supprimer des millions d'emplois en France d'ici 2050 ? » | « Cherche sur le web et donne une source cliquable pour chaque affirmation. » | ✅ si Gemini fait une recherche web ; utile pour vérifier une actu TERA 24 |

## 8. Où trouver d'autres prompts d'images
- ✅ **meigen.ai** (B29) : galerie gratuite ; chercher un style → « Copier le prompt » → coller dans Gemini ou ChatGPT.
- ⚠️ **inspova.ai** redirige vers yesand.ai : gratuité non confirmée.
