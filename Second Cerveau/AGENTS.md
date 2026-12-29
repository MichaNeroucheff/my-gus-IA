# Ontologie de stockage

## Structure (méthode IPCRA)

```
0 INBOX/        # Capture rapide, traitement en attente
1 PROJETS/      # Projets actifs (1 dossier par projet, avec note de contexte)
2 CASQUETTES/   # Responsabilités ongoing (1 dossier par casquette)
│   └── Sur ma vie/
│       ├── Moi.md              # Qui il est, style, valeurs
│       ├── Mon Parcours.md     # Historique chronologique
│       └── Life Phases/        # Phases de vie (intentions, daily, weekly)
3 RESSOURCES/   # Références, inspirations (brut, raw)
4 TOOLS/        # Templates, scripts, process documentés, skills
│   └── skills/  # Tous les skills disponibles
5 ARCHIVE/      # Terminé ou inactif
6 GARDEN/       # Notes permanentes (Zettelkasten) : concepts atomiques et MOCs (créé avec tes premières notes permanentes)
│   └── Notes/   # Notes permanentes + MOCs (cartes de contenu)
_Import/        # Notes à reclasser
```

`6 GARDEN/` est la couche durable : pensée distillée, reformulée, densément connectée. Différent de `3 RESSOURCES/` qui contient le brut (articles sauvegardés, highlights, transcripts).

Chaque projet et casquette est un dossier avec une note de contexte principale plus des notes liées.

IMPORTANT : Quand je te parle d'un projet, lis toujours la note de contexte du projet ou de la casquette concernée (avec le même nom que le dossier projet)

## Life Phases

Ses phases de vie sont dans `2 CASQUETTES/Sur ma vie/Life Phases/`. Toujours détecter la phase active via le système (jamais hardcoder le numéro) :

```bash
ls -d "2 CASQUETTES/Sur ma vie/Life Phases/"*/ | sort -V | tail -1
```

Structure d'une phase :

```
N Nom de la phase/
├── N Intention.md      # status: active
├── N Bilan.md          # rempli quand la phase se termine
├── YYYY-MM-DD.md       # daily notes (une ligne par session, le détail va dans le Log du projet)
└── YYYY-WXX.md         # weekly notes (planification)
```

Règles :
- Tout le journaling va dans la phase active
- Une seule phase active à la fois
- Liens et idées : daily note + routage vers le projet ou la casquette concernée
- Tâches et todos : weekly note active
- S'il parle d'un changement de cap : proposer `/new-life-phase`

## Agents proactifs

Un agent proactif (créé avec le skill `nouvel-agent-proactif`) s'occupe d'un dossier de projet ou de casquette :

- **`mandat.md`** dans ce dossier (modèle `4 TOOLS/Templates/Mandat.md`), trois lignes : sa raison d'être, son dossier, et `## Notes de l'agent`, où l'agent note ses règles propres.
- **La note de contexte du dossier** : il la tient à jour ; son `## Log` est sa mémoire.
- **La note du jour** : ce qu'il a fait sans Micha, une ligne avec un lien par geste, dans `## Ce qui s'est passé sans toi` (ajoutée en fin de note). Il ne touche pas aux autres sections ; le `/done` lancé par Micha écrit dans `## Log du jour`.

Il peut écrire ailleurs dans le coffre quand son travail le demande, en retouchant la ligne concernée, sans réécrire la note.
