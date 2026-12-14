# Astuces IA vues chez @hippo_vlt (vérifiées et annotées)

Source : vidéos de @hippo_vlt n° 004, 013, 057, 059, 061, 062, 072, 075, 087, 091, 145, 281. Les écrans ont été lus image par image ; ce qui est entre guillemets est recopié de l'écran ou de la parole.

## 1. Ne plus réexpliquer son contexte
- **Projets** (ChatGPT, et l'équivalent « Projets » de Claude) : un projet par domaine (chaque business, le sport, les cours). Dans « Sources », déposer **une fois** un document qui explique le projet. Les conversations d'un même projet se répondent : « par rapport à ce qu'on a dit dans ce projet… ».
- **Mémoire** (ChatGPT : profil > Personnalisation > Mémoire > Gérer) : on peut y enregistrer un raccourci. Le sien : quand il dit « même consigne », l'IA reprend automatiquement une méthode décrite. Il y enregistre aussi une préférence de longueur.
- Vérifier régulièrement ce que la mémoire a retenu : chez lui, elle contenait des informations personnelles d'une autre personne. Ne rien laisser de sensible dedans.
- Pour Claude Code chez Jilani, l'équivalent est le `CLAUDE.md` + le coffre Obsidian `cerveau` (voir le skill `systeme-agents`).

## 2. Faut-il « optimiser » ses prompts ? (test 061)
Il a comparé un prompt simple dicté et un long prompt « optimisé » par l'IA elle-même, pour la même image : les deux images sont presque identiques. Conclusion : parler normalement, mais **donner toute l'information utile** (« pour un bon résultat il faut de la matière »). La dictée aide : on parle plus vite qu'on n'écrit.
Attention : la dictée invente parfois une phrase entière sur un silence (« Sous-titres réalisés par la communauté d'Amara.org » est une hallucination connue). Relire avant d'envoyer.

## 3. Planche de personnage façon manga (Gemini, 004)
1. gemini.google.com, compte Google ; joindre 2 photos de la personne (avec son accord).
2. Prompt recopié de l'écran : « génère un character sheet sur fond blanc de cet personne en mode manga, il doit contenir, une vue de face, une vue de profil gauche, une vue de profil droite, une vue de dos, une vue de 3/4 ».
3. Inventer l'histoire en discutant, puis « fais les pages avec les cases ». S'il répond en texte : « il faut que ce soit une image ».
Utile pour : personnages récurrents de vidéos, dessins animés, cadeaux. Le mode le plus fort peut être payant : vérifier avant.

## 4. Prototypes de jeux et d'applis gratuits (Google AI Studio, 002, 281)
aistudio.google.com (gratuit avec un compte Google) : il y a fabriqué une petite appli d'architecture et un petit jeu « façon Pokémon » dont le héros est le chat de sa mère. « Le jeu bug », mais le prototype a suffi. Bon outil pour tester une idée de jeu en une soirée avant de la développer proprement (skill `jeux-video`). Ne pas reprendre les personnages ni le nom d'un jeu existant.

## 5. Cadeaux faits avec l'IA (281)
BD : personnages manga (§3) → découpage en pages → génération page par page → impression. Album photo sur Canva (gratuit). Petit jeu (§4).

## 6. Le modèle et l'environnement (145)
« Le modèle est le moteur, l'environnement (Claude Code, Codex…) est la voiture. » Écrire dans un chat, c'est n'utiliser que le moteur. Ce qui compte : l'IA qui a le plus de contexte sur toi, et un environnement qui peut agir (fichiers, outils, tâches programmées).

## 7. Catalogues de skills (075)
Il montre skillsmp.com, un catalogue de skills écrits par n'importe qui. Un skill peut lancer des commandes sur l'ordinateur : **ne jamais en installer un sans l'avoir lu entièrement**, préférer les dépôts connus avec une licence, et réécrire plutôt que copier (méthode « comparer plusieurs skills puis écrire le sien », skill `systeme-agents`).

## 8. Ce qu'il fait et qu'il ne faut pas copier
- Brancher toute sa boîte Gmail et ses plugins à un agent qui envoie des mails tout seul (091) : passer par des brouillons validés, ou un compte dédié.
- Filmer son écran avec des mots de passe visibles (091).
- Croire les rumeurs sans source (« watermark sur tous les textes de Claude », 092 ; « Claude Explore pas disponible en France, prenez un VPN », 303).
