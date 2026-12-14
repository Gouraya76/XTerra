# Fiche de savoir : @koeurtis77kg, lot « intelligence artificielle »

**Source.** 50 transcriptions automatiques (22/09/2024 au 12/12/2026), lues en entier ; 9 vidéos de 2024-2025, hors sujet, sont ignorées. 15 vidéos clés ont été réécoutées (Whisper) et revues image par image, plus la vidéo du 13/12 sur l'abonnement Numéra. **[écran]** = lu à l'image, pas dit.

**Limites du lot.** Restent absents : la « commande complète » anti-style IA et la phrase pour Gemini Notebook, annoncées « dans la légende » (la légende récupérée ne contient que le titre) ; les « 4 phrases » des réflexes (vidéo non revue). La vidéo sur les comptes rendus ne donne aucune consigne de rédaction. Aucune commande n'est montrée pour Whisper ni auto-editor. Aucune vidéo CV/ATS dans ce lot. Publication sur les stores non détaillée.

## 1. Outils IA cités

### Assistants et abonnements

| Outil | Usage selon lui | Prix cités |
|---|---|---|
| **Claude** (Anthropic) | Son préféré « pour bosser sérieusement » : longs documents, analyse de fichiers, code, projet suivi sur plusieurs jours ; se trompe « un peu moins ». Le gratuit crée déjà des fichiers Excel et de petites pages web. | Gratuit ; Pro 20 $/mois, 17 $ si payé à l'année [écran] (« 20 € » dans une autre vidéo) ; Max 100 $ ; Ultra 200 $ [écran, page tarifs de claude.com] |
| **ChatGPT** (OpenAI) | « Pour tout faire un peu » : images, voix, petites questions. « Gardé pendant longtemps ». | Gratuit ; Go 8 € avec publicité ; Plus environ 23 € en France ; Pro dès une centaine d'euros |
| **Gemini** (Google) | Pratique car relié à tout Google ; il a l'offre AI Pro. | Gratuit ; Google AI Plus 5 € (4,99 € [écran]) |
| **DeepSeek** (Chine) | Tâches longues et répétitives (recherche web, bouts de code) ; refuse moins que Claude ; utilisé par l'API, payée à l'usage. | Appli gratuite ; API « au moins 15 fois moins chère que Claude Opus, jusqu'à 30 fois à certaines heures » |

**Son conseil** [écran, en trois cases] : 1. le gratuit pour commencer ; 2. un seul abonnement à 20 €, celui qu'on utilise déjà le plus ; 3. le reste si vraiment besoin (gros forfaits pour qui fait travailler l'IA des heures chaque jour). Son choix : Claude au quotidien, DeepSeek à l'usage, Claude servant à « réfléchir et vérifier » ce que DeepSeek rend.

Offres Claude [écran] : Pro comprend Claude Code ; Max donne 5 fois l'usage de Pro ; Ultra, 10 fois.

Remarque de vérification : le nom « Ultra » est bien celui de la page officielle filmée en novembre 2026 ; il est plus récent que mes connaissances. Prix en dollars, hors taxes, à revérifier sur les sites officiels. Le « 30 fois moins cher » dépend du modèle comparé et de tarifs en heures creuses.

### Autres outils

- **Claude Code** : lit et écrit les fichiers du projet, lance les commandes ; dans le terminal, l'éditeur de code, l'appli de bureau ou le navigateur.
- **Cowork** (appli Claude sur ordinateur) : on lui ouvre un dossier (cours, factures) ; il lit, range, crée des fichiers, et demande avant de supprimer.
- **Tâche planifiée Claude** : résumé de l'actualité chaque matin, ordinateur éteint. **Claude pour Excel** : module dans Excel, dès Pro.
- **Whisper** (OpenAI, github.com/openai/whisper [écran]) : gratuit, local ; transcrit avec l'instant exact de chaque mot ; exporte un fichier SRT.
- **Handy** (handy.computer [écran]) : dictée gratuite, open source, locale ; Windows, Mac, Linux ; modèles Whisper ou **Parakeet V3** (le sien, prévu pour tourner sans carte graphique). Installation sous Windows [écran] : `winget install cjpais.Handy`, avec la mention « paquet non officiel · sinon : github.com/cjpais/Handy ».
- **auto-editor** (github.com/WyattBlue/auto-editor [écran]) : gratuit ; coupe seul les silences.
- **HyperFrames** (HeyGen, github.com/heygen-com/hyperframes [écran]) : gratuit ; « Write HTML. Render video. » : une page web devient une vidéo.
- **Blender** : 3D gratuite, pilotée par Claude via le module **mcp-for-blender** (github.com/ahujasid/mcp-for-blender [écran]).
- **Granola** (granola.ai) : notes de réunion ; offre Basic gratuite à historique limité (« 30 jours », dit-il), Business à 14 $ par utilisateur et par mois ; notes stockées sur un cloud AWS aux États-Unis [écran].
- **Meetily** (github.com/Zackriya-Solutions/meetily [écran]) : équivalent gratuit, open source, local ; transcription Whisper ou Parakeet, sans robot dans l'appel ; savoir qui a dit quoi est payant, dit-il.
- **Buzz** (github.com/chidiwilliams/buzz [écran]) : gratuit, hors ligne, basé sur Whisper ; transcrit un fichier audio.
- **Gemini Notebook** (notebook.google [écran] ; « ex-NotebookLM » selon lui) : gratuit ; jusqu'à 50 sources (PDF, cours, vidéos YouTube publiques et sous-titrées) ; répond seulement à partir d'elles. Exemple : y mettre 10 vidéos d'un créateur, demander une fiche, puis des questions pour se tester.
- **Ollama** (ollama.com) : IA sur son PC, gratuite, hors ligne une fois téléchargée. Commande [écran] : `ollama run gemma4`, qui télécharge Gemma 4 de Google (« 6 à 10 Go » ; variantes de 4,6 à 9,5 Go [écran]). Pour les documents personnels.
- **Lovable** (on décrit le site, l'IA le code), **Stripe** (paiement), **Gelato** (impression à la demande et envoi d'objets), **TrustMRR** (trustmrr.com, classement de revenus lus sur le compte Stripe des projets).
- **IA de la recherche Google** : modèle **Gemini 4 Hydrogen**, annoncé le 12/11/2026 [écran, blog.google].

Remarque de vérification : renommage de NotebookLM, Gemini 4 Hydrogen, Gemma 4 et tarifs Granola sont plus récents que mes connaissances, à revérifier. Le descriptif de Meetily filmé annonce l'identification des locuteurs en local : le « payant » est à vérifier.

## 2. Méthodes pas à pas

### Faire une appli avec Claude (07/12/2026)

Il sait coder et code avec Claude. Erreur à éviter : demander « fais-moi une appli » d'un coup.

1. Idée en une phrase (exemple : appli de budget où l'on saisit ses dépenses et voit ce qui reste en fin de mois) ; deux ou trois écrans, pas plus.
2. Test gratuit : Claude gratuit fabrique une petite page qui fonctionne dans la conversation (un « artifact » [écran]), pour juger l'idée avant de payer.
3. Vraie appli : Claude Code, dans l'abonnement Pro (« 20 € par mois », dit-il).
4. Mode plan d'abord : Maj+Tab ; Claude propose un plan sans toucher aux fichiers ; on lit, on corrige, puis seulement on laisse coder. [écran] : on peut aussi écrire `/plan` devant une demande, ou lancer `claude --permission-mode plan`.
5. Une fonction à la fois (d'abord « ajouter une dépense »), testée soi-même avant la suivante.
6. Demander toujours la commande lancée et son résultat : l'IA peut annoncer que c'est fini alors que non. [écran, documentation] : `/verify` fait construire et lancer l'appli par Claude pour contrôler.
7. Fichier CLAUDE.md, lu par Claude au début de chaque session, pour ne plus tout réexpliquer. Exemple [écran] : « Ce que fait l'appli : suivre mes dépenses du mois. Mes règles : une fonction à la fois. »
8. Mauvaise direction : `/rewind`, qui ramène à une demande précédente. [écran] : Échap deux fois sur une ligne vide fait pareil ; Échap arrête Claude en pleine action ; après deux corrections ratées, `/clear` et une meilleure demande.

Résultat : une première version qui marche sur son ordinateur ([écran] : « Mon budget », à l'adresse localhost:3000). Tests, stores, bugs et abonnements : section 6.

### L'IA monte ses vidéos (22/11 et 10/12/2026)

1. **Tournage** : face caméra, sans texte écrit ; il a seulement son sujet et sait « à peu près » quoi dire. Une seule prise, il ne s'arrête jamais. En cas d'erreur : « un petit silence », il dit « reprise », encore un silence, puis il redit « toute la phrase depuis le début ».
2. **Transcription** : la vidéo passe dans Whisper, sur son PC, qui écrit tout avec l'instant exact de chaque mot ([écran] : « 00:23,3 Tout / 00:23,5 commence… »). [écran, 22/11] : la prise commence par le nom du clip (« IA 6 »), retiré au montage.
3. **Coupe** : l'IA lit ce texte. Quand elle voit « reprise », elle sait que la phrase d'avant est ratée ; elle garde toujours la dernière version complète. Elle retire aussi les blancs entre les phrases.
4. **Sous-titres** : la vidéo finie repasse dans Whisper.
5. **Contrôle** : l'IA se trompe beaucoup, parce qu'elle ne comprend pas toujours ce qu'il dit, et invente parfois des phrases jamais dites ([écran] : « Merci d'avoir regardé »). Chaque coupe est donc réécoutée à part, pour être sûr que la phrase est entière.
6. **Habillage** (22/11) : grâce aux temps, Claude sait « où couper, où mettre les sous-titres ». Ce qui apparaît au-dessus de sa tête (schémas, chiffres, écrans animés) : Claude écrit le code d'une page web, HyperFrames la transforme en vidéo. Chaque mot affiché est calé sur son instant dans un fichier de plan ; [écran] `plan.py`, « la vraie ligne, raccourcie » : `D.oppose((55.2, "GAGNER"), (56.0, "AVOIR"), (57.5, "≠"))`. Logos 3D des marques : Blender, piloté par Claude avec mcp-for-blender, car lui ne sait pas faire de 3D.

Chiffres annoncés (10/12) : 35 vidéos tournées en une semaine, environ 3 h de prises, un peu moins d'une heure gardée, plus de 1 000 coupes (ratés et blancs).

Version sans Claude, « ce soir » : même règle au tournage ([écran] : 1. un silence, 2. « reprise », 3. la phrase entière) ; auto-editor pour les blancs ; passer la vidéo dans Whisper, chercher le mot « reprise », couper la phrase ratée avec le mot ; mettre le fichier SRT de Whisper dans son logiciel de montage.

Remarque de vérification : le titre du 22/11 dit « complètement », mais lui-même réécoute chaque coupe. La durée des silences n'est pas donnée. Aucune durée de vidéo ni règle « un sujet par vidéo » n'est énoncée.

### Dictée vocale (09/12/2026)

Handy, sa « révélation de l'année » : choisir un raccourci ([écran, 20/11] : Ctrl + Espace), le maintenir, parler, relâcher ; le texte s'écrit à l'endroit du curseur, sans rien envoyer en ligne. Prendre Parakeet si le PC est peu puissant. Option qui retire les « euh ». Limite : Handy n'entend que le micro, pas les autres participants d'un appel. Il construit donc son propre outil (dictée partout, et réunions avec sa voix d'un côté, celle des autres de l'autre), pas encore sorti.

Remarque de vérification : « parler va 10 000 fois plus vite que taper » est une exagération.

### Comptes rendus de réunion (02/12/2026)

1. Avant d'installer quoi que ce soit, vérifier si l'entreprise a Copilot dans Teams : avec la bonne licence, Teams fait déjà notes et liste de tâches après la réunion. [écran, learn.microsoft.com, « Intelligent recap »] : licence Teams Premium ou Microsoft Copilot.
2. Sinon Granola, « le plus simple » : installé sur Mac ou Windows, il écoute le son de l'ordinateur pendant Teams ou Zoom, sans robot dans l'appel, et rend des notes avec les actions à faire.
3. Clients ou chiffres confidentiels : Meetily ; le son et le texte ne sortent pas du PC, et le résumé peut aussi se faire dessus.
4. Simple fichier audio : Buzz, qui rend tout le texte sans rien envoyer sur internet.

Aucune consigne de rédaction n'est dite ni affichée : la vidéo ne traite que du choix de l'outil.

### « Une seule phrase dans Google » (22/11/2026)

Phrase tapée [écran], mot pour mot : « week-end à barcelone à 3, 300 euros chacun, train ou avion, où dormir, quoi faire ». Réponse filmée : budget par poste, tableau avion contre train, liens vers les sources. Trois usages :
1. Comparer : « deux ordis portables à moins de 800 € pour faire du montage », le tout dans un tableau.
2. Tout demander d'un coup. Avant un entretien dans une banque [écran] : « ce que fait la banque, ses derniers résultats et les questions qu'on risque de me poser ». Une recherche au lieu de trois.
3. Trouver des sites inconnus : pour une alternance ou un stage, demander les sites spécialisés du domaine plutôt que les gros sites.

Limite : pour un prix ou une date, cliquer sur le lien et vérifier soi-même.

### Quatre réflexes « évidents » (19/11/2026)

1. Chercher sur GitHub avant de faire coder un outil (Meetily plutôt que recoder Granola).
2. Parler à l'IA en vocal (passage mal transcrit).
3. Faire relire une IA par une autre : coller la réponse de ChatGPT dans Claude et demander toutes les erreurs.
4. Tenir un fichier texte de ses corrections, redonné au début de chaque discussion.

### Rendre un texte IA moins visible (27/11/2026)

Signes : phrases trop parfaites, listes de trois, petite morale finale, « ce n'est pas ceci, c'est cela », tirets longs en milieu de phrase, questions à effet, conclusion qui résume tout. Demander « plus humain » ne change rien.

1. Donner de vrais textes à soi : coller trois messages réellement écrits, puis la consigne [écran], mot pour mot : « Écris comme ça, avec mes mots et la longueur de mes phrases. » Messages d'exemple [écran] : « Dispo jeudi 14 h, ça te va ? Sinon vendredi matin. » ; « J'ai relu ton fichier, deux chiffres sont faux page 3. » ; « Merci pour hier, on se refait ça vite. » Décrire son style est très dur ; avec des exemples, l'IA le copie très bien.
2. Tenir un fichier de tournures interdites, enrichi à chaque correction et redonné au début de chaque discussion. Fichier montré [écran], `tournures-interdites.txt`, mot pour mot :

```
Ne jamais écrire :
ce n'est pas X, c'est Y
les tirets longs —
les questions pour faire effet
« Et si je vous disais… »
les conclusions qui résument tout
les listes de trois choses
```

   Points de départ : la page « Wikipedia:Signs of AI writing », dont les contributeurs se servent pour repérer ces textes, et le skill github.com/blader/humanizer [écran], construit à partir d'elle (« plus de 70 000 étoiles »). Un skill est « un mode d'emploi qu'on donne à Claude » : on l'installe, et Claude réécrit les textes en enlevant ces tics.
3. Relire à voix haute : une phrase qu'on ne dirait jamais à quelqu'un en face, on la coupe ou on la redit avec ses mots. La plus simple, et celle qui change le plus, selon lui.

Exemple [écran, fabriqué pour la vidéo], version corrigée : « Je travaille mieux le matin. Avant 9 h, je fais ce qui compte. Après, je réponds aux mails. J'ai mis six mois à m'y tenir. »

Ranger textes et liste dans les instructions de son IA ou dans un projet Claude. La « commande complète » et les deux liens sont annoncés dans la légende, non récupérée.

### Faire supprimer son numéro des annuaires (28/11/2026)

1. Ouvrir ChatGPT ou Claude et coller « la commande à copier dans l'IA » [écran], mot pour mot :

> Écris une demande courte et polie pour faire supprimer mes données personnelles d'un site internet qui affiche mon numéro de téléphone. Appuie-toi sur l'article 21 du RGPD (je m'oppose à la diffusion de mes données) et sur l'article 17 (je demande leur effacement). Rappelle que, d'après l'article 12 du RGPD, le site doit me répondre dans un délai d'un mois. Ne mets aucune donnée réelle : laisse des cases [MON NOM], [MON NUMÉRO], [ADRESSE DE LA PAGE] et [DATE] que je remplirai moi-même. N'invente aucun autre article de loi.

2. Ne donner ni son vrai nom ni son numéro à l'IA : remplir les cases après, à la main.
3. Sur le site d'annuaire, chercher la page « Mentions légales » ou « Données personnelles » : il y a souvent une adresse mail ou un formulaire. Envoyer, et garder une capture avec la date.
4. Sans réponse au bout d'un mois : plainte en ligne auprès de la CNIL, avec la preuve de la demande.
5. Annuaire de son opérateur : demander la liste rouge, gratuite.

Courrier obtenu [écran, « exemple de courrier »] : objet « demande d'effacement de mes données personnelles » ; il cite les articles 21, 17 et 12 et garde les quatre cases à remplir.

Limites dites : le site peut refuser s'il a une vraie raison légale de garder les données ; un numéro recopié sur cinq sites demande cinq courriers ; compter cinq minutes par site.

Remarque de vérification : le délai d'un mois est exact ; il peut passer à trois mois si la demande est complexe (la page CNIL filmée le dit). Opposition et effacement ont des exceptions. Le site peut demander de prouver son identité.

## 3. Projets IA « qui rapportent »

**Tous les montants sont des chiffres annoncés par lui, non vérifiés.** Il répète « rien n'est garanti ».

Remarque de vérification : les titres disent « 4 800 € » et « 2 600 € », mais les montants sont en dollars : 4 760 $ et 2 674 $ sur les fiches TrustMRR filmées. « Vérifié sur TrustMRR » veut dire encaissé sur Stripe : ce n'est ni un bénéfice (publicité, impression et IA restent à payer) ni une preuve de durée.

**Portraits d'animaux (16/11), Pattes & Moi (pattesetmoi.ca [écran]), Canada, lancé en octobre 2026.**
- Ce qui est vendu : le client envoie deux photos, lui et son chien ou son chat ; l'IA en fait un portrait, livré en numérique ou imprimé sur un objet souvenir. Prix non dit. Aperçu gratuit avant paiement [écran].
- Chiffres : « plus de 2 600 $ en un mois ». [écran, fiche TrustMRR] : 2 674 $ encaissés, plus de 100 commandes payées.
- Clients : trouvés par de la publicité Facebook et Instagram, « d'après lui ». Tout est automatique : envoi de la photo, portrait, paiement.
- [écran, non dit] : le projet est déjà à vendre, prix demandé 3 998 $.
- Pour le refaire : site avec Lovable, IA d'images (celle de ChatGPT ou de Gemini), Stripe, Gelato pour imprimer et envoyer ; première version « en quelques jours maximum ».
- Limites dites : un seul mois de chiffres ; il paie de la publicité ; dire ce qu'on fait des photos.

**Relevé bancaire PDF vers Excel (17/11), KontoCSV (kontocsv.de [écran]), Allemagne, lancé en mai 2025.**
- Ce qui est vendu : la banque donne les relevés en PDF, le comptable veut les opérations dans un tableau pour son logiciel. On envoie le PDF, même scanné ; l'IA lit les opérations ; on récupère un fichier Excel ou CSV.
- Prix : « quelques centimes la page, sans abonnement » ; [écran] « 0,10 € la page, à partir de ».
- Chiffres : « près de 4 800 $ en un an et demi » ; 4 760 $ au total [écran].
- Clients : « il ne dit pas comment il les trouve ». Son site parle aux cabinets comptables et affiche « 263 cabinets » et « plus de 31 000 relevés convertis » [écran, affirmations du site].
- Pour le refaire : site avec Lovable, une IA qui sait lire un PDF (Claude ou Gemini), Stripe ; première version « en un week-end ».
- Piste France : refaire l'outil pour les banques d'ici et aller voir les cabinets comptables de sa ville.
- Limites dites : petit revenu ; des outils le font déjà en France (parseur.com [écran]) ; supprimer les fichiers.

**Trois réussites TrustMRR (18/11), du plus simple au plus ambitieux.**
- Zumie (zumie.io) : extension Chrome qui enregistre l'écran et zoome seule au bon endroit, pour des vidéos de démonstration sans montage. Offre gratuite, puis 49 $ en une fois [écran] ; environ 3 500 $ au total. Faisable seul.
- Get eBook (getebook.ai) : on donne une idée, l'IA écrit un livre numérique entier. Abonnement dès 29 $/mois ; plus de 11 700 $ de revenu mensuel récurrent.
- Stencil AI (stencilai.app), Slovénie, janvier 2026 : le tatoueur prend un dessin en photo, l'appli en fait le pochoir à décalquer sur la peau. 48 945 $ par mois et 1 755 abonnements actifs [écran]. Vraie appli mobile, plus longue à construire.

Règle : un seul problème pour un seul type de personne, en partant d'un métier qu'on connaît vraiment. Garde-fou : d'après une étude BigIdeasDB du 25/09/2026 sur 8 600 projets TrustMRR [écran], environ un projet sur sept dépasse 1 000 $ en un mois.

Remarque de vérification : un projet lancé en octobre et mis en vente en novembre ne prouve pas un revenu durable. Les nombres de clients affichés par les sites sont leurs propres déclarations.

**Série « une idée par jour » (1er au 3/11), sans revenus annoncés.**
- Agent qui participe seul aux jeux-concours : jamais lancé, gêné par les anti-robots.
- Connecteurs MCP (la « prise » entre un logiciel et une IA) pour petits éditeurs de logiciels français : un paiement pour l'installation, puis un forfait mensuel de surveillance.
- Alerte pour syndics tirée du registre public des copropriétés : liste des immeubles voisins en fin de contrat, lettre prête, abonnement mensuel. Limites : aucun contact dans le fichier, site gratuit existant.

## 4. Risques et bonnes pratiques

**Confidentialité, tri en trois couleurs (29/11).** D'abord la règle de l'entreprise : si elle interdit ChatGPT ou fournit son outil, on s'y tient.
- Vert : reformuler un mail sans secret, expliquer une formule Excel.
- Orange, après nettoyage : tableau sans noms de clients ni de salariés, remplacés par « client A », « client B » ; aucun chiffre non public.
- Rouge, jamais : fichier clients, comptes d'un client, salaires des collègues, tout document marqué confidentiel.

Raisons : sur les offres grand public, les conversations servent par défaut à l'entraînement (désactivable) ; même désactivé, les données ont quitté l'entreprise. Exemple : Samsung en 2023.

**Hors du chat (27/11).** Ce que l'IA lit part chez son éditeur : n'ouvrir que les dossiers qu'on accepterait de coller dans le chat. Un fichier Excel venu d'un tiers peut cacher des instructions pour l'IA. Relire ce qu'elle a réellement modifié.

**DeepSeek (24/11).** Moins de garde-fous, censure sur les sujets sensibles pour la Chine, données stockées en Chine et réutilisables pour l'entraînement. Il ne lui confie que du public.

**Fiabilité (05/12).** Une IA peut donner un chiffre faux avec une explication parfaite. Parades : fournir le contexte, les vrais chiffres, le document ; faire calculer avec un tableur ou du code, pas « de tête ».

**Rumeurs et actualités.**
- Banques (30/11) : rumeur d'une factorisation rapide qui casserait RSA ; « zéro preuve » ; rien à faire côté particulier.
- Riemann (23/11) : il annonce une preuve publiée par un mathématicien d'Anthropic avec Claude, vérifiée par logiciel, pas encore comprise en entier par un mathématicien ; le million de dollars n'est pas attribué. [écran] : blog de la communauté Lean du 21/11/2026 (preuve de Levent Alpöge, 17 millions de lignes de code Lean) ; page de l'institut Clay encore marquée « Unsolved » le 23/11. Sans effet sur RSA selon lui.
- Aussi cités : accusations de copie de modèles par des labos chinois (06/12) ; victoire en justice d'Anthropic contre l'État américain (29/08).

Remarque de vérification : la preuve de Riemann, la décision de justice d'août 2026 et la rumeur bancaire dépassent mes connaissances. Une preuve de Riemann serait un événement mondial : la tenir pour non confirmée.

## 5. L'IA et les métiers

**Analyste financier (04/12).** L'IA fait déjà « une petite partie » du travail du junior : travailler dans Excel, comparer une entreprise à ses concurrents, préparer une note sur ses résultats, faire un DCF. Sources [écran] : annonce d'Anthropic du 27/10/2025 (Claude pour Excel, skills pour la finance) ; article Fortune/Bloomberg du 21/10/2025 : OpenAI payait 150 $ de l'heure plus de 100 anciens banquiers pour apprendre à l'IA les modèles financiers. Mais elle se trompe encore beaucoup. Test cité : Vals AI, « Finance Agent » v2.1, questions d'analyste débutant. Au 19/11/2026, la meilleure IA est à 69 % de bonnes réponses (69,47 %, Claude Fable 5.2 [écran]), donc « 3 fois sur 10 » fausse ; en modélisation financière, 57 %. Il faut donc un humain qui vérifie et sait d'où vient chaque chiffre. Pour ne pas être remplacé : lire un bilan soi-même, refaire un modèle à la main au moins une fois, vérifier chaque chiffre de l'IA avec les comptes.

Remarque de vérification : ces 69 % mesurent des questions difficiles sur des documents publics ; ce n'est pas un taux d'erreur général de l'IA. Classement plus récent que mes connaissances.

**Ce qui « sauve » (11/12).** Être opérationnel : Excel, analyse de données, fondamentaux de la finance. Sa valeur face à l'IA : la vérification.

## 6. Numéra et la stratégie de lancement

**Produit.** Appli pour apprendre ou travailler en finance, sur iOS, Android et web (numera-app.com). Dès 16 ans.

**Modèle (vidéo du 13/12, réécoutée).**
- Gratuit, sans abonnement : économie, comptabilité, premier bloc de maths, lexique.
- Formule 1, « pour apprendre », 14,99 € par mois : tous les cours, exercices corrigés, QCM, outils (Excel, Python, SQL, Power BI).
- Formule 2, 19,99 € par mois, celle qu'il recommande pour un stage, une alternance ou un premier poste : en plus, entretiens en français et en anglais, tests psychotechniques, certification AMF, carrière (CV, lettres, salaires).
- En annuel : 120 € (10 € par mois) et 150 € (12,50 € par mois). La formule 2 en annuel commence par 14 jours gratuits : rien n'est dû si l'on résilie avant la fin.

Aucun contenu payant vendu sur les réseaux. Une vidéo antérieure parlait de 149 € par an « sans renouvellement automatique » : un essai qu'il faut résilier suggère le contraire, à vérifier dans l'appli.

**Chronologie.**
1. 24-26/09 : annonce, puis appel à 12 testeurs Android et 12 Apple par message privé ; complet en deux minutes.
2. 27-30/09 : messages privés ingérables, donc lien en bio vers une liste d'attente ; 100 testeurs, 500 inscrits en attente.
3. 31/10 : rendez-vous obtenu avec une école de commerce du « top 3 ».
4. Début novembre : sortie sur les stores, le jour où démarre la série quotidienne d'idées de projets IA.
5. 06/12 : concours de 10 abonnements annuels (liker, commenter une fois, s'abonner) ; tirage le 13/12 ; gagnants contactés « dans les 48 heures », seulement depuis son compte ; jamais de demande d'argent.
6. 07/12 : écran noir sur iOS 27 corrigé par mise à jour.

**Mécanique de contenu.** Chaque vidéo utile finit sur une ressource gratuite de l'appli (« lien en bio ») ; « abonnez-vous » en milieu de vidéo ; annonce du sujet du lendemain ; séries numérotées.

**État d'esprit.** « Ça existe déjà » prouve qu'un marché existe (Pepsi face à Coca-Cola). Avant d'y mettre un euro, demander à ses proches s'ils paieraient et ce qui manque.

Remarque de vérification : la « réponse de Google » lue le 03/11, qualifiant Numéra d'« application française de référence », est très probablement un résumé généré par IA, pas une recommandation indépendante.

## 7. Les 10 vidéos les plus instructives

1. Faire une appli avec Claude (07/12/2026)
2. L'IA fait mon montage (10/12/2026)
3. L'IA peut monter vos vidéos complètement (22/11/2026)
4. Le meilleur abonnement d'IA (28/11/2026)
5. Un seul fichier collé dans ChatGPT peut vous faire virer (29/11/2026)
6. Vos textes IA se voient : comment l'éviter (27/11/2026)
7. 3 choses que votre IA fait en dehors du chat (27/11/2026)
8. L'IA fait tes comptes rendus (02/12/2026)
9. 4 trucs sur l'IA qui me semblaient évidents (19/11/2026)
10. 3 projets IA qui rapportent vraiment (18/11/2026)
