# Outils et sites gratuits cités par @le_raphine

Statuts : ✅ vérifié et gratuit · ⚠️ gratuit limité, jeune ou à vérifier · ❌ payant déguisé, faux ou dangereux.
« Vidéo » : lot + numéro (ex. A7 = lot A, vidéo 7). Liens vérifiés par l'analyse du 14/12/2026 ; les offres gratuites changent : revérifier avant de conseiller.
Règle : télécharger seulement depuis le site ou le GitHub officiel ; installeur non signé → virustotal.com d'abord.

---

## 1. IA hors ligne (sur le PC ou le téléphone)

| Outil | Lien | Gratuit ? | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|---|
| **LM Studio + Gemma 4** | https://lmstudio.ai | Oui, sans crédits | Chatbot 100 % hors ligne sur le PC, aucune donnée envoyée. Dans LM Studio : chercher « Gemma 4 » → prendre **E4B** (ou **E2B** si c'est lent) en version quantifiée : ça tient dans les 6 Go de la RTX 3050. Ne pas prendre les versions « uncensored » ou « abliterated » | ✅ | A7 |
| **Google AI Edge Gallery** | Play Store, ou https://github.com/google-ai-edge/gallery | Oui (Apache-2.0) | Gemma 4 E2B/E4B directement sur le Galaxy S25 Ultra, sans internet | ✅ | A7 |
| **Ollama** | https://ollama.com | Oui | Autre façon de faire tourner une IA locale sur le PC | ✅ | C1 (cité) |
| **OpenJarvis** (Stanford) | https://github.com/open-jarvis/OpenJarvis | Oui (Apache-2.0) | Assistant vocal local : brief du matin, Gmail et Agenda. Windows : `irm https://open-jarvis.github.io/OpenJarvis/install.ps1 \| iex` puis `jarvis doctor`. Avec 6 Go de carte graphique, seuls de petits modèles tournent | ⚠️ | E14 |
| **Hermes Agent** (Nous Research) | https://github.com/NousResearch/hermes-agent | Logiciel oui (MIT) ; le « cerveau » se paie par clé API | Base d'assistant type Jarvis (Telegram, voix Edge gratuite `fr-FR-DeniseNeural`). Windows natif expérimental : passer par WSL2. Il faut un modèle d'au moins 64k de contexte (trop pour la RTX 3050) | ⚠️ | D5, E26 |

## 2. Documents et bureautique

| Outil | Lien | Gratuit ? | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|---|
| **MarkItDown** (Microsoft) | https://github.com/microsoft/markitdown | Oui (MIT, 100 % local) | Convertir PDF, Word, Excel, PowerPoint, HTML, CSV, EPUB, vidéos YouTube en Markdown avant de les donner à Claude (moins de tokens). `pip install "markitdown[all]"` puis `markitdown fichier.pdf -o fichier.md`. Un PDF scanné demande de l'OCR | ✅ | A26, B27, E13 |
| **WordCraft / GridCraft / DeckCraft** | https://github.com/storytold/wordcraft (et /gridcraft, /deckcraft), getartcraft.com/apps | Oui (MIT / Apache-2.0) | Remplacer Word, Excel, PowerPoint ; ouvrent les vrais .docx, .xlsx, .pptx | ⚠️ version 0.5, jeune | E8 |
| **LibreOffice** | https://www.libreoffice.org | Oui | Suite bureautique libre et mûre : plus sûre pour un CV ou des comptes | ✅ | (conseil de l'analyse, E8) |
| **Gemini Canvas** | https://gemini.google.com | Oui (quota) | « Transforme ce document en présentation pro » → diaporama | ✅ | E10 |

## 3. Vidéo, montage, enregistrement d'écran

| Outil | Lien | Gratuit ? | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|---|
| **Kdenlive** | https://kdenlive.org | Oui, sans crédits | Montage vidéo sur PC | ✅ | A25 |
| **Shotcut** | https://shotcut.org | Oui | Montage vidéo | ✅ | A25 |
| **OpenShot** | https://www.openshot.org | Oui | Montage vidéo simple | ✅ | A25 |
| **DaVinci Resolve** (version gratuite) | https://www.blackmagicdesign.com/products/davinciresolve | Oui | Montage et couleurs niveau pro | ✅ | A25 |
| **Recordly** | https://github.com/webadderallorg/recordly | Usage perso gratuit (AGPL-3.0) | Enregistrer l'écran avec zooms automatiques qui suivent le curseur, souris lissée, cadre propre, bulle webcam (alternative à Screen Studio à 29 $/mois). Les téléchargements officiels relèvent d'une licence commerciale ; les versions compilées soi-même sont libres : lire la page Releases avant des vidéos monétisées | ⚠️ | C16 |
| **Google Flow** | https://labs.google/flow | 50 crédits gratuits par jour (non cumulables) | Animer un logo, petits clips. « Omni 1.1 Flash » retiré le 05/12/2026 : prendre Omni 1.2 Flash ou Veo 3.1 Lite | ⚠️ | C13 |
| **Wan** (Alibaba) | https://wan.video | Oui (open source, sans filigrane) | Texte → vidéo, image → vidéo. En local, trop lourd pour la RTX 3050 | ⚠️ données en Chine | E1 |
| **CapCut** | capcut.com | Gratuit limité | Montage ; la fonction « AI Edit » vue en E35 est à crédits (vidéo sponsorisée) | ⚠️ | A25, E35 |

## 4. Images, design, musique

| Outil | Lien | Gratuit ? | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|---|
| **GIMP** | https://www.gimp.org | Oui | Retouche photo | ✅ | A25 |
| **Photopea** | https://www.photopea.com | Oui (avec pubs) | « Photoshop » gratuit dans le navigateur | ✅ | A25 |
| **MeiGen** | https://meigen.ai | Oui | Galerie de prompts d'images à copier dans Gemini ou ChatGPT (miniatures, visuels What if) | ✅ | B29 |
| **inspova.ai** | redirige vers yesand.ai | Non confirmé | Galerie d'images et vidéos avec prompts | ⚠️ | B29 |
| **Stitch** (Google) | https://stitch.withgoogle.com | Oui (test Google Labs) | Une phrase → écrans d'appli ou de site (maquettes J-TRACK) | ✅ | B35, E10 |
| **Mixboard** (Google) | https://labs.google/mixboard | Oui (test) | Planches d'idées avec images IA (entre Canva et Pinterest) | ⚠️ dispo France à vérifier | B35 |
| **Pomelli** (Google) | https://labs.google.com/pomelli | Oui (test, certains pays) | On donne l'adresse de sa boutique → posts et pubs à sa marque | ⚠️ dispo France à vérifier | B35, E10 |
| **Lyria 3 dans Gemini** | https://gemini.google/overview/music-generation/ | Oui (quota) | Créer une chanson originale (paroles + voix) : musiques pour ses vidéos au lieu de musiques YouTube interdites. Lire les conditions d'usage commercial | ⚠️ | E10 |
| **Google Opal** | https://labs.google/opal | Oui (test) | Petits enchaînements d'IA, comme n8n ou Make | ⚠️ | B35 |
| **Antigravity** (Google) | https://antigravity.google | Gratuit pour les particuliers | Éditeur de code IA ; Claude Code suffit à Jilani | ⚠️ | B35 |
| **synthid.com** | https://synthid.com | Oui | Savoir si une image a un filigrane IA (Google, OpenAI, NVIDIA, Kakao). « Rien trouvé » ne prouve rien | ⚠️ | D11 |
| **Canva, Figma, VistaCreate** | | Gratuit limité | Design | ⚠️ | A25 |

## 5. IA en ligne gratuites

| Outil | Lien | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|
| **DeepSeek** | https://chat.deepseek.com | Texte, raisonnement | ⚠️ gratuit, données en Chine | E1 |
| **Qwen** (Alibaba) | https://chat.qwen.ai | Chat, images, vidéos, recherche approfondie | ⚠️ gratuit, données en Chine | E1 |
| **Kimi** | https://kimi.com | Lire de très longs documents | ⚠️ gratuit, données en Chine | E1 |
| **Z.ai** (GLM-5) | https://chat.z.ai | Agent qui cherche sur le web et écrit du code | ⚠️ données en Chine | E1 |
| **Doubao** (ByteDance) | https://doubao.com | Surtout en chinois | ⚠️ peu utile | E1 |
| **Gemini** | https://gemini.google.com | Images (Nano Banana), résumés, recherche | ✅ gratuit avec quota | A16, A19 |
| **NotebookLM** (renommé Gemini Notebook, notebook.google, selon le skill `ia-pratique`) | notebook.google | Réviser, répondre à partir de ses documents | ✅ | A16 |
| **ChatGPT, Claude, Perplexity** (offres gratuites) | | Usage courant | ✅ gratuit limité | A25 |

Règle : ne rien coller de personnel ni de client dans les IA chinoises.

## 6. Apprendre gratuitement

| Ressource | Lien | Gratuit ? | Statut | Vidéo |
|---|---|---|---|---|
| **Little Language Lessons** (Google Labs) | https://labs.google/lll/ | Oui | ✅ | A2 |
| **Anthropic Academy** (cours Claude 101, Claude Code 101, agents, Cowork) | https://anthropic.skilljar.com | Oui, en anglais, certificat de fin de cours | ✅ | A31, B19 |
| **Wharton Prompt Library** | https://gail.wharton.upenn.edu/prompt-library/ | Oui, en anglais (tuteur, simulateur de négociation…) | ✅ | A31 |
| **HubSpot Academy** (marketing digital) | https://academy.hubspot.com/courses/digital-marketing | Oui | ✅ | B10 |
| **IBM SkillsBuild** (cybersécurité) | https://skillsbuild.org | Oui | ✅ | B10 |
| **Aide officielle Claude en français** (Chat, Cowork, Code, Design) | support.claude.com/fr ; code.claude.com/docs/fr/best-practices | Oui | ✅ | C6 |
| **3 vidéos YouTube pour apprendre Claude** | https://youtu.be/qkDQMUVzLNY ; https://youtu.be/XNemH4jU0YM ; https://youtu.be/53xYgNz3ajY | Oui | ✅ | C35 |
| **Google AI Essentials** | grow.google/ai-essentials | ❌ **payant** sur Coursera (environ 49 $/mois) | ❌ | B10 |
| **Claude Certified Architect** (examen) | anthropic-partners.skilljar.com | ❌ réservé aux employés des partenaires d'Anthropic, 125 $ | ❌ | B10 |
| **GitHub Foundations** (examen) | education.github.com | ⚠️ en général payant, sauf offre étudiante | ⚠️ | B10 |

## 7. Idées de contenu et statistiques

| Outil | Gratuit ? | Pour quoi faire | Statut |
|---|---|---|---|
| **Google Trends** | Oui | Sujets qui montent (TERA 24, What if) | ✅ |
| **Exploding Topics** | Gratuit limité | Tendances naissantes | ⚠️ |
| **AnswerThePublic**, **Ubersuggest** | 1 à 3 recherches par jour | Questions que les gens posent | ⚠️ |
| **Social Blade** | Oui | Stats des comptes concurrents | ✅ |
| **Google Analytics**, **Google Search Console** | Oui | Stats de son site | ✅ |
| **Metricool** | Offre gratuite | Planifier et analyser ses posts (déjà branché aux sessions de Jilani) | ✅ |
| **Trello**, **Discord**, **Notion** | Oui | Organisation, équipe | ✅ |
| **TweetDeck** | ❌ devenu payant (X Pro) | | ❌ |
| **Creator Studio** (Meta) | ❌ remplacé par Meta Business Suite | | ❌ |
| **Predis AI, Vidyo AI, Gencraft** | À crédits | | ⚠️ |

(Toute cette liste vient de la vidéo A25.)

## 8. Vie quotidienne

| Site | Lien | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|
| **CarCareKiosk** | https://fr.carcarekiosk.com | Vidéos gratuites en français pour l'entretien simple de sa voiture (marque → modèle → année → problème) : ampoules, batterie, essuie-glaces | ✅ | C18 |
| **Kiddo Worksheets** | https://www.kiddoworksheets.com | Fiches d'exercices à imprimer pour enfants, sans compte, générateur de calculs avec corrigé. En anglais | ✅ (« c'est terminé pour les profs » est faux) | C19, E16 |
| **Have I Been Pwned** | https://haveibeenpwned.com | Vérifier si son e-mail est dans une fuite | ✅ | B30 |
| **VirusTotal** | https://www.virustotal.com | Analyser un fichier ou une adresse IP suspecte | ✅ | E31 |

## 9. Gadgets PC et téléphone

| Outil | Lien | Gratuit ? | Pour quoi faire | Statut | Vidéo |
|---|---|---|---|---|---|
| **PhoneBox** | https://github.com/ersinkoc/phonebox | Oui (open source) | Vieux téléphone Android = écran de bureau (PC, sessions Claude Code, limites Claude). Wi-Fi maison seulement | ⚠️ | E9 |
| **Bloom** | https://github.com/little-systems/bloom | Oui (GPL-3.0) | Île dynamique et dock sur Windows. Installeur non signé : page Releases + virustotal.com | ⚠️ gadget | E28 |
| **Cicada** | https://github.com/wquguru/cicada | En partie (sous-titres gratuits avec Ollama ; voix traduite par clé Ling payante après le crédit) | Traduction en direct dans Zoom, Teams, Discord, WhatsApp (Ctrl droite sous Windows) | ⚠️ | E30 |
| **tv-home** | https://github.com/mihirgupta0900/tv-home | Oui (MIT) | Nettoyer une Android TV / Google TV (pas Samsung, LG, Fire TV) | ⚠️ | D33 |

## 10. Skills et plugins Claude Code gratuits cités (à passer dans SkillSpector avant d'installer)

| Nom | Lien | Pour quoi faire | Déjà chez Jilani ? | Vidéo |
|---|---|---|---|---|
| Caveman | https://github.com/JuliusBrussee/caveman | Réponses très courtes = moins de tokens | non | A20, D3 |
| Context Mode | https://github.com/mksglu/context-mode | Garde le contexte propre (la « Gateway » est payante) | non | D3 |
| Graphify | https://github.com/safishamsi/graphify | Carte du code pour moins relire | **oui** (+ CodeGraph sur le PC) | A35, B26 |
| claude-video-effects | https://github.com/Vibha-Ramprakash/claude-video-effects | `/effects orbit`, `spotlight`, `match-cut`… sur ses vidéos face caméra (licence à lire) | non | E6 |
| youtube-agent-skill | https://github.com/Jakeschincariol/youtube-agent-skill | `/yt-viral`, `/yt-shorts`, `/yt-package`, `/yt-retention` | non | E15 |
| instagram-agent-skill | https://github.com/Jakeschincariol/instagram-agent-skill | Reels et idées virales, ne publie rien seul | non | D22 |
| founder-skill | https://github.com/Jakeschincariol/founder-skill | Prix, offre, concurrents, panel de 100 acheteurs simulés | non | D9 |
| logo-design-skill | https://github.com/kaankiziltug/logo-design-skill | Créer un logo (3 concepts, favicon) | non | D21 |
| linkedin-skills | https://github.com/sergebulaev/linkedin-skills | Posts LinkedIn en brouillon (ne pas brancher Publora, payant) | non | D18 |
| career-ops | https://github.com/career-ops-hq/career-ops | Tri d'offres d'emploi, CV, suivi ; n'envoie rien seul | non | D34 |
| arena-skill | https://github.com/Jakeschincariol/arena-skill | Sous-agents qui s'affrontent (gros quota) | non | D1 |
| Emil Kowalski skills | https://github.com/emilkowalski/skills | Typographie et animations de sites | non | C20 |
| Karpathy CLAUDE.md | https://github.com/forrestchang/andrej-karpathy-skills | Règles : simple, chirurgical, vérifiable | non | C17 |
| Task Observer | https://github.com/rebelytics/one-skill-to-rule-them-all | Améliore ses skills en observant ses sessions | non | C9, D3 |
| Remotion skills | `npx skills add remotion-dev/skills` | Vidéos en code (gratuit pour un particulier) | oui (`remotion-video`) | A36, B11 |
| UI UX Pro Max, Superpowers, Marketing Skills | | | **oui** | A15, A30, E27 |
| Plugin Legal d'Anthropic | https://github.com/anthropics/knowledge-work-plugins | Relire un contrat (pensé pour le droit américain) | non | B25 |

## 11. Payants déguisés ou à éviter ❌

| Outil | Pourquoi | Vidéo |
|---|---|---|
| Pollo AI (et Pollo MCP, Pollo Motion) | Crédits puis abonnement ; vidéos sponsorisées, lien affilié, code promo | B14, C2, C25, D28, E34 |
| Klap | Un essai avec filigrane puis environ 14,5 $/mois | D6 |
| Emergent | 10 crédits gratuits par mois, hébergement 50 crédits, abonnement 17 à 20 $/mois | A4, D17 |
| Sandcastles (`/analyze`) | 39 à 499 $/mois, pas d'offre gratuite | C7 |
| 21st.dev Magic MCP | Très peu de crédits gratuits puis abonnement ; clé API montrée à l'écran | A15, A27 |
| Higgsfield | Crédits payants | E32 |
| MiroFish | Logiciel gratuit mais chaque simulation consomme une API payante | E24 |
| Connecteur Perplexity | Clé API payante | C8, D25 |
| Claude dans Chrome, Claude dans Google Sheets/Docs | Offres Claude payantes seulement | C8, C21, D15 |
| Claude Meetings | Team et Enterprise seulement | E19 |
| Claude Max gratuit 6 mois | Réservé aux mainteneurs de très gros projets open source | B18 |
| Claude Corps (85 000 $) | Réservé aux personnes autorisées à travailler aux États-Unis | B32 |
| IntelBase, PimEyes, FaceCheck ID | Payants, et pistage interdit sur les autres | B20, B30 |
| Hume, ElevenLabs | Crédits ; voix gratuites : Edge (`fr-FR-DeniseNeural`), Piper | C11, D5 |
| Adobe LLM Optimizer | Payant | A4 |
| Ruflo, Headroom, OmniRoute | Écartés : trop lourds ou chiffres d'économie non prouvés ; Headroom envoie des statistiques par défaut | C3, C4, C9 |
| G0DM0D3 « God Mode » | Jailbreak, compte banni possible | E22 |
| yout-ube.com | Site tiers inconnu | C22 |
| Émulateurs pris sur de faux sites, AnyPS5 « GTA VI », jeux navigateur non officiels | Virus, piratage | D30, D32 |
