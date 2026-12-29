# Fiche de suivi : modèle et preuves

Chargé au démarrage (création de la fiche) ou pour vérifier ou reconstruire l'état. Les procédures de mise à jour (fin d'étape, fin de bloc) sont dans `SKILL.md`.

## Où elle vit

Nouvelle fiche : `Second Cerveau/2 CASQUETTES/Sur ma vie/Suivi initialisation.md`. Une fiche existante, notamment dans `Second Cerveau/1 PROJETS/Bootcamp IA/` ou ses archives, reste à son emplacement : ne la déplace pas et ne crée pas de doublon. Elle survit à l'archivage du skill. Pour la retrouver : recherche `Second Cerveau/**/Suivi initialisation.md`. Aucun projet Bootcamp n'est créé par défaut.

## Modèle à copier à la création

Remplace `AAAA-MM-JJ` par la date du jour. N'ajoute aucune case à cocher (`- [ ]`) dans ce fichier.

````markdown
---
type: reference
contexte: "[[Moi]]"
statut: en cours
derniere_activite: AAAA-MM-JJ
prelude: non
---

# Suivi initialisation

Cette fiche est tenue par le skill `initialisation` pour reprendre au bon endroit. Tu peux la lire. Évite de la modifier à la main.

## Environnement déclaré

- OS :
- Outil :
- Modèle :
- Déclaré le : AAAA-MM-JJ (valeurs données par l'élève, à vérifier)

## Blocs

| Bloc | Nom | Statut | Fichiers produits |
|---|---|---|---|
| 1 | Configuration | à faire | |
| 2 | Casquettes et projets | à faire | |
| 3 | Parcours | à faire | |
| 4 | Vision, valeurs et rythme | à faire | |
| 5 | Phase de vie | à faire | |
| 6 | Enrichir | à faire | |

## Reprise

(une phrase sur l'endroit exact où l'on s'est arrêté dans le bloc en cours, vide sinon)

## Casquettes retenues

| Casquette | Statut |
|---|---|

## Projets retenus

| Projet | Casquette | Statut |
|---|---|---|

## Candidats (brut)

## À trier plus tard

## Documents en attente
````

## Statuts

- Blocs et lignes de tableaux : `à faire`, `en cours`, `fait`, `passé`. `passé` signifie que l'élève a choisi de sauter : le menu Approfondir ne le propose plus. `à faire` est différent de `passé`.
- En-tête `statut` : `en cours` (par défaut), `socle terminé` (fin du bloc 2 faite), `terminé` (clôture faite), `sorti` (l'élève a choisi d'arrêter pendant le Socle). Un statut `sorti` ou `terminé` n'empêche pas de relancer le skill.
- En-tête `prelude` : `non` à la création de la fiche, `oui` quand le prélude du bloc 1 est fait (ou que l'élève dit le connaître). Tant qu'il vaut `non`, le bloc 1 exécute le prélude avant l'étape 1a.

## Preuves : comment vérifier qu'une étape est faite

La fiche ne fait pas foi seule. Pour vérifier une étape, ou pour reconstruire l'état quand la fiche est absente, cherche la preuve ci-dessous avec des recherches simples (existence d'un fichier, présence d'un texte). Ne relis pas les fichiers en entier.

« Vide » a le sens défini dans `SKILL.md` (aucun texte, ou seulement un commentaire HTML ou un texte entre crochets). Une section absente compte comme vide.

Les chemins de `Moi.md` : `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md`. Dossier des phases : `Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/`.

| Bloc | Étape | Preuve |
|---|---|---|
| 1 | Prélude | L'en-tête `prelude` de la fiche vaut `oui` (aucune trace dans le vault : sans fiche, le prélude est proposé de nouveau) |
| 1 | 1a Noms | `AGENTS.md` à la racine du workspace ne contient plus `[Nom IA]` ni `[Prénom]` |
| 1 | 1b Style | La section « Style de communication IA » de `Moi.md` n'est pas vide |
| 1 | 1c Qui je suis | La section « Qui je suis » de `Moi.md` n'est pas vide |
| 2 | 2a Récit | La section « Candidats (brut) » de la fiche n'est pas vide |
| 2 | 2b Tri | Les tableaux « Casquettes retenues » et « Projets retenus » ou la liste « À trier plus tard » ne sont pas vides |
| 2 | 2c Casquettes | Pour chaque casquette `fait` : `Second Cerveau/2 CASQUETTES/[Nom]/[Nom].md` existe |
| 2 | 2d Projets | Pour chaque projet `fait` : `Second Cerveau/1 PROJETS/[Nom]/[Nom].md` existe |
| 2 | Sortie du bloc 2 | L'en-tête `statut` de la fiche vaut `socle terminé` ou plus |
| 3 | Temps 1 : parcours | `Mon Parcours.md` (même dossier que `Moi.md`) contient un récit réel, hors frontmatter, titre, commentaires et placeholders |
| 3 | Temps 2 et 3 : profil | `Moi.md` contient des informations réelles sous **Forces :**, **Faiblesses :** et **Passions :**, ou la fiche indique explicitement les parties que l'élève a choisi de passer. Le MBTI reste facultatif. Sans preuve, demande où il s'est arrêté ; ne marque pas tout le bloc fait sur le seul parcours |
| 4 | 4a Vision | `Moi.md` contient le titre `## Vision long-terme` et la mention `**Journée idéale :**` |
| 4 | 4b Valeurs et rythme | Les sections « Valeurs et principes » et « Comment je travaille » de `Moi.md` ne sont pas vides |
| 5 | Phase de vie | L'intention réelle de la phase active est renseignée ; le dossier existe ; `folder` dans `.obsidian/daily-notes.json`, `weeklyNoteFolder` dans `.obsidian/plugins/calendar/data.json` et le lien de l'index pointent sur cette phase. Vérifie chaque preuve séparément, même si le dossier est déjà renommé |
| 6 | Enrichir | Pas de preuve vérifiable : la déclaration de l'élève fait foi |

## Reconstruire l'état sans fiche

Pour chaque étape, applique la preuve. Les étapes 2a et 2b se déduisent de l'existence des notes de casquettes et de projets (marque-les faites si au moins une note existe). Un bloc est `fait` si toutes ses étapes le sont, `en cours` si certaines seulement. Présente le résultat à l'élève (« Voilà ce que je vois, c'est juste ? »), corrige selon sa réponse, puis crée la fiche avec ces statuts.
