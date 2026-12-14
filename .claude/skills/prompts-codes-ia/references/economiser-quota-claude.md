# Économiser son quota Claude (limites d'usage et tokens)

Source : vidéos de @le_raphine (« A26 » = lot A, vidéo 26). Statuts : ✅ vrai et utile · ⚠️ avec prudence · ❌ faux ou exagéré.
Rappel : avec un **abonnement** Claude, économiser des tokens fait atteindre la **limite d'usage** moins vite ; ça ne baisse pas la facture. Avec l'**API** (paiement au token), ça baisse la facture.

---

## 1. Ne plus envoyer de PDF bruts : les convertir en Markdown ✅ (A26, B27, E13)

**Pourquoi** : un PDF contient mise en page, tableaux, images, données cachées. Claude doit « décoder » tout ça (la vidéo E13 parle de 1 500 à 3 000 tokens par page, soit environ 70 000 tokens pour 20 pages : **ordre de grandeur**, pas une mesure). Le Markdown (`.md`) est le format que l'IA lit le mieux.

**La bonne méthode : convertir sur le PC avec MarkItDown** (Microsoft, gratuit, licence MIT, 100 % local) :
- installer : `pip install "markitdown[all]"` ;
- convertir : `markitdown fichier.pdf -o fichier.md` (ou `markitdown doc.pdf > doc.md`) ;
- marche aussi pour Word, Excel, PowerPoint, HTML, CSV, JSON, ZIP, EPUB, MP3 et vidéos YouTube ;
- dans Claude Code : `pip install markitdown-mcp` puis `claude mcp add markitdown -- markitdown-mcp` ;
- lien : https://github.com/microsoft/markitdown.
- **Le vrai gain** : convertir une fois, puis **réutiliser le `.md`** dans plusieurs conversations.
- Garder le PDF quand les graphiques ou la mise en page comptent. Un PDF **scanné** demande de l'OCR (skill `pdf`).

**Si on préfère demander la conversion à Claude** (prompt exact sous la vidéo A26, repris en B27) ⚠️ :
> « Rôle : Tu es un expert en extraction et structuration de contenu documentaire. Tâche : Convertis le PDF ci-joint en Markdown propre et complet. C'est une conversion fidèle, pas un résumé. Règles impératives : Zéro perte d'information. Reprends 100 % du contenu textuel : titres, paragraphes, listes, notes de bas de page, légendes, encadrés, en-têtes/pieds de page pertinents. Si tu hésites entre couper ou garder, tu gardes. Ne reformule pas, ne résume pas, ne corrige pas le fond. Tu transcris le texte tel quel. Tu peux seulement réparer une coupure de mot en fin de ligne (ex. « commu- nication » → « communication »). Respecte la hiérarchie : titres en #, ##, ### selon leur niveau réel dans le document. Listes à puces et numérotées conservées. Tableaux → convertis-les en tableaux Markdown. Si un tableau est trop complexe, rends-le en liste structurée sans perdre une seule donnée. Images / graphiques / schémas : tu ne peux pas les reproduire, alors insère à leur place un bloc > [IMAGE : description courte de ce que montre le visuel] pour que rien ne manque au montage vidéo. Ordre de lecture : respecte l'ordre logique du document, même sur les mises en page en colonnes (lis colonne par colonne, pas ligne par ligne en travers). Indique les ruptures de page avec <!-- page X --> pour que je puisse me repérer. Format de sortie : un seul bloc Markdown, prêt à copier. Aucun commentaire de ta part avant ou après. Si une zone est illisible ou ambiguë, écris [ILLISIBLE] à l'endroit concerné plutôt que d'inventer. »

- ⚠️ Piège : faire convertir le PDF par Claude **consomme quand même** les tokens du PDF une fois. Ce prompt sert pour un PDF unique et compliqué ; l'économie vient seulement si on réutilise ensuite le `.md`.
- ❌ « 85 % de tokens économisés » (A26), « jusqu'à 70 % » (E13) : chiffres d'illustration.

## 2. Code : une carte du projet au lieu de tout relire

- ✅ **Graphify** (A35, B26) : lit le projet une fois et construit une carte (graphe) ; Claude Code navigue dans la carte. Lien officiel : https://github.com/safishamsi/graphify (Apache-2.0, paquet PyPI `graphifyy`). **Déjà chez Jilani** (skill `graphify`) + **CodeGraph** sur le PC (même rôle). Ne pas cumuler les deux sur le même projet.
- ❌ « 70× moins de tokens », « ton abonnement à 20 $ vaut un abonnement à 100 $ », « 900 tokens par session » : chiffres marketing ; le « 71× » vient d'un seul test très favorable, en usage normal on parle plutôt de 10 à 50 fois moins.
- ❌ Installer depuis le **Google Doc** de la vidéo : passer par le dépôt officiel.

## 3. Réponses plus courtes

- ✅ **Caveman** (vrai plugin Claude Code, A20, B7, D3) : Claude répond en phrases très courtes. https://github.com/JuliusBrussee/caveman (Apache-2.0). Installation : `claude plugin marketplace add JuliusBrussee/caveman && claude plugin install caveman@caveman`. Pas encore chez Jilani ; à passer dans SkillSpector avant.
- ⚠️ Taper `/caveman` dans le chat (sans le plugin) : ce n'est qu'un mot. Phrase claire qui fait la même chose : « Réponds en 3 phrases maximum, sans introduction. »
- ✅ Consigne gratuite : « Réponse courte, pas de résumé final, pas de reformulation de ma question. »

## 4. Garder le contexte propre (sessions longues de Claude Code)

- ✅ **Context Mode** (D3) : range les gros résultats d'outils à part. https://github.com/mksglu/context-mode (Elastic License 2.0 : gratuit en local ; Node 24.15+). `claude plugin marketplace add mksglu/context-mode` puis `claude plugin install context-mode@context-mode`. ❌ Sa « Gateway » est payante.
- ⚠️ **Cost Guardian** (D3) : surveille la dépense de tokens. https://github.com/Manavarya09/cost-guardian (MIT, très petit projet, 40 étoiles) : à tester seulement.
- ✅ Commandes de base : `/clear` (repartir de zéro entre deux tâches), `/compact` (résumer la conversation), `/model` (changer de modèle) (B12).
- ❌ **Agent Skills for Context Engineering** (A36) n'est **pas** un bouton qui baisse les tokens : ce sont des skills pour **concevoir** des systèmes d'agents (utile pour ZERO, pas pour un débutant).

## 5. Envoyer les petites tâches à un modèle moins cher ✅ (E2)

- Les **mods** de Claude Code (v2.1.287 ou plus) : demander « Crée-moi un mod qui envoie les tâches simples à Haiku. » (« Formate le code » part vers Haiku au lieu d'Opus). Doc officielle : https://code.claude.com/docs/en/plugins/mods/overview.
- ❌ « Limite d'utilisation 92 % sans mod contre 31 % avec » : chiffres de démonstration.
- ❌ Le dépôt de la vidéo (github.com/talalkashar/claude-code-mods) est introuvable : faire son mod soi-même.
- Un mod tourne avec tes droits : n'installer que ce que tu as fait ou relu ; `claude plugin validate ./mon-mod`.

## 6. Ne pas répéter ses consignes : Projets et instructions permanentes ✅

- **Projets Claude** (A21, A32, B24, D35) : un Projet = un « assistant » avec ses instructions et ses fichiers, donnés **une seule fois** (prof de langue, coach, Brand Brain). Chemin : claude.ai → Projets → New project → Instructions.
- **Instructions personnalisées** : Paramètres → Profil → préférences (A28, A34). Dans Claude Code : fichier **CLAUDE.md** (règles lues à chaque session).
- **Mémoire** (B19) : Paramètres → Capacités → « Rechercher et référencer les discussions » et « Générer une mémoire à partir de l'historique ».
- ⚠️ Un long prompt permanent (ex. l'analyste rigoureux A34) rallonge **toutes** les réponses : le garder pour les grosses questions.
- ✅ **Fichier de règles « Karpathy »** (C17) : CLAUDE.md qui empêche Claude de compliquer, d'ignorer les consignes, de dire « fini » à tort. https://github.com/forrestchang/andrej-karpathy-skills (MIT). `/plugin marketplace add forrestchang/andrej-karpathy-skills` puis `/plugin install andrej-karpathy-skills@karpathy-skills`, ou copier ses 4 principes (réfléchir avant de coder, rester simple, modifications chirurgicales, objectif vérifiable).

## 7. Quand la limite est atteinte (D2)

- ❌ Exporter tout son compte (Réglages → Confidentialité → Exporter les données) pour le donner à ChatGPT : trop lourd et toute sa vie privée part ailleurs.
- ✅ Avant la limite : « Résume cette conversation pour que je la continue ailleurs. » Puis coller ce résumé dans une nouvelle conversation (ou une autre IA).
- ✅ Surveiller ses limites : dans l'appli (message « Vous avez utilisé 90 % de votre limite de session », vu en B4) ; PhoneBox (E9) affiche les limites de session de 5 h et de la semaine sur un vieux téléphone Android.

## 8. Ce qui consomme beaucoup (à garder pour les grosses tâches) ⚠️

- **Arena** (D1) : des dizaines de sous-agents sur la même tâche = gros quota d'un coup.
- **Analyste rigoureux** en instruction permanente (A34) : réponses plus longues partout.
- **Applis Claude installées** (E21) : leurs requêtes comptent dans les limites.
- **Claude dans Chrome**, agents qui naviguent : beaucoup d'allers-retours.

## 9. Outils « miracles » écartés ❌

| Outil (vidéo) | Ce que promet la vidéo | Ce qui est vrai |
|---|---|---|
| Headroom (C4, C9) | « Claude 10× moins cher », « 60 à 90 % de tokens en moins », « ingénieur de Netflix », « 700 000 $ économisés » | Compression **locale** (pas un serveur extérieur), mais statistiques envoyées par défaut (`HEADROOM_BEACON=off` pour couper) ; chiffres non vérifiables ; déjà écarté par Jilani le 29/11 |
| OmniRoute (C9) | « 1,6 milliard de tokens gratuits par mois » | Il passe d'une offre gratuite à l'autre **avec tes propres comptes** chez chaque fournisseur ; offres qui changent ou ferment, certaines contraires aux conditions d'utilisation |
| Ruflo (C3) | « Facture Claude −75 % », « abonnement 2,5× plus puissant », 60 agents | Chiffres absents de la page du projet ; installation lourde qui réécrit `.claude/` et `CLAUDE.md` |
| Claude Max gratuit 6 mois (B18) | « Claude entièrement gratuit » | Réservé aux mainteneurs de très gros projets open source, choisis au cas par cas |
| G0DM0D3 « God Mode » (E22) | « Claude débridé » | Jailbreak : compte banni possible, payant via OpenRouter |

## 10. Récap des bons réflexes (vus dans les vidéos)

1. PDF, Word, Excel → **MarkItDown** sur le PC, puis réutiliser le `.md`.
2. Gros projet de code → **carte du code** (Graphify ou CodeGraph, déjà là).
3. Règles et contexte → **Projet** ou **CLAUDE.md**, pas recopiés à chaque message.
4. Une conversation par sujet ; `/clear` entre deux tâches ; `/compact` sur une longue session.
5. Petites tâches → **Haiku** (mod ou `/model`).
6. Réponses courtes quand c'est possible (**caveman** ou consigne claire).
7. Gros outils (Arena, agents navigateur) → seulement pour les tâches importantes.
8. Avant la limite → **résumé** de la conversation utile, jamais l'export complet du compte.
9. Méfiance envers tout chiffre « ×10, ×70, −85 % » : ce sont des démonstrations.
10. Plan gratuit de Claude : **un seul connecteur personnalisé** (D25).
