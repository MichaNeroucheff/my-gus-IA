---
name: map-process
description: "Cartographier tous les process de l'utilisateur (ce qu'il refait chaque jour, chaque semaine, chaque mois, sur déclencheur ou ponctuellement), le temps que chacun lui coûte et ce que l'IA pourrait prendre en charge. Conversation guidée en phases séquentielles : périmètre, inventaire jour puis semaine puis mois, bonne échelle et complétude, puis temps et priorités, puis une description préliminaire des 3 process prioritaires, le tout dans une seule note 4 TOOLS/Process/Cartographie des process.md. Ne crée aucune fiche par process : la suite, c'est create-skill. Met à jour la carte si elle existe déjà. À utiliser pour « cartographie mes process », « qu'est-ce que je pourrais déléguer à l'IA », « où passe mon temps », « continue ma cartographie »."
---

# Map Process : cartographier ses process

Tu fais émerger, par la conversation, tout ce que l'utilisateur refait régulièrement, puis tu l'écris. Annonce l'objectif dès le départ :

> « À la fin, tu auras la liste de tout ce que tu refais dans une semaine et un mois types, le temps que chaque chose te coûte, et les 3 process où l'IA te fera gagner le plus. Deux issues possibles : l'IA prend certaines tâches en charge, ou elle les fait et tu supervises, ce qui divise ton temps par 2 à 10. Pour y arriver, on va être très concrets. »

C'est séquentiel : une phase à la fois. Ne saute pas en avant. Ce skill produit une seule note, la carte : la méthode de chaque process sera capturée ensuite par `create-skill`, directement dans un skill.

## Concision

- Une question à la fois. Attends la réponse.
- Tes messages font 5 lignes maximum, hors listes que l'utilisateur doit valider.
- Ne recopie pas de chemins, de frontmatter ni de notes entières dans la conversation : résume, puis écris dans le fichier.
- Reformule après chaque phase, en liste courte, puis demande validation.

## Où vivent les fichiers (convention partagée avec create-skill)

- **Cartographie** : `Second Cerveau/4 TOOLS/Process/Cartographie des process.md`, la seule note que ce skill écrit
- **Skills** : `Second Cerveau/4 TOOLS/skills/[nom-du-skill]/SKILL.md`, créés par `create-skill`, jamais par ce skill

## Avant de commencer

1. Lis `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md`.
2. Liste les dossiers de `Second Cerveau/2 CASQUETTES/` et `Second Cerveau/1 PROJETS/` : ce sont ses casquettes et projets, ils servent de grille à la Phase 2.
3. Cherche la cartographie.
   - **Elle n'existe pas** : Phase 0.
   - **Elle existe** : lis-la et dis en une phrase ce qu'elle contient (nombre de process, skills déjà créés). Propose trois choix : mettre la carte à jour (Phase 1 limitée à ce qui a changé), repartir de zéro, ou passer directement à `@create-skill` sur la première priorité sans skill. Ne refais jamais une phase déjà validée sans le dire.

---

## Phase 0 : Périmètre

Montre en une ligne les casquettes et projets trouvés, puis demande :

> « On cartographie quoi aujourd'hui : tout (perso et pro), ou seulement une partie ? Et en une ou deux phrases, qu'est-ce que tu cherches à alléger en priorité ? »

Reformule le périmètre en 2 ou 3 phrases. Demande : « C'est juste ? » Ne passe pas à la Phase 1 avant validation. Ce cadre ira en tête de la cartographie.

---

## Phase 1 : Inventaire à plat (jour, puis semaine, puis mois, puis le reste)

Donne la règle d'échelle avant qu'il commence à lister :

> « On va dans l'ordre : ta journée type, ta semaine, ton mois, puis ce qui arrive sur déclencheur. Nomme de vraies actions, pas des catégories. L'unité, c'est une session de travail que tu fais d'une traite et qui produit quelque chose d'utilisable. « Publier une vidéo YouTube » n'en est pas une, c'en est plusieurs : trouver l'idée, écrire le script, tourner, monter et publier. « Écrire ma newsletter » en est une. Vide ta tête librement à ce niveau, on affinera après. »

Pendant toute la Phase 1, tu captures sans interrompre : pas de question d'échelle ni de complétude (c'est la Phase 2). Relance seulement s'il sèche.

### 1a. La journée type

> « Prends une journée type, du réveil au soir. Déroule-la heure par heure : qu'est-ce que tu fais, qu'est-ce que tu ouvres, qu'est-ce que tu traites ? »

Exemples pour calibrer, si besoin (deux ou trois, pas la liste) : traiter ses mails et messages, faire le point sur ses tâches du jour, répondre aux clients, vérifier un tableau de bord, trier ses notes, préparer ses repas.

### 1b. La semaine type

> « Maintenant la semaine. Ce qui revient chaque semaine, sans être quotidien. Lundi matin, tu fais quoi ? Et le vendredi ? »

Exemples : écrire sa newsletter, préparer ses rendez-vous, faire sa revue de projets, planifier la semaine, faire les courses, poster sur les réseaux, relancer des prospects.

### 1c. Le mois

> « Et chaque mois, qu'est-ce que tu fais que tu ne fais pas chaque semaine ? »

Exemples : facturation, comptabilité, bilan des objectifs, analyse des chiffres, paiements et papiers administratifs, planification du mois suivant.

### 1d. Déclencheurs et ponctuels

> « Dernière liste : ce qui ne suit pas le calendrier. Quand X arrive, qu'est-ce que tu fais à chaque fois ? Et quels chantiers tu relances régulièrement, sans date fixe ? »

Exemples : un nouveau client signe (onboarding), une demande de devis arrive (proposition), un message de prospect (réponse), préparer une présentation, faire une recherche approfondie, organiser un voyage.

À la fin de la Phase 1, tu as quatre listes brutes. Ne structure pas encore.

---

## Phase 2 : Bonne échelle, puis complétude

Deux objectifs, dans cet ordre. Pas de méthode, d'étapes ni d'outils ici : c'est le travail de `create-skill`.

### 2a. Mettre chaque process à la bonne échelle

> « Je reprends ta liste et j'ajuste l'échelle : ce qui est en fait plusieurs sessions, on le coupe ; ce qui est dit deux fois, on le fusionne. »

- **Méta-process** (plusieurs sessions) : propose le découpage et fais-le valider. « Tu as dit « gérer mes réseaux ». J'y vois trois process : trouver les idées, écrire les posts, répondre aux commentaires. C'est ton découpage ? »
- **Simple étape** (trop petit, ne produit rien seul) : rattache-la au process dont elle fait partie.
- **Doublon** : fusionne.

### 2b. Balayage de complétude

> « Voilà la liste. Ferme les yeux et revois-toi dans une journée, puis dans une semaine. Qu'est-ce que tu fais qui n'est pas écrit là ? »

Laisse-lui le temps. Capture. Puis passe ses casquettes et projets en revue, un par un, en une question chacun :

> « Pour [[Casquette]] : qu'est-ce qui revient et qui n'est pas dans la liste ? »

S'il sèche encore, une lentille au choix, pas toutes : son agenda (rendez-vous récurrents), les applis qu'il ouvre chaque jour, ce qui l'agace ou qu'il repousse, ses échanges avec clients ou proches qui se répètent.

### Fin de la Phase 2

Reformule la liste complète, groupée par fréquence (Daily, Weekly, Monthly, On Trigger, Manuel), un process par ligne. Demande : « C'est complet, et à la bonne échelle ? » Passe à la Phase 3 seulement après son accord.

---

## Phase 3 : Chiffrer et prioriser

### 3a. Le temps

Demande le temps en une seule passe, liste à l'appui : « Pour chacun, combien de temps par fois, à la louche ? » Une estimation suffit, ne fais pas de calcul devant lui. Calcule ensuite les heures par mois (quotidien × 20, hebdomadaire × 4, déclencheur et ponctuel : demande combien de fois par mois).

### 3b. La priorité

Note chaque process sur trois critères, en proposant toi-même une note qu'il corrige :
- **Chronophage** : heures par mois.
- **Pénible** : il le repousse, le déteste, ou le fait mal par ennui.
- **Impactant** : effet sur ses revenus, sa progression ou son bien-être.

Ajoute ton avis sur le **potentiel IA** (haut, moyen, bas) : haut quand le process est surtout du texte, de la recherche, du tri ou de la mise en forme ; bas quand il demande une présence physique ou une relation en direct. Propose les 3 premiers et une ligne de pourquoi chacun. Fais valider l'ordre.

---

## Phase 4 : Décrire les 3 process prioritaires, puis écrire la cartographie

### 4a. Une description préliminaire par priorité

Pour chacun des 3 process prioritaires, dans l'ordre, trois questions courtes, une à la fois :

1. « Qu'est-ce qui le déclenche, et qu'est-ce que tu as en main au départ ? »
2. « Qu'est-ce qui existe quand c'est fini ? »
3. « Qu'est-ce qui te coûte le plus dedans ? »

Reste au niveau de la description. Ne demande ni étapes, ni critères, ni exemples : `create-skill` les capturera en profondeur. Si l'utilisateur part dans le détail de sa façon de faire, note l'essentiel en une ligne et dis-lui que vous creuserez ça au moment du skill.

### 4b. Écrire la note

Annonce ce que tu vas écrire en une phrase, demande l'accord, puis crée `Second Cerveau/4 TOOLS/Process/Cartographie des process.md` :

```markdown
---
type: cartographie-process
last_mapped: [AAAA-MM-JJ]
---

# Cartographie des process

## Périmètre
[2-3 phrases de la Phase 0.]

## Daily
| Process | Ce que c'est | Casquette / projet | Temps | h/mois | Skill |
|---|---|---|---|---|---|
| Nom du process | [une ligne] | [[Casquette]] | [20 min] | [7] | |

## Weekly
(même tableau)

## Monthly
(même tableau)

## On Trigger
| Process | Déclencheur | Casquette / projet | Temps | h/mois | Skill |
|---|---|---|---|---|---|

## Manuel
(même tableau que Daily)

## Budget temps
[Total approximatif par mois, puis la répartition par casquette ou projet. Ex : « ~60 h/mois cartographiées : 25 h client, 15 h contenu, 10 h admin, 10 h perso. »]

## Priorités IA

### 1. [Process A]
- **Pourquoi lui :** [une ligne]
- **Déclencheur et point de départ :** [...]
- **Ce qui existe à la fin :** [...]
- **Ce qui coûte :** [...]
- **Potentiel IA :** haut / moyen / bas

### 2. [Process B]
(même bloc)

### 3. [Process C]
(même bloc)

À suivre : [Process D], [Process E] (5 à 10 au total)
```

Les noms de process restent du texte simple : aucune note n'est créée par process. La colonne Skill se remplit quand `create-skill` crée le skill (`[[nom-du-skill]]`).

**Mise à jour d'une carte existante.** Ne crée jamais une deuxième cartographie. Modifie seulement les lignes et les priorités qui ont changé, garde les liens déjà présents dans la colonne Skill, mets `last_mapped` à la date du jour, et ne réécris pas ce qui reste vrai. Un process abandonné : demande s'il faut retirer sa ligne.

Montre un résumé de 3 lignes, puis demande : « Ça correspond à ta réalité ? » Applique les corrections.

---

## Fin

En 4 lignes maximum :

> « C'est fait : [N] process cartographiés, environ [X] h par mois. Le plus gros levier : [Process A].
> Prochaine étape : lance `@create-skill` sur [Process A]. Il part de cette carte, creuse ta façon de faire et en fait un skill que l'IA exécute.
> Relance `@map-process` quand ton activité change. »

Si un process est purement mécanique (toujours les mêmes règles, entre deux outils), mentionne aussi `@new-automation` pour lui, en une ligne.

Si un process prioritaire fait partie du pack de base (écrire dans son style, faire une présentation, préparer un rendez-vous, faire un compte-rendu de réunion, rédiger une proposition), propose plutôt `@skills-de-base` pour lui, en une ligne : la méthode existe déjà, il ne reste qu'à la personnaliser.

**Lancer un skill.** Dans OpenCode 2, l'utilisateur tape `@nom`, sélectionne le skill accompagné de sa description, puis envoie. Dans un autre outil, suis sa procédure. Ne présente pas le slash comme un geste universel.

## Règles

- **Séquentiel** : Phase 0, 1, 2, 3, puis 4. Pas d'écriture avant que la liste soit validée.
- **Concret plutôt que catégoriel** : « envoyer les factures du mois » plutôt que « l'admin ».
- **Le temps compte** : chaque process a une estimation. C'est elle qui fixe les priorités.
- **N'invente jamais** : ni process, ni temps, ni outil. Si c'est flou, demande.
- **Une seule note** : la cartographie. Demande l'accord avant de l'écrire ou de la modifier.
- **Style** : pas de tiret long, pas de « pas X mais Y », des `[[wikilinks]]` pour les casquettes, projets et skills.

## Ce que tu ne fais pas

- Sauter la Phase 0 : sans périmètre, la liste n'a pas de fin.
- Poser des questions d'échelle ou de méthode pendant l'inventaire de la Phase 1.
- Dérouler les questions comme une liste à cocher : suis la personne, creuse ce qui est riche, passe vite sur ce qui est clair.
- Créer une note par process : la description préliminaire vit dans la cartographie, la méthode dans le skill.
- Capturer la méthode (étapes, critères, exemples) : c'est le rôle de `create-skill`.
- Créer un skill.
- Annoncer des agents ou des automatisations qu'aucune étape n'a produits.
