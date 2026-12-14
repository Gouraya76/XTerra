# Modèle de mémoire en fichiers numérotés

Le créateur @hippo_vlt montre (vidéo 257) un dépôt GitHub privé avec un `CLAUDE.md` et ces fichiers, que tous ses agents lisent avant d'agir :

| Son fichier | Rôle affiché |
|---|---|
| 01_MEMOIRE_COMPTE_CLAUDE.md | Mémoire à importer dans le compte Claude |
| 02_SOCLE_… .md | Socle stable (ce qui ne change pas : identité, offre de base) |
| 03_ETAT_ACTUEL.md | État actuel, avec une section « En une minute » |
| 04_HISTORIQUE.md | Historique |
| 05_DECISIONS.md | Registre des décisions |
| 06_OFFRE_VALIDATION_TERRAIN.md | L'offre et ce que les clients en disent |
| 07_ACQUISITION_CRM.md | Comment on trouve les clients, suivi des prospects |
| 08_PRODUITS_SYSTEMES_ASSETS.md | Produits, systèmes, ressources |
| 09_CONTENUS_RECENTS.md | Contenus récents et aimants à prospects |
| 10_REGISTRE_OUVERT.md | Hypothèses, questions et contradictions ouvertes |
| 11_PROTOCOLE_MISE_A_JOUR.md | Qui met à jour quoi, et quand |
| 12_ACQUISITION_OS_V1.md | Le système d'acquisition |
| 13_SYSTEMES_TECHNIQUES.md | Systèmes techniques et leurs contraintes |
| 14_PREFERENCES_OPERATIONNELLES.md | Préférences de travail du fondateur |
| FIL.md | Le fil commun des conversations |
| PRIORITES.md, QUESTIONS-TRANCHEES.md | Priorités, questions déjà tranchées |

## Correspondance avec le coffre `cerveau` de Jilani (ne rien renommer, compléter)
| Besoin | Où chez Jilani | À créer si absent |
|---|---|---|
| En une minute / état actuel | `INDEX.md` (« À retenir ») | une section « En une minute » en haut |
| Profil, préférences | `profil.md` | — |
| Décisions | `registres/` | `registres/decisions.md` (une ligne datée par décision) |
| Questions ouvertes | `registres/blocages.md` | `registres/questions-ouvertes.md` |
| Questions tranchées | — | `registres/questions-tranchees.md` |
| Historique, fil commun | `journal/AAAA-MM-JJ.md`, `discussions/` | — |
| Projets et chantiers | `projets/`, `chantiers/` | — |
| Outils et contraintes techniques | `boite-a-outils/`, `depots/`, `appareils/` | — |
| Protocole de mise à jour | `CLAUDE.md` du coffre, `outils/sauver.sh` | — |
| JILANI MONEY (séparé) | dépôt jilani-money, dossier `Mémoire Claude/` | — |

## Règles d'écriture
- Chaque ligne commence par la date (`2026-12-14 —`).
- On n'efface pas une décision : on écrit la nouvelle en dessous avec « remplace la décision du … ».
- Pas de secret, pas de donnée personnelle de clients ou de prospects dans la mémoire partagée.
- Une contradiction trouvée va dans les questions ouvertes, pas dans une correction silencieuse.
