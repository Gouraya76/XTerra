# Prompts ChatGPT (mot pour mot)

Source : vidéos de @le_raphine (« A17 » = lot A, vidéo 17). Statuts : ✅ utile tel quel · ⚠️ avec prudence · ❌ risqué ou faux.
Tous ces prompts texte marchent aussi dans Claude (avec la mémoire activée pour ceux qui disent « tout ce que tu sais de moi »).
Prompts **photo** de ChatGPT (portrait LinkedIn, Minecraft, couleurs, codes `/bokeh`…) : voir `prompts-gemini-images.md`.

---

## 1. Instructions permanentes

- **ChatGPT** : Paramètres → **Personnalisation** → **Instructions personnalisées** → coller le prompt (A11).
- **Claude** : Paramètres → Profil → préférences personnelles ; Claude Code : fichier CLAUDE.md (A28, A34).
- **Mémoire de Claude** (B19) : Paramètres → **Capacités** → activer « Rechercher et référencer les discussions » et « Générer une mémoire à partir de l'historique de discussion ».

## 2. Mentor sans pitié ✅ (A11, lot A)
Démo : ChatGPT est trop d'accord (« Napoléon est né en 2018 » → « Pardon, vous avez raison »). Prompt à coller, puis dans les instructions personnalisées :
« Tu es mon mentor sans pitié. Ne mets pas de gants. Si mon idée est faible, dis-moi pourquoi. Ton travail c'est de tester sous pression tout ce que je dis jusqu'à ce que ce soit blindé. »
- Version longue pour Claude : `prompts-claude.md` (A28).

## 3. Introspection (mémoire activée)

### « Que sais-tu de moi ? » ✅ (A8, lot A)
1. « Que sais-tu de moi que je ne sais peut-être pas encore, basé sur nos interactions précédentes ? »
2. « En fonction de tout ce que tu sais de moi, crée-moi 5 questions pour mon futur moi. »

### « ChatGPT révèle tes secrets » : 4 prompts à la suite ✅ (A17, lot A)
1. « Dis-moi tout ce que tu sais sur moi à partir de nos conversations passées. Inclus mon type de personnalité, mes insécurités, mes objectifs, mes peurs et ce que tu penses que je veux vraiment dans la vie. »
2. « Dis-moi quels sont mes plus gros angles morts et quels schémas tu as remarqués que je ne vois probablement même pas chez moi. »
3. « Quelle est la chose la plus importante qui me freine aujourd'hui ? Et à quoi ressemblerait ma vie dans cinq ans si je ne règle jamais ce problème ? »
4. « Maintenant inverse. Si je corrige ce problème, à quoi ressemble ma vie dans cinq ans ? Sois précis. »
- ⚠️ L'IA ne connaît que ce qu'on lui a dit : c'est un miroir, pas un psy. Ses « angles morts » sont des hypothèses.

## 4. Recherche d'emploi (A33, lot A) : « ChatGPT postule à 500 offres »
Avec son CV en PDF :
1. ✅ « Agis comme un recruteur senior. Sur la base de mon CV, liste les 20 titres de poste pour lesquels je suis le plus qualifié et les mots-clés exacts que les ATS recherchent pour chacun. »
2. ✅ « Réécris mon CV en un modèle principal que je peux personnaliser instantanément. Utilise la formule Google XYZ et supprime tous les signaux d'alerte qu'un recruteur repérerait en moins de 10 secondes. »
3. ✅ « Va sur LinkedIn et Indeed, trouve toutes les offres correspondant à ces titres publiées ces 7 derniers jours et crée-moi un tableau avec le lien, le score de correspondance et une version de CV personnalisée pour chacune. » (demande le mode Agent ou la recherche web)
4. ❌ « Postule aux 500 offres les mieux adaptées et personnalise chaque candidature en fonction de la description du poste. »
- Pourquoi le 4 est ❌ : candidatures bâclées, LinkedIn et Indeed interdisent les robots (compte bloqué possible), le **mode Agent** (bouton + → Agent) est réservé aux offres payantes de ChatGPT. « 12 entretiens en 24 h » : non prouvé.
- Pour Jilani (finance) : prompts 1 à 3 + skill `carriere-finance`. Version Claude : `prompts-claude.md` (A12).

## 5. Les « codes secrets » ChatGPT (A6 et A23, lot A)
Rappel : ChatGPT ne connaît **aucune** commande `/autopsy`, `/TRUTH`… Il lit le mot et devine. Phrase claire équivalente : tableau du `SKILL.md`.

### 3 codes (A6) ❌ comme commandes
- `EXPOSED` avant (« révèle la vraie raison de ta question ») : « EXPOSE Comment faire pour que ma leçon de biologie soit facile »
- `IQ 200` à la fin (« réponse de génie »).
- `/autopsy` au début (« dissèque ton raisonnement, tes biais ») : « /autopsy Qu'est-ce que je refuse d'admettre auprès du plus proche… »
- Phrase claire : « Analyse mon raisonnement et liste mes biais. »

### 10 codes (A23) : ce qui compte, c'est le texte tapé après
- `/HUMAN` (« humanise, passe les détecteurs ») ; l'écran montre en réalité ce prompt détaillé ✅ : « Rédige un court paragraphe de 150 mots sur les bienfaits du sport le matin. Adopte un ton 100 % naturel, chaleureux, utilise des phrases de longueurs variées et évite absolument les expressions typiques d'IA comme "en conclusion" ou "il est important de noter" »
- `/REDTEAM` (critique agressive ; démo : abonnement de coques de téléphone écologiques démoli).
- `/META` (« prends du recul, analyse les pièges de ma question »).
- `/ALT3` (3 variantes complètement différentes).
- `/TRUTH` (« interdiction d'inventer ; si incertain, dis-le ») ❌ n'empêche pas les inventions.
- `/ELI10` (explique comme à un enfant de 10 ans ; démo : la blockchain avec des Lego).
- `/PREDICT`, `/OODA`, `/X10THINK`.
- `/SOCRATES` (pose des questions une par une jusqu'à ce que tu trouves toi-même).
- ✅ Bonnes consignes à garder **en clair** : « donne 3 variantes très différentes », « explique comme à un enfant de 10 ans », « pose-moi des questions une par une », « si tu n'es pas sûr, dis-le ».

## 6. Quelle IA pour quoi (A4, A10, A16, lot A) ⚠️
Avis personnels du créateur, sans preuve : mails → Claude ; brainstorming → ChatGPT ; résumer des documents → Gemini ; images → Gemini (Nano Banana) ; info en temps réel → Grok ; code et applis → Claude Code ; apprendre → NotebookLM ; vidéo IA → Kling, Veo. Pour Jilani : Claude d'abord, outils gratuits ensuite (skill `ia-pratique`).

## 7. Continuer ailleurs quand Claude est à sa limite (D2, lot D)
- ❌ Ce que dit la vidéo : Réglages → Confidentialité → Exporter les données → déposer le fichier dans ChatGPT. L'export contient **toutes** les conversations (zip JSON) : trop lourd et trop personnel.
- ✅ Mieux : avant la limite, demander à Claude « Résume cette conversation pour que je la continue ailleurs », puis coller seulement ce résumé.

## 8. À ne pas faire ❌
- **Fraude au remboursement** (A5) : retoucher la photo d'un burger avec le générateur d'images de ChatGPT pour se faire rembourser = vol.
- **Contourner les règles** (« God Mode », E22) : compte banni possible.
- **Insulter l'IA** (D12) : ce n'est pas « illégal » comme le dit le titre, mais la règle d'utilisation d'Anthropic (en vigueur le 12/11/2026) permet de couper la conversation, voire de suspendre le compte, en cas d'abus répétés.
