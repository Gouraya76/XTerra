---
name: astuces-numeriques
description: Astuces numériques vérifiées pour le PC Windows 11, le téléphone Android Samsung (Galaxy S25 Ultra) et les services Google, tirées des 176 vidéos de @le_raphine et triées vrai / à vérifier / faux. À utiliser dès que Jilani demande une astuce PC (désinstaller une appli cachée, PC lent, PC piraté, santé du PC, écran noir en jeu), une astuce Android, Gmail (boîte pleine, se désabonner), WhatsApp, YouTube (sans Shorts, sans pub), Google Maps, la vie privée (effacer ses données d'internet, RGPD, retirer son numéro de Google, fuites de mots de passe, applis qui ont accès au compte Google, micro), la sécurité de ses comptes, un outil ou un site vraiment gratuit (montage, enregistrement d'écran, bureautique, IA chinoises, Google Labs), une IA hors ligne sur PC ou téléphone (LM Studio, Gemma 4, AI Edge Gallery), ou veut savoir si une astuce vue sur TikTok est vraie.
---

# Astuces numériques (PC, Android, Google, vie privée)

Savoir tiré de l'analyse complète des 176 vidéos TikTok de **@le_raphine** (Raphaël, créateur « astuces IA »), lots A à E, analysés et vérifiés le 14/12/2026. Sources brutes : `sources/le_raphine/lotA.md` à `lotE.md` (et `transcriptions.md` pour un mot exact).

Prompts et « codes secrets » pour les IA : voir le skill `prompts-codes-ia`.

## Quand l'utiliser

- Astuce **PC Windows 11** : appli impossible à désinstaller, PC lent ou qui plante, PC piraté, test de la mémoire, écran noir en jeu.
- Astuce **Android / Samsung / Google** : Gmail plein, WhatsApp, YouTube, Google Maps, sonnerie, vieux téléphone, télé Android.
- **Vie privée et sécurité** : effacer ses données d'internet, courrier RGPD, retirer son numéro de Google, fuites de mots de passe, applis branchées au compte Google, activité vocale, photos de soi en ligne.
- **Outils et sites gratuits** : montage vidéo, enregistrement d'écran, bureautique, IA en ligne gratuites, Google Labs, cours gratuits.
- **IA hors ligne** : LM Studio + Gemma 4 sur le PC, Google AI Edge Gallery sur le téléphone.
- Vérifier une astuce vue sur les réseaux (« c'est vrai ce truc ? »).

## Règles de réponse

1. **Toujours donner le statut** de chaque astuce :
   - ✅ **vérifié** (fonction officielle, ou contrôlé par l'analyse du 14/12/2026) ;
   - ⚠️ **à vérifier** (marche peut-être, mais menus qui changent, outil jeune, limites cachées, ou pas contrôlé) ;
   - ❌ **faux ou dangereux** (avec la raison).
2. **Adapter à l'équipement de Jilani** : PC Windows 11 (carte graphique RTX 3050, 6 Go) et Samsung Galaxy S25 Ultra sous Android. Donner les chemins de menus Samsung/Windows. **Ignorer ce qui est iPhone seulement** (ou donner l'équivalent Android).
3. **Vraiment gratuit d'abord.** Dire clairement « gratuit », « gratuit limité (crédits, quotas) » ou « payant ». Une vidéo sponsorisée ou un lien d'affiliation n'est pas une preuve.
4. **Jamais de site tiers douteux** : télécharger seulement depuis le site ou le GitHub officiel. Installeur non signé : passer le fichier sur virustotal.com avant de l'ouvrir. Ne jamais se connecter à son compte sur un site intermédiaire.
5. **Jamais d'astuce illégale** : pas de piratage de jeux, pas de fraude, pas de recherche sur le visage ou l'e-mail d'une autre personne, pas de contournement des règles d'une IA.
6. **Pas de riba** : rien qui pousse vers le crédit, les produits à intérêt ou la spéculation.
7. **Les menus changent souvent.** Si un chemin ne marche plus, le dire et chercher le nouveau chemin sur l'aide officielle (support.google.com, support.microsoft.com, aide Samsung).
8. Les **chiffres choc** des vidéos (« 8 fois plus rapide », « 70× moins de tokens », « 85 % ») sont des chiffres de démonstration, pas des garanties.

## Index des fichiers

| Fichier | Contenu |
|---|---|
| `references/pc-windows.md` | Windows 11 : `shell:appsfolder`, PC piraté (`netplwiz`, `netstat -ano`), santé du PC (`perfmon /rel`, `mdsched`, `sfc /scannow`), écran noir Alt+Tab, applis Claude installées, gadgets, émulateurs |
| `references/android-google-apps.md` | Samsung/Android, Gmail (`#sub`), WhatsApp, YouTube, Google Maps + Gemini, sonnerie, télé Android, vieux téléphone, applis Claude et Gemini sur le téléphone |
| `references/vie-privee-securite.md` | Les 4 prompts « effacer sa vie d'internet » mot pour mot, RGPD art. 17, retirer son numéro de Google, applis qui ont accès au compte Google, activité vocale, micro, haveibeenpwned, outils de pistage à fuir, ce qu'on envoie aux IA |
| `references/outils-gratuits.md` | Sites et logiciels cités, avec lien, gratuit ou non, usage et statut : IA locale (LM Studio + Gemma 4, AI Edge Gallery, OpenJarvis), MarkItDown, Recordly, Kdenlive, DaVinci Resolve, Google Labs, IA chinoises, cours gratuits, skills Claude Code gratuits, liste des payants déguisés |

## Les 10 astuces les plus utiles pour Jilani (détail dans les fichiers)

1. ✅ **Gmail plein** : `https://mail.google.com/mail/u/0/#sub` ou menu Plus → Gérer les abonnements → se désabonner en masse.
2. ✅ **Désinstaller une appli cachée** : Windows + R → `shell:appsfolder` → clic droit → Désinstaller.
3. ✅ **PC piraté ?** `netplwiz` (comptes inconnus), Ctrl + Maj + Échap → Démarrage, `netstat -ano` → IP sur virustotal.com.
4. ✅ **Santé du PC** : `perfmon /rel`, `mdsched`, `sfc /scannow`.
5. ✅ **Retirer son numéro de Google** : myactivity.google.com/results-about-you.
6. ✅ **Couper les applis branchées au compte Google** : Gérer votre compte Google → Sécurité → connexions à des applications tierces.
7. ✅ **Fuites de mots de passe** : haveibeenpwned.com + mot de passe différent partout + double authentification.
8. ✅ **Courrier RGPD article 17** pour faire effacer ses données (réponse sous un mois).
9. ✅ **IA hors ligne gratuite** : LM Studio + Gemma 4 (E4B ou E2B) sur le PC ; Google AI Edge Gallery sur le S25 Ultra.
10. ✅ **PDF trop lourds pour Claude** : MarkItDown sur le PC (`markitdown fichier.pdf -o fichier.md`).
