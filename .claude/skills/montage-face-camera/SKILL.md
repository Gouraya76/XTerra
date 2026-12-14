---
name: montage-face-camera
description: Monter automatiquement une vidéo où quelqu'un parle face caméra (ou une voix off) enregistrée en une seule prise, avec la méthode « reprise » : le script retire les phrases ratées, raccourcit les blancs, fabrique la vidéo coupée, un rapport des coupes et les sous-titres. À utiliser dès qu'il y a une prise parlée à nettoyer (vidéo explicative, pub avec la voix de Jilani, voix off, tuto, podcast court), des silences ou des hésitations à enlever, des sous-titres à produire, ou quand Jilani demande comment tourner pour que le montage se fasse tout seul.
---

# Montage automatique d'une prise face caméra (méthode « reprise »)

Méthode montrée par @koeurtis77kg (35 vidéos montées en une semaine : environ 3 heures de prises, moins d'une heure gardée, plus de 1 000 coupes), reprise ici dans un script testé : `monter_prise.py`.

## 1. La règle de tournage à donner à Jilani

Ce que montre la vidéo, mot pour mot quand c'est possible :
1. Pas de texte écrit à lire : il parle librement de son sujet.
2. **Une seule prise, sans jamais arrêter l'enregistrement.**
3. Au début de la prise, il dit le nom du clip (« IA 6 ») : ce passage est coupé au montage.
4. Quand il se trompe : **un petit silence, le mot « reprise », un petit silence**, puis il **redit la phrase entière depuis son début**. Le montage garde toujours la dernière version complète.
5. On peut se tromper plusieurs fois de suite sur la même phrase : même geste à chaque fois.
6. Ses vidéos montées durent de 65 à 119 secondes (constat, pas une règle qu'il donne).

Le script compte sur un silence d'environ une demi-seconde à une seconde autour du mot : le conseiller à Jilani.

## 2. Lancer le montage

```
python3 -I .claude/skills/montage-face-camera/monter_prise.py prise.mp4 --srt
```

Besoins (gratuits) : `ffmpeg` et `pip install faster-whisper`. Tourne sans carte graphique.

Ce qui sort, à côté de la prise :
- `prise-monte.mp4` : la vidéo coupée (marche aussi avec un fichier son : `.wav`, `.mp3`) ;
- `prise-monte.coupes.txt` : chaque phrase retirée, avec l'instant où la réécouter dans la vidéo finale ;
- `prise-monte.plan.json` : les tranches gardées (pour refaire le montage dans un autre outil) ;
- `prise-monte.srt` : les sous-titres de la vidéo finale (avec `--srt`).

Réglages utiles :

| Option | Effet | Défaut |
|---|---|---|
| `--mot` | le mot dit après une erreur | reprise |
| `--silence` | blanc maximum gardé tel quel (secondes) | 0.6 |
| `--pause` | durée laissée à la place d'un long blanc | 0.25 |
| `--marge` | marge avant et après chaque coupe | 0.10 |
| `--modele` | précision de l'écoute : `small`, `medium`, `large-v3` (plus lent, plus juste) | small |
| `--plan-seulement` | écrit le rapport sans fabriquer la vidéo | non |

Rythme plus nerveux (TikTok) : `--silence 0.4 --pause 0.15`. Ton posé : `--silence 0.9 --pause 0.4`.

## 3. Contrôle obligatoire avant de montrer le résultat

L'écoute automatique se trompe : elle peut rater un « reprise », en entendre un qui n'existe pas, ou couper un mot. Donc :

1. Lire `…coupes.txt` : chaque coupe doit retirer une phrase ratée **et** garder sa version réussie. Une coupe marquée « début de phrase estimé, à réécouter » est moins sûre.
2. Relire le « TEXTE GARDÉ » d'un bout à l'autre : il doit se lire comme un texte normal, sans phrase en double ni phrase coupée.
3. Si le script affiche « le mot s'entend encore dans la vidéo finale », vérifier la phrase citée : soit c'est une phrase normale (« la reprise économique »), soit un signal raté. Dans ce cas, relancer avec `--modele medium` ou corriger le plan à la main.
4. Les sous-titres servent aussi de contrôle : une phrase bizarre dans le `.srt` = une coupe à vérifier. **Corriger les sous-titres à la main avant de les incruster** (noms propres, chiffres, mots techniques).
5. Dire à Jilani ce qui a été vérifié et ce qui reste douteux. Ne jamais annoncer « c'est monté » sans avoir fait ces contrôles.

Le mot choisi ne doit pas être un mot du sujet. Dit au milieu d'une phrase normale, sans silence autour et sans phrase redite ensuite, il est gardé.

## 4. L'habillage (le format de ses vidéos explicatives)

Observé image par image :
- **Titre en jaune incrusté sur lui** au début (numéro seulement quand c'est une série), puis lui face caméra sur fond uni éclairé.
- **Sous-titres en bas, 1 ou 2 lignes courtes**, un mot important en couleur (jaune).
- Des **cartes au-dessus de sa tête** pour les mots-clés ; des **captures de vraies pages** surlignées, avec la source et la date.
- Dès qu'il parle d'un chiffre ou d'un tableau : **l'explication passe en plein écran** (tableau animé, formule qui s'écrit), la voix continue dessous.
- Un bouton « abonnez-vous » au milieu ; un carton final « Demain… » qui annonce la suite.
- Mention « Exemple : chiffres inventés pour la vidéo » quand c'est le cas.
- Ses outils : **HyperFrames** (HeyGen) pour les écrans animés, pilotés par un fichier `plan.py` qui associe chaque instant à un mot ; Blender (via `mcp-for-blender`) pour les objets 3D.

Avec les outils de Jilani : fabriquer ces écrans en page web animée et les capturer en vidéo (navigateur automatisé déjà installé), puis les assembler avec `ffmpeg` aux instants donnés par le `.srt` ou le `.plan.json`. Pour la musique et le rythme : skill `vlog-tournage-montage`.

**Piège connu** : l'écoute automatique (Whisper) invente parfois des phrases sur les silences (« Merci d'avoir regardé ») : les retirer des sous-titres. Chaque coupe se réécoute à part.

## 5. Sans ce script

Même règle au tournage ; `auto-editor` retire les blancs ; chercher « reprise » dans la transcription et couper la phrase ratée à la main ; importer le `.srt` dans le logiciel de montage.
