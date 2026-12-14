# Astuces PC Windows 11

Source : vidéos de @le_raphine (lot et numéro entre parenthèses, ex. « D24 » = lot D, vidéo 24). Statuts : ✅ vérifié · ⚠️ à vérifier · ❌ faux ou dangereux.
PC de Jilani : Windows 11, carte graphique RTX 3050 6 Go.

---

## 1. Voir et désinstaller toutes les applis, même cachées ✅ (D24, D31, E25)

- **Étapes** : Windows + R → taper `shell:appsfolder` (ou `shell:AppsFolder`) → Entrée → la liste de **toutes** les applis du PC s'affiche (même celles jamais installées volontairement, ex. Microsoft Teams, Skype) → clic droit sur l'appli → **Désinstaller**.
- **À quoi ça sert** : libérer de la place sur le disque C:, enlever les applis préinstallées qu'on ne trouve pas dans Paramètres.
- **Prudence** : ne pas désinstaller ce qu'on ne connaît pas (NVIDIA App, Realtek, outils système, pilotes). Dans le doute, chercher le nom sur internet avant.
- Statut : ✅ commande Windows officielle, gratuite, sans risque si on ne touche qu'aux applis connues.

## 2. Mon PC a-t-il été piraté ? 3 vérifications ✅ (E31)

1. **Comptes fantômes** : Windows + R → `netplwiz` → Entrée. Regarder la liste des utilisateurs. Un compte inconnu (exemple de la vidéo : « x7k_svc04 » dans le groupe Administrateurs) peut être une porte dérobée → le supprimer et changer son mot de passe.
2. **Programmes au démarrage** : Ctrl + Maj + Échap (Gestionnaire des tâches) → onglet **Démarrage** (ou « Applications de démarrage »). Un programme au nom bizarre avec « éditeur inconnu » (exemple : « Windows_driver.exe ») est suspect → chercher son nom, puis le désactiver.
3. **Avec qui le PC parle** : ouvrir l'Invite de commandes → taper `netstat -ano` → regarder les lignes **ESTABLISHED** (connexions ouvertes). Copier une adresse IP suspecte dans **virustotal.com** (onglet Search).
   - Pour savoir quel programme est derrière un numéro (PID) : `tasklist /fi "PID eq 6644"` (remplacer 6644 par le PID vu).
- **En cas de doute** : Sécurité Windows → Protection contre les virus et menaces → Options d'analyse → **Analyse Microsoft Defender hors ligne**.
- **Ne pas paniquer** : la plupart des connexions vont vers Microsoft, Google, Discord, Steam, NVIDIA. Ne rien supprimer sans avoir vérifié.
- Statut : ✅ outils Windows officiels. Les exemples de la vidéo sont mis en scène.

## 3. Mon PC est-il en train de mourir ? ✅ (E33)

1. **Note de stabilité** : Démarrer → taper « fiabilité » → **Afficher l'historique de fiabilité** (raccourci : Windows + R → `perfmon /rel`). Note sur 10 (10 = parfait). Les croix rouges = plantages, avec l'appli ou le matériel en cause.
2. **Test de la mémoire (RAM)** : Windows + R → `mdsched` → « Redémarrer maintenant et rechercher les problèmes ». Résultat après le redémarrage : Observateur d'événements → Journaux Windows → Système → chercher la source **MemoryDiagnostics-Results**. « Aucune erreur » = RAM saine ; « erreurs matérielles » = barrette défaillante (aucun nettoyage ne la réparera).
3. **Fichiers de Windows abîmés** : Terminal (ou PowerShell) **en administrateur** → `sfc /scannow`. Si des erreurs ne sont pas réparées : `DISM /Online /Cleanup-Image /RestoreHealth` puis relancer `sfc /scannow`.
- Si les trois tests sont bons : le PC a sans doute juste besoin d'un dépoussiérage (bombe d'air sec, PC éteint et débranché).
- Statut : ✅ outils Windows 10 et 11 officiels, gratuits.

## 4. Écran noir quand on fait Alt + Tab dans un jeu ✅ (E23)

- **Étapes** : Windows + I → Système → Affichage → **Graphiques** → activer **« Optimisations pour les jeux en mode fenêtré »** → relancer le jeu.
- En plus : dans les options du jeu, choisir **plein écran fenêtré** (ou « sans bordure ») au lieu de « plein écran exclusif ».
- **À quoi ça sert** : passer d'une fenêtre à l'autre sans écran noir de 2 à 3 secondes.
- Statut : ✅ réglage officiel de Windows 11. L'effet varie selon les jeux.

## 5. Économiser les limites de Claude avec des fichiers légers ✅ (A26, B27, E13)

- Convertir les PDF, Word, Excel, PowerPoint en Markdown **sur le PC** avec MarkItDown (Microsoft, gratuit) avant de les donner à Claude :
  - installer : `pip install "markitdown[all]"` ;
  - convertir : `markitdown fichier.pdf -o fichier.md` ;
  - pour Claude Code : `pip install markitdown-mcp` puis `claude mcp add markitdown -- markitdown-mcp`.
- Détail et limites : skill `prompts-codes-ia`, fichier `references/economiser-quota-claude.md`.

## 6. Installer une création de Claude comme une vraie appli ⚠️ (E21)

- **Étapes** : dans l'appli Claude pour ordinateur (Windows), ouvrir ce que Claude a créé → menu **Partager → Installer en tant qu'app**. L'appli a sa fenêtre, son icône dans le menu Démarrer, ses notifications.
- **Idée utile pour Jilani** : un **prompteur flottant** pour ses tournages face caméra : « Crée-moi un prompteur qui flotte au-dessus de mes autres fenêtres pendant que je m'enregistre. »
- **Sécurité** : l'appli peut demander « Lancer des programmes », « Modifier tes fichiers », « Accès complet à l'ordinateur ». Ne donner l'accès complet qu'aux applis qu'on a créées soi-même et comprises ; laisser éteinte toute « app inconnue ». Ce que fait l'appli compte dans les limites Claude.
- Statut : ⚠️ fonction en bêta (Mac et Windows, toutes les offres selon la vidéo du 03/12/2026) ; vérifier que le menu existe dans sa version.

## 7. Moniteur de température du PC (prompt pour Claude Code) ⚠️ (E5, usage n°9 adapté)

- Prompt adapté au PC de Jilani : « Code-moi un petit moniteur de température pour mon PC Windows (processeur et carte graphique RTX 3050) et montre-moi les processus qui consomment le plus. »
- À quoi ça sert : repérer un programme qui fait chauffer le PC (dans la vidéo : un faux processus qui mine du Bitcoin à 98 % du processeur).
- Statut : ⚠️ le résultat dépend du code écrit par Claude ; relire ce qu'il installe. Le Gestionnaire des tâches (Ctrl + Maj + Échap → Performances) montre déjà la charge et la température de la carte graphique.

## 8. Gadgets et logiciels pour le PC (détail dans `outils-gratuits.md`)

| Outil | Statut | En deux mots |
|---|---|---|
| LM Studio + Gemma 4 (A7) | ✅ | IA gratuite 100 % hors ligne sur le PC (prendre Gemma 4 E4B, ou E2B si c'est lent) |
| Recordly (C16) | ⚠️ | Enregistrer l'écran avec zooms automatiques ; licence commerciale à vérifier pour des vidéos monétisées |
| Kdenlive, Shotcut, OpenShot, DaVinci Resolve (A25) | ✅ | Montage vidéo gratuit sans crédits |
| WordCraft / GridCraft / DeckCraft (E8) | ⚠️ | Word, Excel, PowerPoint refaits en libre ; version 0.5, jeune. LibreOffice reste plus sûr pour un CV ou des comptes |
| Bloom (E28) | ⚠️ | « Île dynamique » façon iPhone et dock sur Windows ; installeur non signé : page Releases officielle + virustotal.com |
| PhoneBox (E9) | ⚠️ | Vieux téléphone Android = écran de bureau qui affiche le PC et les sessions Claude Code |
| OpenJarvis (E14) | ⚠️ | Assistant vocal local de Stanford ; avec 6 Go de carte graphique, seuls de petits modèles tournent |
| Cicada (E30) | ⚠️ | Traduction en direct dans les appels ; voix traduite payante après le crédit gratuit ; installeur non signé |

## 9. Loisirs : jeux et émulateurs

- ⚠️ **Émulateurs** (D32) : PCSX2 (PS2), RPCS3 (PS3), Xenia (Xbox 360), Dolphin (GameCube/Wii), Cemu (Wii U), Azahar (3DS), xemu (Xbox), Snes9x (Super Nintendo), RetroArch (tout-en-un). Ce sont des projets séparés et anciens (pas « un mec qui a tout rendu open source »). Télécharger **seulement sur le site officiel** de chacun (beaucoup de faux sites avec virus) et utiliser **ses propres jeux**. La RTX 3050 suffit pour PS2/GameCube, c'est juste pour PS3/Switch.
- ❌ **Eden** (Switch) : visé par une plainte de Nintendo (février 2026).
- ❌ **AnyPS5 « pour jouer à GTA VI »** (D32) : ce n'est pas un émulateur, c'est un outil de portage qui demande ses propres fichiers tirés d'une PS5. Promesse trompeuse.
- ❌ **25 jeux gratuits dans le navigateur** (D30) : portages de fans sur des sites non officiels (droits d'auteur, sites douteux) ; le lien « GTA V » est une archive à fuir. Ne rien télécharger.

## 10. Ce qui est iPhone seulement ou faux (à ignorer)

- ❌ Sonnerie iPhone avec un reel (E3, E20) : iPhone seulement. Sur Android, voir `android-google-apps.md`.
- ❌ « Débrider son appareil photo » par Claude Code (E29) : hacks de firmware expérimentaux, risque de bloquer l'appareil ; sans objet pour Jilani (Osmo Pocket et téléphone).
- ❌ Exporter tout son compte Claude pour le donner à ChatGPT quand la limite est atteinte (D2) : l'export contient **toutes** les conversations. Mieux : demander à Claude un résumé de la conversation utile avant la limite.
