---
name: systeme-agents
description: Construit et entretient le système d'agents de Jilani (ZERO / IA 0) comme une petite entreprise : quelle tâche devient un skill puis un agent, organigramme avec un chef par agent, mémoire partagée en fichiers datés, une conversation par agent, tâches programmées (point du matin, vérificateur de nuit, revue du dimanche), règles pour les clés secrètes et les actions qui engagent, un seul fichier d'instructions pour Claude, Codex et Gemini, et la méthode pour écrire un skill solide. À utiliser quand Jilani dit « organise mes agents », « crée un agent pour… », « automatise ça », « fais-moi une routine », « améliore ZERO », « revue de mes skills ».
---

# Système d'agents (méthode @hippo_vlt, adaptée à Jilani)

Source : 305 vidéos de @hippo_vlt (fondateur d'une agence d'IA pour cabinets d'architectes), en particulier 114, 120, 124, 145, 148, 191, 192, 223, 232, 238, 252, 257 et 261. Réécrit, vérifié, corrigé là où il se trompe.
Pour une équipe d'agents qui fait tourner **une boutique** (commandes, factures, SAV), utilise d'abord le skill `equipe-agents`. Ce skill-ci organise l'ensemble.

## 1. Quoi automatiser, dans quel ordre
1. Repère une tâche qui prend **plus d'une heure par jour** à Jilani (ou qui revient chaque semaine et l'ennuie).
2. Fais-la d'abord **à la main avec Claude**, une ou deux fois, et note tout ce que tu corriges (« trop d'écart », « c'est moche », « mauvais ton »).
3. Écris ces corrections dans un **skill** : un « cours » que l'IA relit à chaque fois. Si la tâche est longue, découpe-la en 2 ou 3 skills qui s'enchaînent.
4. Donne ces skills à **un agent** (`.claude/agents/<nom>.md`) qui fait la tâche seul.
5. Seulement ensuite, **programme-le** (tâche planifiée) s'il doit tourner à heure fixe.
Ne crée pas d'agent « pour avoir des agents ». Pas de tâche répétée = pas d'agent.

## 2. L'organigramme
- **Au centre : la conversation principale** (le « CEO »). Elle reçoit la demande de Jilani, la découpe, la confie aux agents, puis vérifie ce qui revient.
- **Premier cercle, les conseillers** : gardien de la mémoire (`gardien-memoire`), vérificateur (`verificateur-go`), avocat du diable (`avocat-du-diable`), plus les rôles du conseil (argent, vision, marketing, technique). Ils sont réunis par le skill `conseil-decision` pour les grosses décisions.
- **Deuxième cercle, les agents de métier**, chacun avec **un chef** : par exemple sous le marketing : script, montage (`relecteur-montage`), publication, carrousels, newsletter ; sous la technique : site, appli, sécurité.
- **Au bout** : les skills et les fichiers que chaque agent lit.
- Dans chaque fiche d'agent, écris en tête de description son chef et quand l'appeler. Garde une page `CARTE.md` (ou une note Obsidian) qui liste les agents, leur chef et leurs skills. Le créateur génère son schéma automatiquement à partir des fichiers : c'est toujours la fiche qui fait foi.
- **Une conversation par agent** dans un même projet Claude (« Équipe ») : chaque agent garde son fil, la conversation principale reste propre.

## 3. La mémoire partagée (le « deuxième cerveau »)
Tous les agents lisent les mêmes fichiers avant d'agir. Chez Jilani, c'est le coffre Obsidian `cerveau` (dépôt GitHub privé) et `Mémoire Claude/` pour JILANI MONEY. Modèle de fichiers numérotés et datés, à compléter dans le coffre : `references/modele-memoire.md`.
Règles :
- Une décision prise = une ligne datée dans le registre des décisions.
- Une question non tranchée = une ligne dans le registre ouvert, jamais une supposition.
- Un fichier « État actuel » avec un paragraphe « En une minute » en haut.
- Un fichier « Fil commun » où chaque conversation écrit en une ligne ce qu'elle a fait.
- Règle 8 : J-TRACK et JILANI MONEY ont des mémoires séparées.

## 4. Les tâches programmées (routines)
Modèles inspirés des siennes (barre latérale de son appli, vidéo 124), à créer **une par une**, seulement quand Jilani en a besoin. Détail et consignes : `references/routines-modeles.md`.
| Routine | Quand | Ce qu'elle fait |
|---|---|---|
| Point du jour | 7 h 45 (et 13 h 45 si utile) | Les 3 priorités du jour tirées des chantiers, ce qui est bloqué |
| Vérificateur de nuit | 6 h 30 | Le `verificateur-go` relit ce qui a été annoncé « fait » la veille |
| Revue du dimanche | dimanche | Liste à jour de toutes les règles, commandes, skills et agents ; ce qui a été créé dans la semaine ; ce qui ne sert plus |
| Veille | 1 fois par jour ou par semaine | Concurrents, nouveautés d'outils, sans rien publier |
Le créateur dit : « si tu ne sais plus ce qu'il y a dans tes fichiers, c'est que tu n'es pas productif ». La revue du dimanche sert à ça.
Pour une routine qui doit tourner la nuit avec des fichiers locaux, il faut une machine allumée (son « vieux Mac dans un coin »). Pour Jilani : le PC fixe avec la liaison `liaison-pc/`, ou les tâches dans le cloud.

## 5. Ce qu'un agent ne fait jamais seul
- Payer, rembourser, s'abonner, publier, envoyer un mail ou un message, signer, supprimer : **l'agent prépare en brouillon, Jilani valide**. (Le créateur garde lui aussi le bouton « envoyer » de ses mails.)
- Recevoir une clé secrète dans le chat. Une clé se colle dans une **fenêtre ou un terminal séparé** que Jilani ouvre lui-même, ou via la demande sécurisée de l'environnement. Le créateur montre un agent qui ouvre un terminal « Clé Brevo » à côté de la conversation : bonne idée. Mais son agent a ouvert ce terminal alors qu'une règle le réservait à un autre agent : écris la règle **et** vérifie qu'elle est respectée.
- Avoir plus d'accès que nécessaire : pas de droits d'administrateur sur un Discord, une boutique ou un compte mail « pour aller plus vite ».
- Piloter le navigateur ou l'ordinateur pour s'inscrire, acheter ou cliquer sur des boutons engageants sans validation.

## 6. Un seul fichier d'instructions pour toutes les IA
Le créateur dit « supprimez votre CLAUDE.md, appelez-le AGENTS.md » (vidéo 261). **Ne supprime rien.** Version sûre :
1. Écris les règles communes dans `AGENTS.md` (lu par Codex et d'autres outils).
2. Garde `CLAUDE.md` avec, en première ligne, `@AGENTS.md` (Claude Code importe le fichier), puis les règles propres à Claude.
3. Vérifie que Claude voit bien les règles : demande-lui de citer une règle qui n'est que dans `AGENTS.md`.

## 7. Écrire un skill solide
1. Ne copie jamais un skill d'internet tel quel (risque de code ou d'instructions cachées, et il ne colle pas à ta façon de faire).
2. Récupère **plusieurs** skills sur le même métier (licence ouverte).
3. Demande à l'IA un rapport : ce qui est vrai ou faux, ce qui se contredit, ce qui revient partout.
4. Écris le tien : ta méthode, tes outils, tes interdits, une liste de contrôle à la fin.
5. Ajoute un petit skill de style (« humaniser », voir `marque-perso-organique`) pour tout ce qui s'écrit.
6. Teste-le sur un vrai cas, corrige, recommence.
Agent « personnalité » : rassemble vidéos, livres et podcasts d'une personne, transcris, garde les idées qui reviennent dans **au moins 3 sources**. C'est une synthèse, pas la personne : ne l'utilise jamais pour parler en son nom.

## 8. Choisir le modèle et gérer le quota
- Le modèle est le moteur, l'environnement (Claude Code, Codex…) est la voiture. Ce qui compte le plus : l'IA qui a **le plus de contexte sur toi** (d'où la mémoire partagée) et un bon environnement.
- Les forfaits comptent l'usage par fenêtres de quelques heures et par semaine. Astuce du créateur : envoyer un premier message tôt le matin pour que la fenêtre se termine vers midi. Les règles des forfaits changent souvent : vérifie la page d'usage du compte avant d'en dépendre.
- Les conseils à 7 agents et les gros travaux vident vite un forfait (lui-même dit « ça part trop vite »). Mode express par défaut.

## 9. Liste de contrôle
- [ ] La tâche prend plus d'1 h/jour ou revient chaque semaine
- [ ] Faite d'abord à la main, corrections notées
- [ ] Skill écrit avec une liste de contrôle, testé sur un vrai cas
- [ ] Agent avec un seul job, un chef, les skills qu'il lit, ses interdits
- [ ] Aucune action qui engage sans validation de Jilani
- [ ] Aucun secret dans un fichier, un commit ou le chat
- [ ] Ligne ajoutée dans la carte des agents et dans le registre des décisions
- [ ] Le `verificateur-go` a rendu GO avant de dire « c'est fait »
