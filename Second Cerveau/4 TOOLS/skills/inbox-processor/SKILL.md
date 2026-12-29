---
name: inbox-processor
description: "Trier l'inbox du second cerveau (réunions, lectures, notes, fichiers en vrac) : chaque élément part vers son projet, sa casquette, les ressources, l'archive ou la corbeille, après une recherche de doublons. Un plan complet, groupé par destination, est validé avant tout déplacement. Mode programmé pour un tri du soir sans humain. À utiliser quand « trie mon inbox », « traite l'inbox », « range mes notes »."
---

# Inbox Processor

Trie `Second Cerveau/0 INBOX/` (sous-dossiers compris). Chemins relatifs au dossier `Second Cerveau/`. On déplace et on renomme ; on ne réécrit jamais le contenu d'une note.

**Granola sans plan payant** (pas de capteur) : avant de trier, si le MCP Granola est connecté, liste les réunions des derniers jours (`search_meetings`) et crée dans `0 INBOX/` une note `AAAA-MM-JJ - Titre.md` par réunion absente du coffre (résumé, puis transcript avec `get_meeting_transcript`), frontmatter `type: reunion`, `source: granola`, `source_id: <id de la réunion>` (comme le capteur). Une réunion dont le `source_id` existe déjà dans le coffre ne se recrée pas.

## Mode programmé (sans humain)

Lancé par une routine avec la consigne « mode programmé ». Tu ne poses aucune question.

- Tu déplaces seulement ce qui est sûr : l'élément cite un projet ou une casquette existant (lien ou nom exact), ou c'est une référence évidente (article, surlignage) qui va dans `3 RESSOURCES/`. Deux notes de surlignages du même livre : ajoute à la fin de l'ancienne les seuls surlignages qui n'y sont pas, puis range la nouvelle dans `5 ARCHIVE/Corbeille AAAA-MM-JJ/` (seule exception à la règle suivante).
- Le reste ne bouge pas. Jamais de suppression, d'archive ni de nouveau projet. Une note d'alerte d'un capteur (« connexion à refaire ») reste où elle est.
- Dans la note du jour (phase active, créée depuis `4 TOOLS/Templates/Daily Note.md` si elle manque), section `## Ce qui s'est passé sans toi` ajoutée en fin de note, et nulle part ailleurs : une ligne par déplacement (`- [[Note]] rangée dans [[Projet]]`), puis une ligne « Inbox : N éléments à trier avec toi », alerte éventuelle en tête. Inbox vide : rien.

## Mode normal

### 1. Cartographier les destinations

Relister à chaque fois, les dossiers bougent : `ls "1 PROJETS" "2 CASQUETTES" "3 RESSOURCES"`. Ouvre les dossiers candidats pour voir leurs conventions de nommage.

### 2. Analyser chaque élément

Frontmatter et début de chaque fichier. Pour une réunion : date, participants, objet. Plus de 10 fichiers : un petit script qui imprime ces champs pour tous va plus vite.

### 3. Chercher les doublons

Avant de proposer une destination, vérifie que le contenu n'est pas déjà rangé (hors `0 INBOX/`) : par identifiant (`source_id`, URL), par date dans les noms de fichier, par noms des participants. Un doublon va à la corbeille, avec le chemin de la note qui le couvre.

### 4. Arbitrer

| Élément | Destination |
|---|---|
| Lié à un projet en cours | `1 PROJETS/<projet>/` |
| Lié à une responsabilité permanente | `2 CASQUETTES/<casquette>/` |
| Initiative nouvelle avec un objectif et plusieurs actions | nouveau projet (modèle `4 TOOLS/Templates/Projet.md`), seulement si [Prénom] le valide |
| Référence, lecture, surlignage, idée à garder | `3 RESSOURCES/<thème>/` |
| Terminé, dépassé, déjà traité | `5 ARCHIVE/` |
| Doublon, note vide, sans valeur | corbeille |

Renomme en `AAAA-MM-JJ - Description claire.md` (jamais « New note », « Réunion Zoom »), ou selon la convention du dossier de destination. En cas de doute, pose la question dans le plan plutôt que trancher.

### 5. Proposer le plan complet, puis attendre

Tout d'un coup, groupé par destination :

```
## [[Projet A]]
- fichier → nouveau nom
## 3 RESSOURCES/IA
- ...
## Corbeille
- fichier : raison (doublon de [[Note]])

Questions :
1. ...
```

**Rien ne bouge avant le « ok » de [Prénom].** Il peut corriger une ligne : refais seulement ces lignes.

### 6. Exécuter

- Un script avec la liste `(source, destination)` et un contrôle préalable : chaque source existe, aucune destination n'existe déjà. Une erreur : rien ne bouge.
- Crée les dossiers manquants. Noms de fichiers en NFC.
- Corbeille : un dossier `5 ARCHIVE/Corbeille AAAA-MM-JJ/`, jamais `rm`.
- Un `.canvas` déplacé : mets à jour les chemins de ses nœuds `file`.

### 7. Vérifier

`ls -A "0 INBOX"` : il ne reste que ce que [Prénom] a voulu garder. Compte rendu en 3 lignes : combien par destination, les doublons écartés, ce qui reste.
