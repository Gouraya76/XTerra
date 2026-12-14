---
name: prompts-codes-ia
description: Prompts prêts à copier (mot pour mot, avec leur source) et vérité sur les « codes secrets » des IA (Claude, ChatGPT, Gemini), tirés des 176 vidéos de @le_raphine. À utiliser dès que Jilani veut un prompt ou un « code secret » (/godmode, L99, /ghost, OODA, /redteam, /premortem, TLDR, /sources, /restore, /bokeh…), améliorer ou restaurer une photo avec Gemini ou ChatGPT (garder son visage, photo floue en net, portrait LinkedIn, changer le décor, visuels produit pour l'e-commerce, infographies, affiche de film), un prompt Claude pour un CV ou une recherche d'emploi, apprendre une langue (prof dans un Projet Claude), analyser une idée (mentor sans pitié, analyste rigoureux, avocat du diable), un document « À propos de moi », un Brand Brain (marque), un assistant type Jarvis, la maison intelligente ou une télé Android, vendre ses objets d'occasion, gagner de l'argent avec l'IA, introspection, ou économiser son quota Claude (PDF vers Markdown avec MarkItDown, Graphify, caveman, limites, Projets, tokens).
---

# Prompts et « codes secrets » des IA

Tirés de l'analyse complète des 176 vidéos TikTok de **@le_raphine** (lots A à E, analyse du 14/12/2026). Sources brutes : `sources/le_raphine/lotA.md` à `lotE.md` ; `transcriptions.md` pour un mot exact.
Astuces PC, Android, vie privée et outils gratuits : skill `astuces-numeriques`.

## Quand l'utiliser

Jilani veut : un prompt tout prêt ; un « code secret » vu sur TikTok ; améliorer une photo avec Gemini ou ChatGPT ; un visuel produit ; un prompt Claude pour son CV ; apprendre une langue ; un mentor qui critique ; un document « À propos de moi » ; un Brand Brain ; un assistant Jarvis ; la maison intelligente ; vendre ses objets ; économiser son quota Claude.

## La vérité sur les « codes secrets »

**Aucune IA n'a de commandes cachées.** `/godmode`, `L99`, `/ghost`, `PHD`, `/PROMAX`, `/raw`, `/TRUTH`, `/restore`, `/bokeh`… ne sont **pas** des fonctions officielles de Claude, ChatGPT ou Gemini. L'IA lit le mot comme du texte et **devine** l'intention.
- Les codes qui « marchent » sont ceux qui ont un **vrai sens** (OODA, TLDR, ELI10, red team, artifact, premortem, bokeh, exploded view…).
- Dans les démos, c'est **la phrase détaillée tapée avant le code** qui fait le résultat.
- Le résultat change d'un essai à l'autre.
- **Mieux : écrire la phrase claire.** Elle marche aussi bien, en français, dans toutes les IA.
- Seules vraies commandes : celles des **skills installés** dans Claude Code (`/arena`, `/effects`, `/yt-viral`, `/founder-pricing`…) ou créés avec `skill-creator`.
- ❌ « Passer les détecteurs d'IA » (`/ghost`, `/HUMAN`) : rien ne le garantit.
- ❌ `/TRUTH` n'empêche pas l'IA d'inventer.

### Codes texte les plus vus → phrase claire à écrire à la place

| Code (vidéos) | Phrase claire |
|---|---|
| `/godmode`, `L99`, `PHD`, `PhD level`, `/PROMAX`, `IQ 200`, `/X10THINK` (A1, A6, A19, A20, A24, B7, B8, C12) | « Réponds comme un expert du sujet : complet, précis, avec les détails techniques et les cas où ça ne marche pas. » |
| `OODA` (A1, A24, C12) | « Analyse avec la méthode OODA : Observer, Orienter, Décider, Agir, puis donne un plan d'action. » |
| `Artifact` (A1, A24, C12) | « Fais-en un artifact interactif (une petite appli qui marche dans le chat). » |
| `/ghost`, `/HUMAN`, `No AI` (A1, A23, A24, B22, C12) | « Écris comme un humain : phrases de longueurs variées, pas de "en conclusion", pas de tirets longs, pas de listes de trois. » (aucune garantie face aux détecteurs) |
| `/redteam`, `KillCritic`, `/devil`, `/roast`, `/raw` (A20, A23, A24, B22, B8, C12) | « Joue l'avocat du diable : trouve toutes les failles de mon idée, ne sois pas d'accord pour me faire plaisir. » |
| `/landmine` (A20, B7) | « Liste les risques cachés que je n'ai pas vus, du plus grave au moins grave. » |
| `/premortem` (B22) | « Imagine que ce projet a échoué dans 6 mois : explique pourquoi, cause par cause. » |
| `/grill` (B22) | « Avant d'écrire, pose-moi toutes les questions qui te manquent. » |
| `/steal` (B22) | « Voici une pub (ou un mail) qui a cartonné : sors-en les mécaniques que je peux réutiliser. » |
| `/brief`, `/caveman`, `TLDR` (A19, A20, B7, B8, B22) | « Réponds en 3 lignes maximum, sans introduction, sans perdre les chiffres importants. » |
| `/sources`, `/TRUTH` (A19, A23, B8) | « Cherche sur le web et donne une source cliquable pour chaque chiffre ; si tu n'es pas sûr, dis-le. » |
| `ELI10` (A23) | « Explique-moi comme à un enfant de 10 ans, avec une image simple. » |
| `ALT3` (A23) | « Donne-moi 3 versions très différentes. » |
| `/SOCRATES` (A23) | « Ne me donne pas la réponse : pose-moi des questions une par une jusqu'à ce que je trouve. » |
| `/META`, `EXPOSED`, `/autopsy` (A6, A23, A24) | « Prends du recul : analyse ma question elle-même, ses pièges, et les biais de mon raisonnement. » |
| `/PREDICT` (A23) | « Donne les scénarios probables, avec pour chacun ce qui le rendrait vrai ou faux. » |
| `TABLE` (B3) | « Mets ces informations dans un tableau comparatif. » |
| `V2` (B3) | « Réécris ta réponse plus courte et plus serrée. » |
| `/brainstorm` (B3) | « Propose-moi 30 idées variées, sans les juger. » |
| `/checklist` (B3) | « Transforme ce plan en liste de cases à cocher. » |
| `/proofread` (B3) | « Corrige les fautes et les tournures maladroites de ce texte, sans changer le sens. » |

Codes **images** (Gemini et ChatGPT : `/restore`, `/bokeh`, `/exploded view`, `/movieposter`…) : tableau complet avec phrase claire dans `references/prompts-gemini-images.md`.

## Règles de réponse

1. **Recopier le prompt en entier, mot pour mot**, avec sa source (lot + vidéo). Ne pas le « résumer ».
2. Donner le **statut** : ✅ utile tel quel · ⚠️ utile avec prudence · ❌ risqué ou faux (avec la raison).
3. **Signaler les prompts risqués** :
   - automatisation de Leboncoin / Facebook Marketplace (robots interdits, arnaques) ;
   - candidatures en masse (LinkedIn et Indeed interdisent les robots) ;
   - « note ton visage », « QI » (aucune valeur scientifique) ;
   - jailbreak (« God Mode », compte banni) ;
   - voyance (chiromancie) ;
   - photo de visage ou données de santé envoyées à une IA.
4. Adapter à Jilani : Claude d'abord ; outils **vraiment gratuits** ; Android et Windows (pas iPhone) ; pas de riba ni de spéculation.
5. Les chiffres des vidéos (« 4 entretiens en 24 h », « 200 €/jour », « 85 % de tokens en moins ») ne sont **pas prouvés** : le dire.
6. Si un prompt sert souvent, proposer d'en faire un **skill** (méthode B6 : conversation → `/skill-creator`).

## Index des fichiers

| Fichier | Contenu |
|---|---|
| `references/prompts-claude.md` | Tous les prompts Claude mot pour mot : CV, mentor impitoyable, analyste rigoureux, prof de langue (Projet), argent, idée d'appli, généalogie, humaniser, landing page, stratège Instagram, dessin → jeu, Arena, À propos de moi (50 questions), Brand Brain, Jarvis (HUD et cahier des charges complet), maison intelligente (10), télé Android, vendre ses objets, plan → maison 3D, prompteur, exemples des codes |
| `references/prompts-chatgpt.md` | Prompts ChatGPT : introspection (« que sais-tu de moi »), mentor sans pitié, recherche d'emploi (20 intitulés + ATS), codes ChatGPT, où mettre les instructions permanentes |
| `references/prompts-gemini-images.md` | Prompts et codes photo et visuels (Gemini et ChatGPT) regroupés par usage, avec la phrase claire : restaurer, garder son visage, portrait pro, décor, produits e-commerce, schémas, livres, cinéma et séries, logo animé (Google Flow), codes Gemini texte |
| `references/economiser-quota-claude.md` | PDF → MarkItDown (et le prompt de conversion), Graphify, caveman, Context Mode, mods vers Haiku, Projets, instructions permanentes, limite atteinte, ce qui est faux (« 70× », « 85 % », Claude Max gratuit…) |
