# Vie privée et sécurité des comptes

Source : vidéos de @le_raphine (ex. « D4 » = lot D, vidéo 4). Statuts : ✅ vérifié · ⚠️ à vérifier · ❌ faux ou dangereux.

---

## 1. « Claude a effacé ma vie d'internet » : les 4 prompts (D4, 440 700 vues)

Prompts **mot pour mot**, à donner à Claude dans l'ordre (recherche web activée) :

1. « Cherche tout ce que tu peux trouver sur moi en ligne. Liste chaque site qui expose mon nom, mon adresse, mon téléphone, mon mail, avec le lien exact pour demander la suppression sur chacun. »
2. « Rédige la demande de suppression exacte à envoyer à chacun, en t'appuyant sur l'article 17 du RGPD. »
3. (après avoir installé le connecteur Chrome : Personnaliser → Connecteurs → + → Parcourir les connecteurs → Chrome) « Utilise Chrome pour aller sur chacun de ces sites et soumettre ma demande, adaptée au formulaire de chacun. »
4. « Revérifie chaque site chaque semaine, et relance ceux qui n'ont pas traité ma demande. »

Les sites ont **un mois** pour répondre (RGPD).

**Statut de chaque prompt :**
- Prompt 1 : ⚠️ utile pour commencer, mais Claude peut **inventer** des sites. Dans la version précédente de la même vidéo (B1), une image montrait que Claude avait fabriqué un tableau marqué « DONNÉES FICTIVES ». Ouvrir chaque lien pour vérifier qu'il existe vraiment. Il faut aussi donner ses infos à Claude pour la recherche (donnée personnelle envoyée à Anthropic).
- Prompt 2 : ✅ **le plus utile** : Claude rédige bien un courrier RGPD.
- Prompt 3 : ⚠️ « Claude dans Chrome » demande un **abonnement Claude payant** et Chrome sur ordinateur. Relire **chaque formulaire** avant l'envoi ; ne jamais laisser l'agent valider seul ni envoyer une pièce d'identité.
- Prompt 4 : ❌ tel quel : Claude ne revient **pas** tout seul la semaine suivante. Il faut une **tâche programmée** (Cowork → Scheduled) ou un rappel dans son agenda.

### Version précédente (B1, 4 prompts, même idée)
1. « Recherche sur Internet tout ce que tu peux trouver sur moi. Liste chaque data broker et chaque site de recherche de personnes (people-search) qui expose mes informations personnelles, et donne-moi le lien exact de désinscription (opt-out) pour chacun. »
2. « Rédige-moi la demande de suppression exacte à envoyer à chacun de ces sites. »
3. (avec Claude in Chrome) « Va sur chacun de ces sites et soumets les demandes de suppression à ma place. »
4. « Reviens vérifier chaque site régulièrement et renvoie toute demande ignorée jusqu'à ce que mes données disparaissent complètement. »
- Statut : seul le prompt 2 est ✅. Les noms de sites de la démo (DeepMetrics, NovaLink, NetTrack, VoxGrid…) étaient **inventés** ❌. La promesse « plus de 100 sites » est exagérée.

### Retirer ses photos (B17)
- ✅ Prompt utile : « Maintenant, rédige une demande de suppression personnalisée pour chacun de ces sites afin de faire retirer mes photos. » Le courrier s'appuie sur l'article 17 et 21 du RGPD, l'**article 9 du Code civil** (droit à l'image) et l'article 12.3 du RGPD.
- ❌ Les prompts 1 et 2 de cette vidéo (décrire son visage puis faire une recherche d'image inversée partout) : c'est exactement ce que ferait un harceleur ; les 23 « résultats » affichés avaient l'air inventés.

## 2. Le RGPD en clair ✅

- **Article 17** : droit à l'effacement (« droit à l'oubli ») : on peut demander à un site de supprimer ses données personnelles.
- **Article 21** : droit d'opposition (refuser qu'on utilise ses données, par exemple pour la pub).
- **Article 12.3** : le site doit répondre **sous un mois** (prolongeable de deux mois s'il explique pourquoi).
- Pas de réponse ? Plainte gratuite à la **CNIL** (cnil.fr, rubrique « Adresser une plainte »).
- Pour une photo : **article 9 du Code civil** (droit à l'image).
- Méthode simple : demander à Claude une lettre qui cite les articles 17 et 21, avec des **cases vides** à remplir soi-même (nom, adresse, lien exact), puis l'envoyer soi-même.

## 3. Retirer son numéro et son adresse des résultats Google ✅ (D16)

- **Étapes** : appli Google → photo de profil → **Résultats vous concernant**, ou aller sur https://myactivity.google.com/results-about-you → **Commencer** → onglet **« À examiner »** → demander la suppression → activer les **alertes** (Google prévient si son numéro réapparaît).
- Limite : ça retire le **résultat dans Google**, pas la page du site. Pour la page elle-même : courrier RGPD (section 1).

## 4. Couper les applis qui ont accès au compte Google ✅ (D20)

- **Étapes** : Gmail → photo de profil → **Gérer votre compte Google** → **Sécurité** → **Vos connexions à des applications et services tiers** → **Tout afficher** → ouvrir chaque appli inutile → supprimer la connexion.
- Prudence : ne pas tout supprimer d'un coup ; garder les applis encore utilisées (sinon il faudra se reconnecter).

## 5. Activité vocale Google (« ton téléphone t'écoute ») ✅ (C34)

- **Étapes** : https://myactivity.google.com → **Activité sur le Web et les applications** → descendre → décocher **« Inclure l'activité vocale et audio »**. Sur la même page : regarder la case **« Inclure l'historique Chrome »** et régler la **suppression automatique** (3 mois).
- Ce qui est **exagéré** dans la vidéo : cette case empêche seulement Google de **garder** les enregistrements de tes commandes vocales (Assistant, recherche vocale). Le téléphone n'écoute pas tout en permanence pour la pub.
- Complément Samsung : Paramètres → Sécurité et confidentialité → Confidentialité → Gestionnaire des autorisations → **Micro** → retirer le micro aux applis qui n'en ont pas besoin.

## 6. Mots de passe et fuites de données

- ✅ **Have I Been Pwned** (haveibeenpwned.com, gratuit, connu) : taper **son propre** e-mail → liste des fuites où il apparaît (B30).
- ✅ Un **mot de passe différent** pour chaque site (gestionnaire de mots de passe : celui de Google ou de Samsung suffit) et la **double authentification** partout où c'est possible (B30).
- ❌ **IntelBase** (intelbase.is, B30) : service d'enquête **payant** (environ 25 $/mois, éditeur inconnu). Et entrer l'e-mail **d'une autre personne** = pistage, interdit sans son accord.

## 7. Outils de pistage par photo : à connaître, pas à utiliser ❌ (B20)

- **GeoSpy** (devine où une photo a été prise) : fermé au public depuis janvier 2025 (réservé à la police).
- **PimEyes** et **FaceCheck ID** (retrouver un visage sur internet) : payants ; les utiliser sur **d'autres personnes** sans leur accord est illégal en France.
- ✅ Ce qu'on en retient : **ne pas publier de photos qui montrent sa rue, sa maison, sa plaque**. ⚠️ PimEyes propose un formulaire « opt-out » pour retirer **son propre** visage de ses résultats.

## 8. Vérifier si une image est faite par IA ⚠️ (D11)

- **synthid.com** (Google, ouvert à tous le 7 octobre 2026, gratuit) : déposer une image → détecte les filigranes invisibles de Google, OpenAI, NVIDIA et Kakao.
- Limite : « aucun filigrane trouvé » **ne prouve pas** que l'image est vraie (les autres IA n'ont pas ce filigrane). Utile pour TERA 24 avant de parler d'une image virale, mais toujours croiser avec d'autres sources.

## 9. Ce qu'on envoie aux IA (règles simples)

- ⚠️ **Photo de son visage** (portrait LinkedIn, « note ton visage », coiffures, Pose Edit…) : elle part chez OpenAI ou Google. À faire seulement avec ses propres photos, jamais celles d'un autre sans accord (A3, A13, A14, D7, E12, C27).
- ⚠️ **Données de santé** et **CV complet** : données sensibles envoyées aux serveurs (A32, A12, A33).
- ⚠️ **IA chinoises** (DeepSeek, Qwen, Kimi, Doubao, Z.ai) : données stockées en Chine ; ne rien y coller de personnel ni de client (E1).
- ❌ **Exporter tout son compte Claude** pour le donner à ChatGPT (D2) : l'export contient toute sa vie. Mieux : un résumé de la seule conversation utile.
- ❌ **Clé API montrée à l'écran** (A15 montre une clé 21st.dev en clair) : ne jamais montrer, coller dans un chat ou publier sa clé. Gmail branché à un assistant : **mot de passe d'application** ou connexion OAuth, jamais le vrai mot de passe dans un chat (E14).
- ❌ **« God Mode » / G0DM0D3** (E22) : outil de contournement des règles des IA (jailbreak). Contraire aux conditions d'Anthropic, OpenAI, Google → compte banni possible ; passe par OpenRouter avec sa clé (payant) ; réponses souvent fausses. Pour tester la sécurité de son **propre** site : expliquer le contexte à Claude (skill `security-audit`) ou OWASP ZAP (gratuit).

## 10. Sécurité au quotidien

- ✅ **Installer un logiciel** : seulement depuis la page officielle (GitHub « Releases » ou site de l'éditeur). Installeur non signé (Bloom, Cicada) : passer le fichier sur **virustotal.com** avant de l'ouvrir ; Windows SmartScreen avertira.
- ⚠️ **Chambre d'hôtel / Airbnb** (E5, usage n°8) : demander à Claude Code de **détecter** les caméras et traceurs sur le Wi-Fi et le Bluetooth. Seulement détecter, ne rien pirater. Prompt dans le skill `prompts-codes-ia`.
- ✅ **PC piraté ?** : voir `pc-windows.md` section 2 (`netplwiz`, Démarrage, `netstat -ano`).
- ⚠️ **Appels traduits (Cicada, E30)** : prévenir l'interlocuteur qu'il est transcrit.
- ⚠️ **OSIRIS** (osirisai.live, D23 : satellites, avions, caméras publiques) : regarder seulement, ne rien connecter ; les outils « RECON » envoient les recherches à leur serveur, polémique sur un module Bluetooth et un jeton crypto.

## 11. Arnaques et fraudes vues dans les vidéos ❌

- ❌ **Fraude au remboursement** (A5) : retoucher la photo d'un plat avec l'IA pour se faire rembourser = vol. ✅ Leçon pour l'e-commerce de Jilani : face à une réclamation « produit abîmé », demander une **vidéo** ou plusieurs photos sous plusieurs angles avant de rembourser.
- ❌ **Agent qui publie et négocie seul sur Leboncoin / Facebook Marketplace** (E7) : robots interdits par ces sites (compte bloqué), risque de répondre à un arnaqueur ou d'accepter un mauvais prix. Garder la validation humaine.
- ❌ **Candidatures automatiques en masse** (A12 bonus, A33, B4) : LinkedIn et Indeed interdisent les robots (compte restreint) ; le connecteur Indeed de Claude ne sait que **chercher** des offres, pas postuler.
