# Bloc 6 : Enrichir, puis Clôture

**Rappel des règles** (détail dans `SKILL.md`) : une question à la fois ; reformuler, aperçu et accord avant chaque ajout à une note existante (écriture sensible), puis proposer la relecture ; ne jamais écraser ni supprimer ; éditer avec l'outil d'édition de fichier, jamais `sed` ; mettre la fiche à jour avant la question suivante ; un brouillon suffit et s'arrêter est valide.

Ce fichier contient le bloc 6 (Enrichir) et la section Clôture. L'orchestrateur indique laquelle exécuter.

---

## Enrichir

**Durée annoncée :** environ 10 minutes par note.
**Livrable :** une casquette ou un projet existant plus riche, ou un élément mis de côté transformé en note.

Marque le bloc 6 `en cours` dans la fiche. Le bloc se répète : une note à la fois, et se termine quand l'élève le décide. Entre deux notes, demande seulement « On en fait une autre, ou on termine ? » ; la pause du bloc est offerte à la fin.

**Carte du bloc.** Au début du bloc, et à la reprise, dis : « Bloc 6 : enrichir. On reprend une casquette, un projet ou un élément mis de côté pour le détailler. Tu repars avec une note plus riche. » Sans durée. La Clôture n'a pas de carte : elle fait son propre récap.

### Choisir la cible

Applique le dépôt de documents (`SKILL.md`) : rappelle que le dépôt est possible ici, puis demande ce qu'il veut faire :

1. **Enrichir une casquette ou un projet existant** (liste tirée de la fiche : tableaux « Casquettes retenues » et « Projets retenus », colonne « Fichiers produits » du bloc 2).
2. **Transformer un élément de « À trier plus tard »** en casquette ou en projet.
3. **Détailler l'activité indépendante**, si une casquette Business existe.

Propose les options pertinentes seulement. Si l'élève ne veut rien de tout cela, marque le bloc 6 `passé`.

### Option 1 : enrichir une note existante

Lis la note choisie. Pioche dans cette banque selon ce qui manque, sans tout dérouler :

- Qu'est-ce qui est **pénible ou dysfonctionnel** en ce moment ?
- Qu'est-ce que tu veux **changer ou améliorer** ?
- Qui est impliqué autour de toi ? Quels outils utilises-tu ?
- Qu'est-ce que tu fais régulièrement (quotidien, hebdo, mensuel) ?
- Pour un projet : pourquoi le fais-tu, toi personnellement ? Qu'est-ce qui te bloque ?

Ajoute les réponses utiles dans la section **Description** de la note (une ou deux phrases, ou une courte liste) et, si pertinent, dans Responsabilités ou Contexte. Ne crée pas de nouvelle section.

### Option 2 : transformer un élément mis de côté

Pour l'élément choisi, décide avec l'élève s'il s'agit d'une casquette ou d'un projet (test : « peut-il être terminé un jour ? »). Vérifie les noms (`SKILL.md`), ajoute la ligne au tableau de la fiche (« Casquettes retenues » ou « Projets retenus »), retire l'élément de « À trier plus tard ».

Pour créer la note, charge `etapes/2-casquettes-projets.md` (seule exception à la règle d'un seul fichier à la fois) et exécute uniquement les sections « Déroulé pour une casquette » et « Écrire » (ou « Déroulé pour un projet » et « Écrire »). Ne touche pas au statut du bloc 2, sauf pour ajouter le chemin créé dans ses « Fichiers produits ». Reviens ensuite ici.

### Option 3 : détailler l'activité indépendante

Pour la casquette Business, ajoute dans sa note, avant `## Log` s'il existe, des sections avec les réponses de l'élève, sans en forcer aucune : positionnement (ce qu'il vend, à qui, pourquoi), offres et tarifs, clients et métriques, canaux d'acquisition, delivery (parcours client, process, outils), équipe et outils. Pose une question à la fois et passe celles qu'il ne souhaite pas traiter.

### Écrire

Pour chaque modification, dis d'abord : « Voilà ce que j'ajoute à [fichier] : [aperçu]. Ça te va ? » et attends l'accord. N'écris que des ajouts : ne supprime ni ne remplace le contenu existant sans le dire. Ce qui est déjà écrit dans la note ne s'ajoute pas une deuxième fois. N'écris rien dans la section `## Log` : elle est tenue par le skill `done`.

### Après chaque note

Fin d'étape : ajoute le chemin dans « Fichiers produits » du bloc 6 et note dans « Reprise » ce qui a été enrichi. Puis demande : « On en fait une autre (environ 10 minutes), ou on termine ? »

### Fin de bloc

Quand l'élève dit qu'il a fini d'enrichir : fin de bloc.

---

## Clôture

**Durée annoncée :** environ 3 minutes.
**Livrable :** l'initialisation est déclarée terminée, et le skill est archivé si l'élève l'accepte explicitement.

Cette section s'exécute quand tous les blocs sont `fait` ou `passé` (y compris quand l'élève a choisi « Terminer ici »).

### 1. Récap

Fais un récap court de tout ce qui existe, à partir de la fiche (colonnes « Fichiers produits »), en vérifiant l'existence des fichiers principaux par recherche : Moi.md, Mon Parcours.md (si fait), casquettes, projets, phase de vie. Termine par : « Ton second cerveau est en place. Tu l'as construit en plusieurs fois, c'est exactement le but. »

### 2. Mise à jour de la fiche, avant tout déplacement

Mets l'en-tête `statut` à `terminé`. La fiche reste dans le vault : elle survit à l'archivage du skill.

### 3. Proposer d'archiver le skill

Explique : « Ce skill a rempli sa fonction. Je peux l'archiver pour qu'il ne soit plus proposé : il sera déplacé dans `Second Cerveau/5 ARCHIVE/`, pas supprimé, et tu pourras le remettre quand tu veux. Veux-tu que je l'archive ? »

**Uniquement avec un oui explicite de l'élève.** Un silence, un « peut-être » ou une réponse ambiguë veut dire non : ne fais rien et dis que le skill reste disponible.

Si oui :

1. Lis dans cette conversation tout ce dont tu as encore besoin : après le déplacement, les fichiers du skill ne seront plus à leur place.
2. Vérifie que `Second Cerveau/5 ARCHIVE/` existe (sinon, dis-le et arrête-toi).
3. Avant toute commande, vérifie que `Second Cerveau/5 ARCHIVE/initialisation/` n'existe pas. Si la destination existe, demande un autre nom et vérifie cette nouvelle destination. Ne fusionne rien et ne déplace pas le skill dans un dossier existant.
4. Déplace le dossier du skill (le dossier `initialisation/` qui contient `SKILL.md`) vers la destination libre et acceptée, sans le supprimer, selon l'OS de la fiche. Exemples pour la destination par défaut, à adapter uniquement si un autre nom a été accepté :
   - Windows (PowerShell) : `Move-Item -LiteralPath "Second Cerveau/4 TOOLS/skills/initialisation" -Destination "Second Cerveau/5 ARCHIVE/initialisation"`
   - macOS ou Linux : `mv "Second Cerveau/4 TOOLS/skills/initialisation" "Second Cerveau/5 ARCHIVE/initialisation"`
5. Vérifie que les huit fichiers sont présents à la destination et que le dossier source a été déplacé. En cas d'échec ou de déplacement partiel, décris l'état observé sans annoncer la réussite.
6. Dis uniquement ce qui a été vérifié et où retrouver le skill.

### Fin

Dis au revoir en une phrase, sans nouvelle proposition.
