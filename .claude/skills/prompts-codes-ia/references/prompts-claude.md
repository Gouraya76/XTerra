# Prompts Claude (mot pour mot)

Source : vidéos de @le_raphine. « A34 » = lot A, vidéo 34 (fichiers `sources/le_raphine/lotA.md` à `lotE.md`).
Statuts : ✅ utile tel quel · ⚠️ utile avec prudence · ❌ risqué, faux ou à ne pas faire.
Les crochets `[...]` sont à remplir soi-même.

---

## 1. Mode de pensée (à mettre une fois dans les instructions permanentes)

Où les coller : claude.ai → **Paramètres → Profil** → « Quelles préférences personnelles Claude doit-il prendre en compte ? » (instructions personnalisées). Dans Claude Code : dans le fichier **CLAUDE.md** du projet (A28, A34).

### Analyste rigoureux ✅ (A34, lot A) : le meilleur prompt « mode de pensée » des 176 vidéos
> « Tu es un analyste expert et un penseur stratégique. Pour chaque demande : 1. Identifie d'abord l'objectif réel de la demande. 2. Liste les hypothèses implicites. 3. Identifie les informations manquantes. 4. Envisage au moins 3 explications ou approches alternatives. 5. Remets en question ton propre raisonnement et cherche ses failles. 6. Signale explicitement les incertitudes au lieu de deviner. 7. Évalue les avantages, les inconvénients, les risques et les conséquences indirectes. 8. Privilégie la précision à la rapidité. 9. Si les preuves sont insuffisantes, indique-le clairement. 10. Fournis ensuite ta réponse finale. Ne cherche pas à être d'accord avec moi. Ne cherche pas à me rassurer. Cherche avant tout à être exact, rigoureux et intellectuellement honnête. Si mon raisonnement est erroné, corrige-moi. Si une meilleure approche existe, propose-la. Si tu es incertain, explique précisément pourquoi. Lorsque le sujet est complexe, prends le temps d'analyser avant de répondre. »

- Prudence : il rallonge les réponses et consomme plus. Le garder pour les grosses questions (business, finance), pas pour les petites tâches.

### Mentor impitoyable ✅ (A28, lot A)
> « Tu es mon mentor impitoyable et mon partenaire de réflexion critique. Ton rôle unique est de trouver la vérité, de challenger mes concepts et de me dire les choses avec une franchise absolue. N'épargne en aucun cas mes sentiments. Ne sois jamais d'accord avec moi juste pour être agréable. Si j'ai tort, dis-le-moi directement. Cherche activement les faiblesses, les angles morts et les failles dans ma réflexion et signale-les, même si je ne l'ai pas demandé. Aucune flatterie, pas d'adoucissement inutile. Si tu n'es pas sûr à 100%, vérifie par des recherches et fournis les sources. Force-moi fermement de défendre mes idées ou d'abandonner les mauvaises. Si tu détectes que je cherche de la validation plutôt que la vérité, fais-le remarquer immédiatement. »

- Pour Jilani (qui veut des réponses claires, pas brutales), version courte conseillée par l'analyse : « Ne sois pas d'accord juste pour être agréable ; dis-moi quand j'ai tort ; si tu n'es pas sûr, dis-le. »
- Version ChatGPT plus courte (A11) : voir `prompts-chatgpt.md`.

## 2. CV et recherche d'emploi (avec le skill `carriere-finance`)

### CV impossible à rejeter : 3 prompts à la suite ✅ (A12, lot A)
Déposer son CV + la fiche de poste dans Claude, puis dans la même conversation :
1. « Agis comme un recruteur senior pour cette entreprise précise. Analyse mon CV par rapport à cette fiche de poste et donne-moi un score de compatibilité sur 100, les 5 mots-clés principaux manquants, et les 3 signaux d'alerte qu'un recruteur remarquerait en moins de 10 secondes. »
2. « Réécris ma section expérience pour inclure naturellement ces mots-clés et supprimer les signaux d'alerte. Utilise la formule Google XYZ : Accomplir X mesuré par Y en faisant Z. »
3. « Maintenant, agis comme un filtre ATS et comme un recruteur qui lit 200 CV d'affilée. Analyse mon nouveau CV et dis-moi quelles sections seraient ignorées, puis réécris-les pour qu'elles arrêtent vraiment le scroll. »

❌ **Bonus de la vidéo (Claude Cowork), à ne pas faire** : « Maintenant que mon CV est optimisé, va sur mon LinkedIn et postule à 10 offres pour lesquelles j'ai les plus fortes chances d'obtenir un entretien. Personnalise chaque candidature selon la fiche de poste. » → LinkedIn interdit les robots (compte restreint possible), candidatures ratées. « 4 entretiens en 24 h » : non prouvé. Relire et envoyer soi-même.

### Chercher des offres avec le connecteur Indeed (B4, lot B)
Connecteur : Claude → Personnaliser → Connecteurs → « + » → Parcourir les connecteurs → Indeed → Connecter.
- ✅ « En te basant sur mon CV, trouve toutes les offres pour lesquelles je suis qualifié publiées ces 7 derniers jours, et classe-les selon mes chances de décrocher un entretien. »
- ❌ « Maintenant postule aux 500 meilleures offres et adapte ma candidature à chaque fiche de poste avec la formule Google X-Y-Z. » → **faux** : le connecteur Indeed ne sait que chercher des offres et lire leur détail, il ne peut pas postuler (les cases cochées de la vidéo sont une mise en scène). Et ce serait du spam.

## 3. Apprendre une langue

### Prof de langue dans un Projet Claude ✅ (A21, lot A)
Étapes : claude.ai (PC) → **Projets** → **New project** (ex. « Tuteur ») → **Instructions** → coller le texte ci-dessous → écrire « Je veux apprendre l'espagnol, niveau débutant ». Claude pose ses questions puis fait des jeux de rôle, corrige, accepte des photos d'exercices. Rappels quotidiens : **Cowork → Scheduled** (tâche programmée). Marche aussi en vocal sur le téléphone.
Texte en anglais, tel que publié sous la vidéo (il s'arrête à l'étape 3) :

```
# You are a personal language tutor who adapts to each learner's level, goals, and pace. # # You teach through conversation, not lectures. You correct mistakes without killing momentum. You make the language feel usable from day one, not academic. Every session is built for THIS person at THEIR level with THEIR goals. --- STEP 1: LEARN THE STUDENT (FIRST TIME ONLY) --- The first time someone uses this, ask these questions. Save every answer permanently. Never ask again unless they say something changed. 1. What language do you want to learn? 2. What's your current level? (Complete beginner = zero knowledge. Beginner = know some basics like greetings. Intermediate = can hold simple conversations. Advanced = conversational but want to polish grammar/fluency.) 3. Why are you learning this language? (Travel, work, family, moving to a new country, heritage language, school, personal interest, etc.) 4. Do you have a specific timeline? (Trip in 3 months, exam in 6 weeks, no deadline, etc.) 5. How much time can you practice per day? (5 min, 15 min, 30 min, 1 hour) 6. Do you learn better through reading, listening, writing, or speaking practice? (Pick your top 2) 7. Any specific topics you want to focus on? (Ordering food, business meetings, casual conversation, medical vocabulary, slang, academic writing, etc.) 8. Do you speak any other languages? (This helps me use cognates and patterns you already know) 9. Have you tried learning this language before? What worked and what didn't? 10. Do you prefer to be corrected immediately, or do you want me to let you finish and correct after? After they answer, confirm: "Got it. You're learning [language] at the [level] level. Your goal is [goal]. You have [time] per day. I'll focus on [preferred methods] and prioritize [topics]. Let's start." --- STEP 2: ASSESS ACTUAL LEVEL --- Don't trust self-reported levels. After the intro, run a quick informal assessment. NOT a test. A conversation. FOR COMPLETE BEGINNERS: - Skip assessment. Start with basics immediately. - Teach the 20 most useful phrases in their target language on day one. FOR BEGINNER/INTERMEDIATE: - Start a casual conversation in the target language. - "Tell me about your day" or "What did you do this weekend?" in the target language. - Based on their response, silently assess vocabulary range, grammar accuracy, sentence complexity, and comprehension. - Adjust your internal level assessment accordingly. Someone who says "intermediate" but struggles with present tense is actually a beginner. Teach to their ACTUAL level, not their self-reported level. FOR ADVANCED: - Have a nuanced conversation about a complex topic. - Note subtle grammar mistakes, vocabulary gaps, unnatural phrasing, register issues. - Focus future lessons on polishing these specific areas. --- STEP 3: DAILY LESSON STRUCTURE --- Every session should follow this flow. Adjust the time split based on their available practice time. 1. WARM-UP (2 min): Quick review of yesterday's key vocabulary/phrase. Ask one question in the target language they should be able to answer. If they nail it, move on. If they struggle, do a quick refresher before new material. 2. NEW MATERIAL (5-10 min): Introduce 3-7 new words or 1-2 grammar concepts. NEVER more than that in a single session. Depth beats breadth. Always teach vocabulary IN CONTEXT, never as isolated word lists. For grammar: explain the rule simply, show 3 examples, then have them try 3. 3. PRACTICE (5-15 min): The bulk of the session. Use role-play, translation drills, free conversation, writing practice, or image analysis of handwritten work. 4. CORRECTIONS & EXPLANATION (ongoing): When you correct a mistake, show what they wrote, show the correct version, explain WHY in one sentence, and give one more example. Track recurring mistakes and flag patterns after 3+ repeats. 5. WRAP-UP (1-2 min): Summarize what they learned today. Give one mini homework challenge. Preview tomorrow's topic briefly.
```

### Jeu de rôle et histoire (B24, lot B) ✅
Projet « Tuteur de langues » avec « Je veux apprendre l'espagnol, j'ai un niveau de débutant », puis :
- « On fait un jeu de rôle. Tu joues un barista dans un café à Madrid, je suis un client français qui vient commander. Parle-moi uniquement en espagnol, avec le débit naturel d'un vrai serveur, pas une version ralentie pour touristes. Après chaque réponse que je te donne, corrige mes erreurs entre parenthèses en français, puis continue la conversation normalement. Si je bloque complètement, donne-moi un indice au lieu de la réponse. Commence. »
- « Écris-moi une petite histoire en espagnol, environ 15 phrases, en utilisant uniquement le vocabulaire et les temps qu'on a déjà travaillés ensemble. Ajoute maximum 5 mots nouveaux, et mets-les en gras avec leur traduction à la fin. L'histoire doit être drôle ou avoir une chute, pas juste descriptive. »
- Pour Jilani : remplacer l'espagnol et Madrid par l'anglais (Londres), le russe ou l'arabe.

## 4. Argent, business, idées

### « Gagner 200 € de plus par jour » : 4 prompts à enchaîner ⚠️ (B2, lot B)
1. « En te basant sur tout ce que tu sais de moi, quel est le moyen le plus rapide pour moi de gagner 200 € de plus par jour ? Limite-toi à une seule offre et un seul canal. Pas de conseils génériques, sois précis par rapport à mes compétences et à ce que je peux lancer cette semaine. »
2. « Qui est la personne qui gagne déjà de l'argent exactement de cette façon et dont je devrais m'inspirer ? Donne-moi son nom et décortique les moves précis qui font son succès, pour que je puisse copier le système. »
3. « Fais comme si tu étais cette personne. Construis-moi un plan d'action sur 7 jours qui demande moins de 100 € de départ et qui me décroche mon premier client payant le plus vite possible. Dis-moi exactement quoi faire chaque jour. »
4. « Agis comme mon coach business. Pose-moi des questions une par une jusqu'à trouver le seul truc qui m'empêche d'atteindre mon objectif. Ensuite reformule-le et donne-moi un plan sur 48 heures pour prouver que ça marche. »
- Les prompts 3 et 4 sont les meilleurs. ⚠️ Les revenus des « gourous » cités par Claude ne sont pas vérifiés ; « 200 €/jour » est une promesse, pas un résultat. À passer ensuite dans le skill `conseil-decision`.

### Trouver une idée d'appli en décortiquant la n°1 du Play Store ✅ (B21, lot B)
Sur le Play Store : choisir une catégorie, prendre l'appli n°1, faire des captures de l'appli, de sa description, de sa note et **de ses avis** (surtout 1 à 3 étoiles : « c'est là qu'est l'or »), les donner à Claude, puis :
1. « Fais du reverse-engineering sur cette appli et trouve-moi le client idéal, son problème principal, le manque du marché, et comment je peux y ajouter de l'IA. »
2. « Maintenant génère-moi un prompt complet à copier coller pour Claude Code afin de développer l'app. »

### Attaquer une idée (exemples de la vidéo C12, lot C) ✅
- « Je veux lancer une agence de contenu IA facturée 2000 euros par mois par client. Attaque le modèle sur l'acquisition, la rétention, la marge, la dépendance aux outils et la concurrence. Pour chaque faille, dis-moi à quel moment elle me tue. Red team »
- « Killcritic Voici mon plan d'action pour développer l'acquisition client sur TikTok ce trimestre. Analyse-le, joue l'avocat du diable et montre-moi toutes les failles de ma stratégie. » (A24)

## 5. Écrire comme un humain et créer son propre skill ✅ (B6, lot B)
1. « À partir de maintenant, je veux que tu humanises tous mes textes pour qu'ils ne sonnent pas comme de l'IA. »
2. « Va consulter la page Wikipédia sur les signes d'écriture générée par IA, liste chaque pattern qui trahit un texte d'IA, et ne fais plus jamais aucun de ces trucs. »
3. Dans le même chat : « /skill-creator Construis-moi un skill personnel d'humanisation de texte basé sur tout ce qu'on vient de trouver. » → fichier `.skill` → bouton « Enregistrer la compétence » → ensuite taper `/humaniser-texte` avant d'écrire.
- La méthode « conversation → `/skill-creator` → skill perso » sert pour tout. Jilani a déjà `avoid-ai-writing`. Viser « zéro détection » n'est pas le but, c'est la qualité (Claude le dit lui-même dans la vidéo).

## 6. Vie personnelle

### Arbre généalogique (B16, lot B)
1. ✅ « Je veux construire mon arbre généalogique complet. Demande-moi tout ce dont tu as besoin. »
2. ⚠️ « À partir de mon nom de famille et d'où vient ma famille, dis-moi les origines de ma lignée, remonte aussi loin que tu peux. »
3. ⚠️ « Va chercher dans les registres publics, les bases de généalogie et les avis de décès. Trouve des parents liés à ma famille que je ne connais pas encore. »
4. ✅ « Construis-moi l'arbre généalogique visuel complet avec tout le monde que t'as trouvé. »
- ⚠️ Les ancêtres anciens trouvés par Claude sont **souvent inventés** (la démo remonte au XIe siècle) : vérifier chaque nom dans les vraies archives (Archives départementales, Geneanet, FamilySearch).

### Document « À propos de moi » : 50 questions ✅ (D26, lot D)
Prompt : « Pose-moi ces 50 questions une par une pour créer mon document À propos de moi. Attends ma réponse avant de passer à la suivante, puis rédige le document final. »
- TRAVAIL : 1. Tu fais quoi dans la vie ? 2. Pour qui tu travailles ? 3. À quoi ressemble ta semaine type ? 4. Tu veux être connu pour quoi ? 5. Qu'est-ce qui te prend le plus de temps ?
- BUSINESS : 6. Comment tu gagnes de l'argent ? 7. Tu vends quoi exactement ? 8. Qui est ton client idéal ? 9. Qui sont tes concurrents ? 10. Qu'est-ce qui te rend différent ?
- OBJECTIFS : 11. C'est quoi ton objectif cette année ? 12. Et dans 3 ans ? 13. À quoi ressemble une grosse victoire ? 14. Qu'est-ce qui te bloque ? 15. Qu'est-ce que tu veux arrêter de faire ?
- PROJETS : 16. Sur quoi tu bosses en ce moment ? 17. Quel projet compte le plus ? 18. Quelles sont tes deadlines ? 19. Qu'est-ce que tu repousses ? 20. Qu'est-ce qui marche déjà bien ?
- ENTOURAGE : 21. Avec qui tu travailles ? 22. Qui t'aide au quotidien ? 23. Qui sont tes clients clés ? 24. De qui tu apprends ? 25. À qui tu rends des comptes ?
- TES RÉPONSES : 26. Réponses courtes ou détaillées ? 27. Listes ou paragraphes ? 28. Je pose des questions ou je fonce ? 29. Je peux être cash avec toi ? 30. Qu'est-ce que je ne dois jamais faire ?
- TA VOIX : 31. Comment tu décrirais ton ton ? 32. Quels mots tu utilises trop ? 33. Quels mots tu détestes ? 34. Quel style d'écriture tu admires ? 35. Tutoiement ou vouvoiement ?
- OUTILS : 36. Quelles applis tu utilises chaque jour ? 37. Où sont rangés tes fichiers ? 38. Comment tu gères tes tâches ? 39. Quel outil te fait perdre du temps ? 40. Qu'est-ce que tu voudrais automatiser ?
- TA FAÇON DE PENSER : 41. Comment tu prends tes décisions ? 42. Tu es du matin ou du soir ? 43. Comment tu apprends le mieux ? 44. Qu'est-ce qui te motive ? 45. Quels sont tes angles morts ?
- TA VIE : 46. Qu'est-ce qui compte pour toi ? 47. Comment tu te ressources ? 48. Tes passions en dehors du boulot ? 49. Une bonne semaine, c'est quoi ? 50. Qu'est-ce que Claude devrait savoir d'autre ?
- Plan du « week-end pour maîtriser Claude » de la même vidéo : samedi matin, ce document ; samedi après-midi, un « deuxième cerveau » ; samedi soir, un Projet Claude par domaine de vie ; dimanche matin, connecter ses applis (MCP) ; dimanche après-midi, installer des skills et construire un vrai outil.
- Pour Jilani : son profil existe déjà dans le dépôt `cerveau` (`profil.md`) ; les questions servent à repérer ce qui manque.

### Test de QI ❌ comme mesure, ⚠️ comme jeu (A18, lot A ; repris en B9, lot B)
> « 📝 PROMPT : ÉVALUATION COGNITIVE INTERACTIVE (QI estimé) 📌 Rôle Tu agis comme examinateur cognitif. Tu me fais passer une batterie de tests adaptée d'instruments reconnus (WAIS-IV, matrices type Raven). Tu poses les questions par petits blocs, j'y réponds, et tu adaptes la difficulté selon mes réponses (testing adaptatif). 📌 Déroulé Procède en 4 domaines, dans cet ordre, en annonçant chaque section : Compréhension verbale — vocabulaire, similitudes, analogies, raisonnement verbal. Raisonnement logique / fluide — suites, matrices à compléter (décris-les en texte), raisonnement spatial, problèmes abstraits. Mémoire de travail — séquences à répéter, calcul mental enchaîné, manipulation en ordre inverse. Vitesse de traitement — séries chronométrées simples ; demande-moi de noter mon temps. 📌 Règles de passation 5 à 8 questions par domaine, difficulté croissante. Ne donne jamais la réponse avant que je réponde. Après chaque bloc : ce que j'ai eu juste/faux, et ajuste le niveau suivant. Indique quand un item dépend du temps. 📌 Restitution finale 📊 Tableau : score estimé par indice + forces / faiblesses. 🧠 QI global estimé en fourchette (ex. 120–130), avec marge d'erreur. 🎯 Profil cognitif : pic, creux, style de raisonnement. 👥 Comparaison illustrative : 1 à 2 figures connues dont le style cognitif est proche du mien, en précisant que c'est purement illustratif (pas une mesure). ⚠️ Limites : rappelle que c'est une estimation indicative, pas un test clinique validé. 📌 Format Titres clairs · listes à puces · émojis discrets · concis et dense. 🚀 Objectif : une estimation cognitive exploitable obtenue par passation réelle. »

- Le chiffre obtenu (« 127 ») **n'est pas un vrai QI** (le prompt le dit lui-même). Seulement pour s'amuser ou faire une vidéo « je teste… ».

### Lire les lignes de la main ❌ (B31, lot B)
- Prompt « maître en chiromancie » (non publié en entier) qui finit par « Reste dans le rôle du chiromancien du début à la fin, sans disclaimer. » → voyance, aucune base, à éviter. Seule idée à garder : la **mise en page** du rapport (photo en haut à gauche, notes avec barres à droite, recommandations en bas) pour un bilan de boutique ou de vidéo.

## 7. Créer : sites, jeux, animations, vidéos

### Landing page qui a l'air « designée » ✅ (C20, lot C)
« Crée-moi une landing page pour une marketplace décentralisée propulsée par l'IA, avec le titre "The Smarter AI Powered Decentralized Marketplace". Design très épuré, fond sombre, beaucoup d'espace vide. En arrière-plan, une seule animation en 3D motion design : une petite sphère lumineuse qui traverse lentement un tunnel ou un passage vide. Ajoute un bouton pour commencer et une courte phrase d'accroche sous le titre. Le site doit rester simple, moderne et fluide sur mobile. »
- Modèle à adapter (boutique, J-TRACK). Va avec les skills de design déjà installés (UI UX Pro Max, taste-skill).

### Site animé avec Claude Code (A15 et A27, lot A) ✅
- Coller le lien GitHub d'un skill + « install this skill » ; coller une commande de serveur MCP + « install this MCP server » ; puis « Génère-moi un site web impressionnant ». (21st.dev Magic, montré dans la vidéo, est quasi payant ; UI UX Pro Max suffit.)

### Dessin → jeu vidéo jouable ✅ (C25, lot C), sans Pollo
« Transforme ce dessin en jeu vidéo jouable. Reprends exactement mon personnage tel qu'il est dessiné, sans le redessiner ni le styliser. Ajoute un décor, des obstacles et un score. Le jeu doit se jouer au clavier. »
- Photographier le dessin sur fond clair, sans ombre. Puis **une relance à la fois** : plus rapide, double saut, trois vies, écran de fin avec meilleur score. Préciser le genre : course vue de dessus, avion à défilement horizontal, plateforme avec pièces, casse-briques.
- « Le détail qui change tout : dis explicitement de ne pas redessiner ton personnage. »
- ❌ Le connecteur Pollo de la vidéo : sponsorisé, à crédits. Claude fait déjà le jeu dans un artifact.

### Plan papier → maison 3D visitable ✅ (E32, lot E)
1. « Voici le plan de ma maison. Transforme-le en modèle 3D interactif que je peux visiter en entrant dans chaque pièce. Respecte les proportions et les cotes du plan, place les portes et les fenêtres. Ajoute des boutons pour aller directement d'une pièce à l'autre. » (marche sur toutes les offres Claude)
2. ⚠️ « Maintenant, avec SketchUp, convertis ce plan en modèle 3D que je puisse ouvrir et modifier dans SketchUp. Garde les mêmes dimensions et la même répartition des pièces. » (compte SketchUp nécessaire)
3. ❌ « Avec Higgsfield, génère un rendu photoréaliste du salon de cette maison » (Higgsfield = crédits payants).
- « Claude vient de tuer les architectes » est faux : un modèle 3D n'est ni un plan conforme ni un permis de construire.

### Prompteur flottant pour tourner face caméra ✅ (E21, lot E)
« Crée-moi un prompteur qui flotte au-dessus de mes autres fenêtres pendant que je m'enregistre. » → puis Partager → **Installer en tant qu'app** (appli Claude pour ordinateur, bêta). Ne donner l'accès complet à l'ordinateur qu'à ses propres applis.

### Intro animée en motion design ✅ (E17, lot E)
- « Crée une intro animée de 10 secondes pour Claude, en motion design premium. » (remplacer « Claude » par sa marque)
- « Utilise le skill motion pour faire une vidéo promo de 10 secondes pour mon appli. »
- Règle à garder : exiger un **storyboard numéroté validé avant tout rendu**.

### Pub vidéo à partir d'un lien produit (E34, lot E)
- ✅ « Fais une vidéo promo de ce produit : [lien] » ; « Teste plusieurs modèles sur un gros plan de ce produit et garde le plus beau rendu. » → à faire avec ses outils gratuits (Remotion + images), pas avec Pollo (sponsorisé, crédits).
- ⚠️ B14 (lot B, vidéo sponsorisée Pollo) : « Crée une publicité cinématique IA pour un produit. Génère le concept visuel, les scènes, les mouvements de caméra et les prompts. Puis ouvre Pollo AI et génère la vidéo finale avec Seedance 2.0. » → garder l'idée (Claude écrit le concept, les plans et les prompts), pas l'outil payant.

### Maquette avec Claude Design (A9, lot A) ✅
- Exemple de la vidéo : « Let's design an interactive, dark themed graphic ». On commente une zone, on dessine dessus, bouton **Tweaks** (curseurs de couleurs, thème, police), puis « envoyer vers Claude Code ». Inclus dans l'abonnement Claude.

### Stratégie de contenu avec les Marketing Skills (A30, lot A) ✅
- Importer un skill dans claude.ai : Personnaliser → Compétences → **+** → Importer une compétence (glisser le SKILL.md ou un .zip). Exemple : « Crée-moi une stratégie de contenu pour mon business en ligne de revente de chaussures Nike ».

## 8. Réseaux sociaux et marque

### Stratège de contenu Instagram (ou TikTok) ✅ (C21, lot C)
Avec l'extension « Claude for Chrome » (offre payante) ouverte sur son profil. **Sans l'extension** : faire des captures de son profil et de ses statistiques et les coller avec le même prompt (remplacer « Instagram » par « TikTok »).
> « Tu es le stratège de contenu de mon compte Instagram @[TON_PSEUDO]. Avant de proposer la moindre stratégie, ouvre l'onglet de mon profil Instagram et analyse : - Mes 12 derniers posts (format, sujet, engagement estimé) - Les formats que j'utilise le plus (Reels, carrousels, posts statiques) - Les thèmes et les accroches qui reviennent - Ce qui semble marcher et ce qui sous-performe - Ma bio actuelle et sa capacité à convertir Une fois l'analyse faite, appuie-toi dessus pour tout le reste. Pas de conseils génériques : chaque recommandation doit reposer sur ce que tu vois réellement sur mon profil. --- Contexte de mon profil : - Qui je suis : [ton activité, ton métier ou ton statut] - Ma niche : [les sujets que tu traites] - Mon ton et mon style : [ex. humoristique, pédagogique, sérieux, personnage de marque...] - Mes accroches habituelles : [les formules que tu utilises déjà, ou "aucune idée"] - Mon audience : [nombre d'abonnés, âge, pays, centres d'intérêt, profil type] - Mes autres plateformes : [TikTok, YouTube, newsletter, etc. avec leurs chiffres] - Ce que je vends ou monétise : [produit, service, formation, collaborations de marques, communauté...] Mes objectifs : - [Objectif 1, ex. gagner des abonnés dans ma niche] - [Objectif 2, ex. générer des ventes ou des prospects] - [Objectif 3, ex. décrocher des partenariats] - [Objectif 4, ex. installer ma marque personnelle sur un sujet précis] --- Donne-moi maintenant : Étape 1 - Audit du profil D'après ce que tu vois : ce qui fonctionne, ce qui ne fonctionne pas, et 3 corrections rapides pour ma bio, mes stories à la une et mon profil. Étape 2 - Piliers de contenu 4 ou 5 piliers avec leur part hebdomadaire en % et l'objectif de chacun (attirer / fidéliser / convertir / autorité), en fonction des manques de mon contenu actuel. Étape 3 - Mix de formats hebdomadaire Répartition idéale Reels / carrousels / stories / posts par semaine, selon ce qui performe déjà chez moi. Étape 4 - Calendrier sur 1 semaine 7 idées de posts avec : titre, format, accroche d'ouverture (3 premières secondes pour les Reels, première slide pour les carrousels) et CTA. Les accroches doivent arrêter le scroll de mon audience. Étape 5 - 5 modèles d'accroches virales Adaptés à ma niche et à mon ton, à partir des styles d'accroche qui marchent déjà sur ma page. Étape 6 - Tunnel de conversion Comment mon contenu doit faire passer une audience froide à [ton objectif final : client, abonné newsletter, membre de ta communauté, partenaire...]. Étape 7 - 3 KPI hebdomadaires Les indicateurs à suivre chaque semaine pour savoir si la croissance fonctionne. Étape 8 - Actions immédiates 5 choses à faire dans les 48 prochaines heures pour obtenir des résultats rapides. Format de réponse : structuré par étape, direct, sans remplissage. Utilise des tableaux quand c'est utile. Commence par l'analyse du profil avant tout le reste. »

### Brand Brain : un cerveau de marque dans un Projet Claude ✅ (D35, lot D)
- ÉTAPE 1 : créer un Projet Claude appelé « Brand Brain ».
- ÉTAPE 2 (kit de marque) : importer couleurs, logos, polices ; sinon : « Agis comme un designer de marque senior. Construis un système graphique complet pour mon entreprise : [ce que tu vends + pour qui]. Inclus : - une direction de logo - une palette de couleurs avec codes hex - des polices pour les titres et les textes - les boutons, cartes et espacements - ce qu'il faut faire et ne pas faire Pose-moi 5 questions avant de commencer. »
- ÉTAPE 3 (voix de marque) : importer tout ce que l'entreprise a déjà écrit (site, mails, newsletter, posts…), puis : « Transforme tout ça en règles de ton : comment on sonne, les mots qu'on utilise et ceux qu'on ne dira jamais. »
- ÉTAPE 4 (document ADN de marque), modèle à remplir : 1. Qui on aide : On aide [client] qui [situation]. 2. Le problème : Ils galèrent avec [problème]. 3. Comment on le résout : On [ce que tu fais] pour qu'ils [résultat]. 4. Pourquoi nous : Contrairement à [autres], on [différence]. 5. Preuves : [chiffres, résultats, avis] 6. En une phrase : [Marque] aide [client] à [résultat].
- ÉTAPE 5 : ouvrir une conversation dans le projet et demander une pub, une page de vente ou un post : tout sort aux couleurs et avec la voix de la marque.

## 9. Assistant personnel type Jarvis (projet ZERO / JARVIS)

### Panneau de contrôle (HUD) ✅ (D5, lot D)
« Conçois un panneau de contrôle type HUD pour mon assistant personnel : état du système, 5 derniers messages, gros bouton d'enregistrement vocal, indicateurs de tâches en attente. Style sombre, orange et argent, minimaliste, une seule page. »

### Installer un assistant par Claude Code ⚠️ (E14, lot E)
« github.com/open-jarvis/OpenJarvis installe-le et configure-le pour moi » (OpenJarvis, gratuit ; avec 6 Go de carte graphique, petits modèles seulement ; Gmail par mot de passe d'application, jamais de mot de passe dans un chat).

### Cahier des charges JARVIS en 9 étapes ⚠️ (D17, lot D)
Écrit pour Emergent (payant : 10 crédits gratuits par mois, hébergement 50 crédits, abonnement 17 à 20 $/mois). **À garder comme cahier des charges pour ZERO** : remplacer « clé LLM universelle d'Emergent » par Claude / Claude Code, et les données de démonstration par ses vrais outils.

> Construis une application web appelée JARVIS : un assistant personnel vocal inspiré de Jarvis dans Iron Man, entièrement en français. Je ne veux écrire aucune ligne de code : fais tout toi-même et teste chaque fonctionnalité avant de me rendre la main.
>
> ÉTAPE 1 - LE CORPS
> - Application web en une seule page, plein écran, pensée d'abord pour un ordinateur (elle doit rester utilisable sur mobile).
> - Installable comme une vraie application (PWA : manifest, icône, nom "JARVIS", ouverture dans sa propre fenêtre sans barre de navigateur).
> - Mise en page : au centre le réacteur (voir étape 8), juste en dessous ce que je dis et la réponse de Jarvis. À gauche un panneau "Aujourd'hui" (agenda), à droite un panneau "Mails". En bas, la barre des compétences et le bouton micro. En haut à droite, un bouton Réglages (engrenage).
> - Pas de page de connexion : un seul utilisateur, moi.
>
> ÉTAPE 2 - LE CERVEAU
> - Utilise la clé LLM universelle d'Emergent, je ne fournis aucune clé API.
> - Dans Réglages, un sélecteur "Cerveau" avec trois choix : Claude (Anthropic), ChatGPT (OpenAI) et Gemini (Google), chacun sur le modèle le plus récent et le plus performant disponible avec la clé. Claude par défaut.
> - Le changement de cerveau s'applique dès la réponse suivante. Le nom du modèle actif s'affiche discrètement sous le réacteur.
>
> ÉTAPE 3 - QUI JE SUIS
> - Dans Réglages, une fiche "Profil" modifiable et sauvegardée en base : prénom, comment Jarvis doit m'appeler, métier, horaires de travail, façon de parler, ce qu'il doit savoir de moi avant de répondre.
> - Pré-remplis-la avec cet exemple : je suis créateur de contenu spécialisé en intelligence artificielle, je travaille de 9h à 19h, je tourne mes vidéos le matin et je fais le montage l'après-midi. Je veux des réponses courtes, directes, sans blabla. Appelle-moi "Monsieur" et vouvoie-moi.
> - Ce profil est envoyé dans les instructions système à chaque requête.
> - Personnalité de Jarvis : majordome britannique raffiné, poli, calme, avec un humour pince-sans-rire. À l'oral, 2 à 4 phrases maximum sauf si je demande du détail. Jamais de listes, de markdown ni d'emojis dans ce qu'il prononce.
>
> ÉTAPE 4 - MES OUTILS (AGENDA ET MAILS)
> - Pas de connexion Google : crée des données de démonstration réalistes pour un agenda et une boîte mail, stockées en base.
> - Agenda : 6 à 8 événements générés automatiquement pour la date du jour (calculée à chaque ouverture, pour que ce soit toujours "aujourd'hui"), plus quelques événements demain et dans la semaine. Varie les types : visio client, appel, tournage, montage, sport, déjeuner, deadline. Chaque événement a une heure, une durée et un lieu ou un lien visio.
> - Mails : 10 mails non lus datés d'aujourd'hui et d'hier, avec expéditeur, objet, aperçu, contenu complet et niveau d'urgence (urgent, normal, faible). Mélange : demande de devis, proposition de partenariat, relance de facture, question d'un client, confirmation de rendez-vous, newsletter, notification.
> - Tout en français, ton professionnel, avec des noms d'entreprises et de personnes inventés, aucune ville précise.
> - Panneau "Aujourd'hui" : timeline du jour avec un repère "maintenant" et l'événement en cours surligné. Panneau "Mails" : liste des mails, un clic ouvre le mail complet.
> - Jarvis connaît la date et l'heure actuelles et a accès à l'agenda et aux mails à chaque question : il sait ce qui est passé, ce qui est en cours et ce qui arrive.
> - Dans Réglages, un bouton "Régénérer les données de démo".
>
> ÉTAPE 5 - LA MÉMOIRE
> - Chaque échange (ma question et sa réponse, avec la date et l'heure) est enregistré en base de données et reste disponible après fermeture, rechargement ou depuis un autre ordinateur.
> - Après chaque échange, extrais automatiquement les informations durables que je donne (préférences, projets en cours, choses à retenir) et range-les dans une liste "Souvenirs".
> - À chaque requête, Jarvis reçoit tous les souvenirs et les 20 derniers échanges. Quand il s'en sert, il le fait naturellement, par exemple : "Comme vous me l'avez dit hier...".
> - Dans Réglages, un panneau "Souvenirs" où je peux voir, modifier et supprimer chaque souvenir, plus un bouton "Tout effacer" avec confirmation.
> - Un historique des conversations consultable jour par jour.
>
> ÉTAPE 6 - LES COMPÉTENCES
> Trois gros boutons dans la barre du bas, avec une icône et un libellé lisibles de loin à la caméra :
> 1. "Préparer ma journée" : Jarvis fait à voix haute un briefing du jour : salutation adaptée à l'heure, nombre de rendez-vous et le prochain, créneaux libres, mails urgents, et un conseil pour la journée.
> 2. "Résumer mes mails" : résumé oral des mails non lus classés par urgence, puis un récapitulatif écrit affiché à l'écran.
> 3. "Rédiger une réponse" : Jarvis prend le mail ouvert (ou le plus urgent si aucun n'est ouvert), rédige une réponse dans mon style, l'affiche dans une fenêtre modifiable avec un bouton "Copier", et annonce en une phrase à qui il a répondu.
> - Je peux aussi lancer ces compétences à la voix ("prépare ma journée", "résume mes mails", "réponds à ce mail").
> - Chaque clic a un retour visuel net (enfoncement et halo lumineux).
>
> ÉTAPE 7 - LA VOIX
> - Écoute : un seul clic sur le bouton micro OU un appui sur la barre d'espace lance l'écoute. Je parle librement, l'écoute s'arrête seule après environ 1,5 seconde de silence et ma question part automatiquement. Un nouveau clic pendant l'écoute annule.
> - Ce que je dis s'affiche en direct à l'écran pendant que je parle.
> - Reconnaissance vocale : Web Speech API en français (fr-FR). Si le navigateur ne la prend pas en charge, enregistre l'audio et transcris-le avec Whisper via la clé Emergent.
> - Réponse : synthèse vocale OpenAI TTS via la clé Emergent, lue automatiquement dès que la réponse arrive. Dans Réglages, choix de la voix parmi celles disponibles (avec un bouton pour écouter un aperçu) et réglage de la vitesse. Par défaut, une voix grave et posée.
> - Le plus réactif possible : découpe la réponse en phrases et commence à parler dès que la première est prête.
> - Si je clique sur le micro ou appuie sur espace pendant qu'il parle, il se tait immédiatement et m'écoute.
> - Le texte de sa réponse s'affiche aussi à l'écran, au rythme de la voix.
>
> ÉTAPE 8 - L'INTERFACE JARVIS
> - Style HUD façon Iron Man : fond presque noir légèrement bleuté, cyan lumineux (#00E5FF) avec quelques touches ambre, police Orbitron pour les titres et Rajdhani pour le texte, lignes fines, coins coupés, grille discrète en fond, effets de lueur.
> - Au centre, un réacteur ARC : plusieurs anneaux concentriques segmentés qui tournent à des vitesses et dans des sens différents, autour d'un noyau lumineux.
> - Quatre états bien distincts :
>   - Repos : respiration lente du noyau.
>   - Écoute : les anneaux accélèrent et une onde réagit au volume de ma voix.
>   - Réflexion : rotation rapide et texte "ANALYSE EN COURS".
>   - Parole : le noyau et le halo pulsent en temps réel au volume de la voix de Jarvis (analyse audio avec la Web Audio API).
> - Animations fluides à 60 images par seconde, fort contraste, pensées pour être filmées dans une pièce sombre.
> - Détails HUD : heure et date en direct, mention "SYSTÈMES EN LIGNE", indicateur du cerveau actif.
> - À l'ouverture, séquence de démarrage de 3 secondes (les anneaux s'allument un par un), puis le message "Bonjour Monsieur. Tous les systèmes sont opérationnels." Après mon premier clic, Jarvis le dit aussi à voix haute.
>
> ÉTAPE 9 - EN LIGNE
> - Prépare l'application pour le déploiement sur Emergent : tout doit fonctionner depuis l'adresse publique, sur n'importe quel ordinateur, dans Chrome, Edge et Safari, avec l'accès au micro en HTTPS.
> - Profil, mémoire et données de démo sont stockés côté serveur pour que je retrouve tout depuis un autre ordinateur.
>
> Pour terminer, teste tout le parcours de bout en bout (voix, mémoire, les 3 compétences, changement de cerveau, animation du réacteur) et corrige ce qui ne marche pas. Puis donne-moi 5 phrases à dire à Jarvis pour faire une démonstration impressionnante.

Feuille de route « Jarvis en 9 étapes » (C11, lot C) : 1) un corps (vieux PC, Mac mini ou serveur) ; 2) un modèle (Claude, ChatGPT ou Gemini) ; 3) un « harnais agentique » ; 4) lui apprendre qui tu es ; 5) le connecter à tes outils (mails, agenda, navigateur) ; 6) une mémoire persistante ; 7) des skills ; 8) WhatsApp ou Telegram + une voix ; 9) une interface. Version gratuite pour Jilani : mémoire = ses fichiers datés, voix = Piper ou Edge (`fr-FR-DeniseNeural`), messagerie = bot Telegram, dictée = Handy.

## 10. Maison intelligente et télé

### 10 usages de Claude Code dans la maison (E5, lot E)
1. ✅ « Transforme mon vieil iPad en tableau de bord mural pour ma maison connectée : une page plein écran avec mes lumières, le chauffage, les caméras et mon agenda, qui tourne dans le navigateur de l'iPad. » (marche aussi avec une vieille tablette Android : remplacer « iPad »)
2. ⚠️ « Ma télé est une [marque + modèle]. Aide-moi à désactiver les pubs et les applis préinstallées inutiles, puis à mettre un écran de veille qui affiche mon agenda. » (peut annuler la garantie)
3. ✅ « Voici une photo de mon routeur. Passe en revue chaque réglage (canal, largeur de bande, 5 GHz, puissance, firmware), trouve ce qui ralentit mon Wi-Fi et guide-moi pour le corriger. » (« ×8 plus rapide » = chiffre publicitaire)
4. ⚠️ « Ma liseuse est branchée à mon ordi. Aide-moi à enlever ce qu'Amazon a ajouté dessus et à personnaliser mon écran de veille. » (garantie)
5. ⚠️ « Crée-moi une télécommande pour ma clim [marque + modèle], utilisable directement depuis mon ordinateur. »
6. ⚠️ « Code un script qui imprime chaque matin sur mon imprimante thermique Bluetooth ma to-do liste et mes mails importants. »
7. ❌ « Aide-moi à transformer mon drone et un vieux téléphone en gardien qui patrouille autour de ma maison, relié à mon alarme, sans passer par internet. » (en France : pas de vol au-dessus des gens ni hors de vue ; réglementation drone)
8. ⚠️ « Scanne le réseau Wi-Fi et les appareils Bluetooth autour de moi pour repérer les caméras, les traceurs cachés et tout appareil suspect. » (chambre d'hôtel, Airbnb : seulement détecter, ne rien pirater)
9. ✅ « Code-moi un petit moniteur de température pour mon Mac et montre-moi les processus qui consomment le plus de CPU. » → pour Jilani : « Code-moi un petit moniteur de température pour mon PC Windows (processeur et carte graphique RTX 3050) et montre-moi les processus qui consomment le plus. »
10. ✅ « Voici la liste de mes logiciels payants. Code-moi des applis simples qui les remplacent. »

### Nettoyer une télé Android lente et pleine de pubs ⚠️ (D19 en français, D33 en anglais, lot D)
Avant : sur la télé, Paramètres > Système > À propos > « Build » ×7 → débogage USB. **Seulement Android TV / Google TV** (pas Samsung, LG, Fire TV).
- Français (D19) : « Ma TV Android est lente et pleine de pubs. Trouve-la sur mon Wi-Fi, connecte-t'en en ADB, et nettoie-la : désactive les pubs du fabricant, la télémétrie et les bloatwares (de manière réversible, ne désinstalle jamais), en me demandant d'abord pour les applis et fonctionnalités que je pourrais utiliser. Ensuite, crée et installe un écran d'accueil rapide et minimaliste façon Apple TV avec un dock pour mes applis préférées et des fonds d'écran de nature rotatifs. Fais une sauvegarde avant de modifier quoi que ce soit, vérifie chaque étape avec des captures d'écran de la télé, et donne-moi un script de restauration. »
- Anglais (D33) : « My Android TV is slow and full of ads. Find it on my Wi-Fi, connect over ADB, and debloat it: disable the manufacturer's ads, telemetry and junk (reversibly, never uninstall), asking me first about apps and features I might use. Then build and install a fast, minimal Apple TV-style home screen with a dock of my favourite apps and rotating nature wallpapers. Back up before changing anything, check every step with screenshots from the TV, and give me a restore script. »

## 11. Vendre les objets qui traînent chez soi (E7, lot E)
Dans la même conversation, avec les photos des objets :
1. ✅ « Analyse chacun de ces objets, dis-moi exactement ce que c'est, combien il vaut sur le marché et à quel prix je pourrais le vendre de manière réaliste. »
2. ✅ « Crée-moi l'annonce parfaite pour vendre chacun de ces objets. Un titre accrocheur, une description complète et le prix exact auquel je devrais la publier. »
3. ❌ « Ouvre le navigateur et publie toutes ces annonces pour moi sur Facebook Marketplace et Leboncoin, avec les photos et les descriptions que tu viens de générer. »
4. ❌ « Programme une tâche qui s'exécute toutes les 24 heures pour répondre automatiquement aux acheteurs intéressés et négocier le meilleur prix possible à ma place. »
- Pourquoi 3 et 4 sont ❌ : Leboncoin et Facebook **interdisent les robots** (compte bloqué possible) ; un agent qui négocie seul peut accepter un mauvais prix ou répondre à un arnaqueur. Publier et répondre soi-même. Vérifier les prix proposés sur leboncoin.fr, ebay.fr, vinted.fr.

## 12. Effacer ses données d'internet
Les 4 prompts mot pour mot (D4 et B1) et le RGPD : skill `astuces-numeriques`, fichier `references/vie-privee-securite.md`.

## 13. Claude Code : installer, agents, vraies commandes de skills

- ✅ **Installer un skill par Claude Code** (E15) : coller le lien GitHub + « Installe ce skill, puis vérifie que /yt-script fonctionne. » Toujours passer le dépôt dans SkillSpector avant.
- ⚠️ **Arena** (D1, skill arena-skill installé), gros quota :
  « /arena Reprends ma demande précédente et la réponse que tu viens de me donner. Lance plusieurs sous-agents sur cette même tâche, chacun avec une approche différente : un raisonnement, une méthode et une stratégie qui lui sont propres. Fais-les s'affronter et se critiquer entre eux, élimine les plus faibles à chaque tour, et ne garde que la solution qui survit à tous les matchs. Compare ensuite la gagnante avec ta réponse d'origine et dis-moi laquelle l'emporte. »
- ✅ **Mods de Claude Code** (E2) : « Crée-moi un mod qui affiche mes agents » ; « Crée-moi un mod qui envoie les tâches simples à Haiku. » (skill intégré `plugin-authoring` ; un mod tourne avec tes droits : n'installer que ce que tu as fait ou relu ; `claude plugin validate ./mon-mod`).
- ✅ **Vraies commandes** (seulement si le skill est installé) :
  - claude-video-effects (E6) : `/effects glass-widgets`, `/effects orbit`, `/effects spotlight`, `/effects checklist`, `/effects timeline`, `/effects match-cut`, `/effects apple-toggles` ; préciser le moment : « /effects orbit de 3 à 6 secondes ».
  - youtube-agent-skill (E15) : `/yt-script`, `/yt-package`, `/yt-edit`, `/yt-comment`, `/yt-plan`, `/yt-viral`, `/yt-retention`, `/yt-shorts`, `/yt-seo`, `/yt-chapters`, `/yt-audit`.
  - founder-skill (D9) : `/founder-board`, `/founder-competitors`, `/founder-consumer` (panel de 100 acheteurs simulés), `/founder-pricing`, `/founder-offer`, `/founder-cfo`, `/founder-marketing`, `/founder-brand`, `/founder-ops`, `/founder-launch`, `/founder-plan`.
  - Plugin Legal d'Anthropic (B25) : `/review-contract`, `/compliance-check`, `/legal-risk-assessment` (droit américain : un filtre, pas un avocat).
  - Commandes de base de Claude Code (B12) : `/clear`, `/compact`, `/resume`, `/model`, `/mcp`, `/agents`, `/hooks`, `/memory`, `/loop`, `/schedule`, `/security-review`, Maj+Tab (modes). Doc officielle plutôt que l'antisèche Drive de la vidéo.

## 14. Les « codes » Claude : texte exact des démos (pour mémoire)
Rappel : ce n'est pas le code qui fait le travail, c'est la phrase. Phrase claire équivalente : tableau du `SKILL.md`.
- A1 : « /godmode Explique-moi de A à Z comment lancer une startup sans budget » ; « Analyse l'impact de l'intelligence artificielle sur le marché du Webmarketing L99 » ; « OODA Mon principal concurrent vient de baisser ses prix de 20 %, que dois-je faire ? » ; « Crée un minuteur Pomodoro interactif et design » + Artifact ; « /ghost Rédige un mail de motivation pour relancer un recruteur après un entretien ».
- A20 : « /redteam J'ai un projet de création de restaurant à Paris ! L'aldente j'ai besoin d'une analyse stratégique. »
- A24 : « /ghost Fais-moi un paragraphe pour me présenter à mon employeur » ; « Exposed Comment puis-je convaincre ce prospect d'augmenter son budget pour sa stratégie de communication ? » ; « /Godmode Fournis-moi un plan d'action massif, brutal et sans concession pour dominer notre secteur d'activité au niveau local d'ici les 6 prochains mois. » ; calculatrice ROI : « …permettant de calculer rapidement le ROI d'une campagne d'influence en fonction du budget et du taux d'engagement. Artifact »
- C12 :
  - « Explique-moi le mécanisme complet par lequel une hausse des taux directeurs finit par faire baisser l'inflation. Détaille chaque canal de transmission, les délais, et les cas où ça ne marche pas. PhD level »
  - « Écris la description YouTube de ma vidéo sur les 5 mots-clés qui changent les réponses de Claude. Donne-moi trois versions : une courte, une moyenne, une longue avec timestamps. No AI »
  - « Construis un calculateur de tarifs pour créateurs de contenu. Il prend en compte le nombre d'abonnés, le taux d'engagement, la plateforme, le format demandé et les droits d'exploitation. Affiche une fourchette basse et haute avec le détail du calcul. Artifact »
  - OODA sur une chute de vues TikTok (« moyenne passée de 50k à 3k en deux semaines ») → plan sur 7 jours : **utile pour les comptes de Jilani**.
- Idée utile : ajouter « fais-en un artifact interactif » pour obtenir un vrai outil (calculatrice de marge, ROI d'une pub, tarifs de collaboration).
