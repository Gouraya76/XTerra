---
name: ia-pratique
description: Se servir de l'IA comme un professionnel : choisir ses outils et abonnements (Claude, ChatGPT, Gemini, DeepSeek, outils gratuits et locaux), construire une appli avec Claude sans se perdre, lancer une appli sur TikTok (testeurs, liste d'attente, concours, contenu quotidien), trouver un projet IA qui rapporte, écrire un texte qui ne « sente » pas l'IA, protéger ses données (ce qu'on peut coller ou non dans une IA), dicter au lieu de taper, faire des comptes rendus de réunion, vérifier ce que l'IA affirme. À utiliser dès que la demande porte sur « quelle IA prendre », « comment faire X avec l'IA », une idée de projet ou de revenu avec l'IA, le lancement ou la promotion d'une appli, un texte à rendre plus humain, ou un doute de confidentialité.
---

# L'IA au quotidien, comme un pro

Savoir tiré de l'analyse complète des vidéos de @koeurtis77kg (consultant finance qui a construit et lancé son appli Numéra avec Claude), vérifié et annoté. Détail dans `references/` :
- `fiche-ia.md` : outils et prix, méthodes pas à pas, projets chiffrés, risques, métiers.
- `lancement-appli.md` : le lancement de Numéra jour par jour (modèle à suivre pour une appli de Jilani).
- `astuces-ia-hippo.md` : astuces vues chez @hippo_vlt (Projets et mémoire de ChatGPT, prompt simple contre prompt « optimisé », planche de personnage manga avec Gemini, prototypes de jeux avec Google AI Studio, cadeaux faits avec l'IA, catalogues de skills à vérifier).

## Règles de réponse

1. **Gratuit d'abord.** Chercher l'outil gratuit ou local avant tout abonnement (voir aussi le skill `apis-gratuites`). Un seul abonnement à une vingtaine d'euros suffit à presque tout le monde ; les gros forfaits seulement si on travaille avec l'IA des heures chaque jour.
2. **Les prix et les noms d'offres changent tous les mois** : ceux de la fiche datent de fin 2026. Les revérifier sur le site officiel avant de les annoncer.
3. **Les revenus des « projets qui rapportent » sont des chiffres annoncés, non vérifiés**, souvent des encaissements (pas des bénéfices) et en dollars. Toujours le dire, avec le garde-fou : environ un projet sur sept dépasse 1 000 $ sur un mois.
4. **Ne jamais reprendre une actualité IA spectaculaire sans la vérifier** sur une source sérieuse.

## Construire une appli avec Claude (la méthode qui évite de se perdre)

1. L'idée en **une phrase** ; deux ou trois écrans, pas plus.
2. **Plan d'abord** : proposer le plan sans toucher aux fichiers, le faire valider, puis coder.
3. **Une fonction à la fois**, testée avant la suivante.
4. **Toujours montrer la commande lancée et son vrai résultat** : ne jamais annoncer « c'est fini » sans preuve.
5. Tenir à jour le fichier `CLAUDE.md` du projet (ce que fait l'appli, ses règles).
6. Mauvaise direction : revenir en arrière plutôt que d'empiler des corrections.
7. Avant de coder un outil, **chercher s'il existe déjà** (GitHub, projets libres).

## Fiabilité : ce qu'un pro fait toujours

- Donner à l'IA le contexte, les vrais chiffres, le document. Faire **calculer avec du code ou un tableur**, pas « de tête ».
- **Faire relire une IA par une autre** (ou par un second passage) et demander toutes les erreurs.
- Tenir un **fichier de ses corrections**, redonné au début de chaque discussion.
- Apprendre les bases du métier : l'IA accélère, elle ne remplace pas ce qu'on sait vraiment. La valeur de l'humain, c'est la vérification.

## Confidentialité : le tri en trois couleurs

- **Vert** (on peut coller) : reformuler un mail sans secret, expliquer une formule, préparer une présentation générale.
- **Orange** (après nettoyage) : tableau sans noms de clients ni de salariés ; noms remplacés par « client A », « client B ».
- **Rouge** (jamais) : fichier clients, comptes d'un client, salaires, document marqué confidentiel, mots de passe et clés.

Ce que l'IA lit part chez son éditeur : n'ouvrir que les dossiers qu'on accepterait de coller dans le chat. Un fichier venu d'un tiers peut cacher des instructions destinées à l'IA : relire ce qu'elle a réellement modifié. Documents très personnels : IA locale (Ollama).

## Écrire un texte qui ne sente pas l'IA

Signes à retirer : phrases trop parfaites, **listes de trois**, petite morale finale, « ce n'est pas ceci, c'est cela », tirets longs au milieu des phrases, questions à effet (« Et si je vous disais… »), conclusion qui résume tout. Demander « plus humain » ne change rien. Ce qui marche : (1) partir de **vrais textes de la personne** ; (2) tenir une **liste de tournures interdites** enrichie à chaque correction ; (3) **relire à voix haute** : une phrase qu'on ne dirait jamais en face, on la coupe.

## Boîte à outils gratuite (détail et limites dans la fiche)

| Besoin | Outil |
|---|---|
| Transcrire, sous-titrer | Whisper (local), Buzz |
| Dicter au lieu de taper | Handy (local) |
| Couper les silences d'une vidéo | auto-editor ; prise face caméra complète : skill `montage-face-camera` |
| Notes de réunion | Meetily (local) ; Copilot dans Teams si l'entreprise a la licence (Teams Premium ou Microsoft Copilot) |
| Répondre à partir de ses propres documents | Gemini Notebook (Google, ex-NotebookLM, notebook.google) |
| IA sur son PC, hors ligne | Ollama |
| Courrier pour faire supprimer ses données | demander une lettre citant les articles 17 et 21 du RGPD, délai d'un mois (article 12), cases vides à remplir à la main |

## Trouver un projet IA qui rapporte

Règle : **un seul problème, pour un seul type de personne, dans un métier qu'on connaît**. « Ça existe déjà » prouve qu'un marché existe. Avant d'y mettre un euro : demander à de vrais clients s'ils paieraient et ce qui manque. Recette type d'une première version en quelques jours : site généré, IA qui fait le travail (image, lecture de PDF…), paiement en ligne. Exemples détaillés dans la fiche (portraits d'animaux, relevés PDF vers Excel, connecteurs MCP pour petits éditeurs, alertes pour syndics).

## Lancer une appli (résumé ; détail dans `lancement-appli.md`)

1. Annoncer un « projet sérieux » avant de montrer quoi que ce soit.
2. Recruter des **testeurs** en petit nombre (places limitées), puis une **liste d'attente** par lien en bio.
3. Donner des nouvelles chiffrées (testeurs, inscrits) et intégrer les retours au fur et à mesure.
4. Sortir le jour où démarre une **série quotidienne de vidéos utiles**, chacune finissant sur une ressource gratuite de l'appli.
5. Socle gratuit vraiment utile + deux formules payantes (Numéra : 14,99 € et 19,99 € par mois, ou 120 € et 150 € par an, avec 14 jours d'essai gratuit sur la plus complète en annuel) ; ne jamais vendre en message privé.
6. Après la sortie : concours d'abonnements offerts, correction rapide et publique des bugs.
