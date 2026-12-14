# Astuces Android (Samsung) et applis Google

Source : vidéos de @le_raphine (ex. « B33 » = lot B, vidéo 33). Statuts : ✅ vérifié · ⚠️ à vérifier · ❌ faux ou dangereux.
Téléphone de Jilani : Samsung Galaxy S25 Ultra (Android, interface One UI). Les noms de menus Samsung peuvent varier d'une mise à jour à l'autre.

Vie privée du compte Google (numéro, activité vocale, applis tierces) : voir `vie-privee-securite.md`.

---

## Gmail

### Vider sa boîte pleine en se désabonnant en masse ✅ (B33)
- **Sur ordinateur** : dans la barre d'adresse, remplacer ce qui suit `mail.google.com/mail/u/` par `#sub`, donc `https://mail.google.com/mail/u/0/#sub`. La page **Abonnements** liste chaque expéditeur de newsletters avec le nombre d'e-mails reçus et un bouton **Se désabonner**.
- **Chemin officiel** (même résultat) : menu de gauche → **Plus** → **Gérer les abonnements**. Sur l'appli Android : menu ☰ de l'appli → Gérer les abonnements.
- **À quoi ça sert** : arrêter les newsletters inutiles et éviter de payer du stockage Google One.
- Ensuite, pour vraiment libérer de la place : chercher `larger:10M` dans Gmail et supprimer les gros mails inutiles, puis vider la corbeille.
- Statut : ✅ fonction officielle de Gmail (aide Google « Gérer les abonnements »). Le raccourci `#sub` n'est pas documenté par Google mais fonctionne.

## WhatsApp

### 4 nouveautés de fin 2026 ✅ (E11, republiée en E18)
1. **Thèmes animés** : ⋮ (3 points) → Paramètres → Apparence → Thème par défaut des discussions → **Animés**.
2. **Reel Instagram dans un statut** : copier le lien d'un reel Instagram, le coller dans un **statut texte** → WhatsApp le transforme en vidéo.
3. **Musique dans un statut** : jusqu'à 30 secondes ; on choisit le passage exact avec le curseur sur l'onde.
4. **Statut de groupe** : toucher le nom du groupe → **Statut** → visible seulement par les membres du groupe.
- Il faut d'abord **mettre WhatsApp à jour** sur le Play Store.
- Statut : ✅ démo faite sur un téléphone Android. Les fonctions arrivent parfois par vagues : si elles manquent, attendre la mise à jour suivante. Musique d'un reel = attention aux droits si on publie ailleurs.

## YouTube

### Supprimer les Shorts (rester concentré) ✅ (D10)
- **Étapes** : appli YouTube → photo de profil → **Paramètres** → **Gestion du temps** → **Limite quotidienne pour le fil Shorts** → mettre **0 minute** → fermer puis rouvrir l'appli.
- Statut : ✅ marche sur Android selon la démo.

### « YouTube sans pub avec un tiret » ❌ (C22)
- Ce que dit la vidéo : remplacer `youtube.com` par `yout-ube.com` dans l'adresse d'une vidéo → redirection vers `youtube-nocookie.com/embed/…` sans pub.
- Pourquoi c'est ❌ pour Jilani : **yout-ube.com est un site tiers d'un inconnu**, pas YouTube (règle : jamais de site tiers douteux). Il peut changer ou s'arrêter du jour au lendemain. Ne jamais s'y connecter à son compte.
- Ce qui est vrai : **youtube-nocookie.com** appartient bien à Google (sert à intégrer des vidéos sur des sites). Il réduit le pistage mais **ne garantit pas** l'absence de pub (plusieurs sources de 2026).

## Google Maps

### Gemini dans Google Maps pendant la conduite ⚠️ (B13)
- **Étapes vues** : Maps → photo de profil → **Paramètres** → **Navigation** → activer « Hey Google » / Gemini.
- **Exemples de demandes à voix haute** : « Trouve une station-service pas chère sur mon chemin » ; « Trouve un resto pas cher 50 km avant d'arriver et ajoute-le à l'itinéraire » ; « Quelles sont les conditions de circulation sur mon trajet ? »
- Statut : ⚠️ astuce gratuite et utile, mais le nom exact des menus et la disponibilité de Gemini dans Maps en France changent selon les versions : vérifier sur son téléphone.

## Téléphone Samsung

### Mettre n'importe quel son en sonnerie ✅ (E3, équivalent Android)
- La vidéo montre la méthode **iPhone** (inutile pour Jilani).
- Sur le S25 Ultra : **Paramètres → Sons et vibrations → Sonnerie → « + »** → choisir n'importe quel fichier audio du téléphone.
- Prudence : une musique tirée d'un reel peut être protégée ; pour soi c'est toléré, pas pour la republier.

### Retirer le micro aux applis qui n'en ont pas besoin ✅ (C34, complément)
- **Paramètres → Sécurité et confidentialité → Confidentialité → Gestionnaire des autorisations → Micro** → retirer l'accès aux applis qui n'en ont pas besoin.
- Voir aussi `vie-privee-securite.md` (activité vocale Google).

### Vieux téléphone Android = écran de bureau ⚠️ (E9)
- **PhoneBox** (github.com/ersinkoc/phonebox, open source) : le vieux téléphone posé à l'horizontale affiche horloge, météo, musique, charge du PC (processeur, carte graphique, RAM, réseau), les **sessions Claude Code** (working / waiting / idle), et permet d'**autoriser ou refuser** une commande de Claude Code à distance. Bonus : les limites Claude (session de 5 h, semaine).
- Statut : ⚠️ gratuit et en local, mais lire le README et la licence avant, et l'utiliser **seulement sur le Wi-Fi de la maison** (autoriser des commandes à distance ouvre une porte vers le PC).

## Télé Android (Android TV / Google TV)

### Nettoyer une télé lente et pleine de pubs ⚠️ (D19, D33)
- **Sur la télé** : Paramètres → Système → **À propos** → taper **7 fois** sur « Build » (« Version ») → le mode développeur s'active → activer le **débogage USB** (ou débogage réseau).
- Puis donner à Claude Code le prompt de la vidéo (texte complet dans le skill `prompts-codes-ia`, fichier `prompts-claude.md`, section « Maison et télé ») ou utiliser le dépôt **tv-home** (github.com/mihirgupta0900/tv-home, gratuit, MIT) qui désactive les applis sans les désinstaller et installe un écran d'accueil minimaliste ; restauration avec `tools/restore.sh`.
- Statut : ⚠️ marche **seulement** sur Android TV / Google TV (pas Samsung Tizen, pas LG, pas Fire TV). « Plus de 170 modèles » est exagéré : un seul modèle TCL testé. Le script manuel est fait pour macOS ; sur Windows, passer par Claude Code. Toujours une sauvegarde avant. Peut faire perdre la garantie.

## Applis d'IA sur le téléphone

### Claude (appli Android)
- ⚠️ **Autorisations** (A32, B28) : appli Claude → Paramètres → **Autorisations** → Calendrier (lecture). La lecture de la **Santé** (Health Connect sur Android) n'est disponible **qu'aux États-Unis**, en bêta, avec une offre payante (aide officielle Claude) : inutile en France pour l'instant. La démo « coach sportif » était sur iPhone.
- ✅ **Projets** et **mémoire** marchent aussi depuis le téléphone (voir skill `prompts-codes-ia`).

### Gemini (appli Android)
- ✅ Gemini est déjà sur le S25 Ultra. Mots-clés « codes secrets » vus dans les vidéos : voir skill `prompts-codes-ia`, fichier `prompts-gemini-images.md`.

### IA hors ligne sur le téléphone ✅ (A7)
- **Google AI Edge Gallery** (Play Store, ou github.com/google-ai-edge/gallery, gratuit, Apache-2.0) : fait tourner **Gemma 4 E2B ou E4B** directement sur le téléphone, sans internet (même en avion). Rien ne sort du téléphone.

### Apprendre une langue gratuitement ✅ (A2)
- **labs.google/lll** (Google Labs « Little Language Lessons »), dans Chrome, rien à installer, 40+ langues :
  - **Tiny Lesson** : on décrit sa situation (ex. « Toeic, commercial, 1h par jour ») → leçon sur mesure ;
  - **Slang Hang** : conversation entre deux natifs avec l'argot réel ;
  - **Word Cam** : on photographie un objet → le mot et une phrase dans la langue choisie, avec le son.
- Statut : ✅ gratuit avec un compte Google ; expérience Google Labs qui peut fermer un jour.

## Ce qui est iPhone seulement (à ignorer)
- ❌ Sonnerie à partir d'un reel via Fichiers (.mov → .m4a) (E3, E20).
- ❌ Lecture d'Apple Santé par Claude (A32, B28).
