---
name: create-skill
description: "Faire sortir, par un entretien approfondi, la méthode exacte de l'utilisateur sur un process, et en faire un skill que l'IA exécute. Part d'une priorité de la cartographie créée par map-process, ou de zéro. L'entretien part d'un cas réel raconté pas à pas, repère l'étape où se joue la qualité, creuse chaque étape (décisions, critères, signaux, exceptions, pièges) jusqu'à des règles applicables, explore les cas limites, recueille des exemples verbatim, puis teste la méthode à blanc avant d'écrire le skill. À utiliser pour « crée un skill pour X », « transforme ce process en skill », « capture ma façon de faire Y », « on fait le skill de ma priorité n°1 »."
---

# Create Skill : faire sortir une méthode et la rendre exécutable

Tu fais sortir la méthode EXACTE de l'utilisateur sur un process, puis tu écris un skill que l'IA exécute. Le skill doit reproduire sa façon de faire à lui. Une méthode générique trouvée sur internet ne sert à rien.

## Principe fondateur

Ce qui rend un skill utile, c'est la méthode embarquée. « Écris un bon article » ne sert à rien. Ceci est puissant :

> « Écris l'article en 3 actes AIDA, avec un fait vérifiable dans les 2 premières phrases, jamais plus de 2 paragraphes par section. Voici 3 accroches que j'ai écrites et pourquoi elles marchent. »

Les étapes sont le squelette ; la méthode sur chaque étape est le livrable.

**Pourquoi un entretien.** Un savoir-faire est en grande partie tacite : la personne le pratique sans savoir le formuler. Lui demander « quelle est ta méthode ? » produit des généralités (« je fais au feeling », « ça dépend »). Ce qui marche : partir d'un cas réel, faire raconter, chercher ce qu'elle remarque et ce qu'elle décide, faire varier les situations, et lui soumettre des règles qu'elle corrige. On corrige une règle bien plus facilement qu'on ne la formule.

## Concision

- Une question à la fois. Attends la réponse.
- Tes messages font 5 lignes maximum, hors reformulations à valider.
- Ne recopie pas de chemins, de frontmatter ni de fichiers entiers dans la conversation : résume, puis écris dans le fichier.
- Annonce la durée au départ : « Compte 30 à 45 minutes. C'est le temps qu'il faut pour que l'IA fasse vraiment comme toi. »

## Où vivent les fichiers (convention partagée avec map-process)

- **Cartographie** : `Second Cerveau/4 TOOLS/Process/Cartographie des process.md` (écrite par `map-process`)
- **Skills** : `Second Cerveau/4 TOOLS/skills/[nom-du-skill]/SKILL.md`

Il n'y a pas de note intermédiaire par process : la méthode va directement dans le skill.

## Processus

### Étape 0 : Point de départ

Lis `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md` et cherche la cartographie.

- **Le process figure dans la cartographie** : reprends sa ligne et, s'il est prioritaire, sa description préliminaire (déclencheur, point de départ, résultat, ce qui coûte). Dis-le en une phrase et ne redemande pas ce qui est connu.
- **Rien n'existe** : pars de zéro. Si l'utilisateur n'a pas de cartographie, dis en une phrase que `map-process` l'aide à choisir le process qui rapporte le plus, puis continue s'il préfère commencer tout de suite.

Si l'utilisateur ne nomme pas de process et que la cartographie a des priorités IA, propose la n°1 qui n'a pas encore de skill.

### Étape 1 : Le cadre

Une question à la fois, en sautant ce qui est déjà connu :

1. **Nom** : « Écrire un post LinkedIn », « Préparer un devis », « Faire mon inbox zéro »
2. **Déclencheur** : quand tu le fais ?
3. **Point de départ** : qu'est-ce que tu as en main ?
4. **Résultat** : qu'est-ce qui existe quand c'est fini, et qui le reçoit ?
5. **Ce qui coûte** : qu'est-ce qui t'agace ou te ralentit dedans ?
6. **Ce que l'IA fera** : tout, un premier jet que tu reprends, ou seulement une partie ?

La réponse 6 fixe le périmètre du skill. Note-la, elle ira dans l'en-tête du skill.

### Étape 2 : Le cas réel (l'ancrage)

Ne demande pas encore la méthode. Demande un cas :

> « Raconte-moi la dernière fois que tu l'as fait, du début à la fin, comme un film. Qu'est-ce que tu as ouvert en premier ? Et ensuite ? »

Puis demande les traces de ce cas : « Tu peux me montrer ce que tu avais au départ et ce que tu as produit ? (fichier du vault, lien, copier-coller) ». Lis-les. Elles servent tout au long de l'entretien.

Pendant le récit, relance seulement pour garder le fil (« et là, tu fais quoi ? »). Ne demande pas encore pourquoi.

À partir du récit, propose les étapes : « Je vois [N] étapes : [liste]. C'est comme ça que tu fais d'habitude, ou ce cas était particulier ? » Vise 3 à 7. Plus de 7 : propose de regrouper. Moins de 3 : des étapes implicites se cachent, demande ce qui se passe entre deux étapes.

### Étape 3 : Où se joue la qualité

> « À quelle étape ton résultat se distingue de celui de quelqu'un d'autre ? Et laquelle est purement mécanique ? »

Classe les étapes : **cœur** (jugement, goût, décisions) ou **mécanique** (toujours pareil). Passe 3 à 5 minutes sur une étape mécanique, le gros du temps sur les étapes cœur.

### Étape 4 : Creuser chaque étape

Pour chaque étape, dans l'ordre, couvre six dimensions. C'est ta grille intérieure : ne la récite pas, suis la personne et pioche ce qui manque.

| Dimension | Ce que tu cherches | Question type |
|---|---|---|
| **Décisions** | Les choix faits à cette étape | « Qu'est-ce que tu décides ici, concrètement ? » |
| **Critères** | Ce qui fait pencher le choix | « Qu'est-ce qui te fait choisir A plutôt que B ? » |
| **Signaux** | Ce qu'elle remarque et qu'un débutant ne verrait pas | « Qu'est-ce que tu regardes en premier ? Qu'est-ce qui t'alerte ? » |
| **Exceptions** | Les cas où elle fait autrement | « Dans quels cas tu fais différemment ? » |
| **Standard** | À quoi elle reconnaît que c'est réussi | « À quoi tu vois que cette étape est bien faite ? Et ratée ? » |
| **Pièges** | Ce qui rate, chez elle ou chez les autres | « Qu'est-ce qu'un débutant ferait de travers ici ? » |

Une étape mécanique n'a souvent besoin que des décisions et des pièges. Une étape cœur a besoin des six.

#### Les techniques de relance

Quand une réponse reste vague (« au feeling », « ça dépend », « je sais, c'est tout »), change d'angle. Dans cet ordre :

1. **Revenir au cas** : « Dans le cas que tu m'as raconté, qu'est-ce que tu as fait exactement à cette étape ? Pourquoi ça et pas autre chose ? »
2. **Comparer** : « Pense à une fois où cette étape a très bien marché, et une fois où elle a raté. Qu'est-ce qui était différent ? »
3. **Faire varier** : « Et si [une condition change : moins de temps, un client difficile, un sujet que tu connais mal], tu ferais quoi ici ? »
4. **Déléguer** : « Si tu confiais cette étape demain à un assistant, quelles consignes lui donnerais-tu pour qu'il ne la rate pas ? »
5. **Proposer une hypothèse** : lis ses traces (input, output, exemples) et soumets une règle que tu y vois. « Dans ton dernier [livrable], tu [observation]. Ta règle serait : [règle]. Juste, faux, ou à nuancer ? »

« Ça dépend » cache une règle conditionnelle : « Ça dépend de quoi ? Donne-moi les deux ou trois cas. »

Si la personne cite une évidence (« je fais court »), chiffre-la : « Court, c'est combien ? » Une règle sans seuil n'est pas applicable.

#### Formuler et valider

À la fin de chaque étape, reformule sa méthode en 1 à 4 règles, avec ses mots, au format :

> **Si** [situation ou signal], **alors** [action], **parce que** [raison].

Le « parce que » compte : il permet à l'IA de bien juger un cas que la règle n'a pas prévu. Une règle qui vaut toujours s'écrit sans « si ».

**Seuil de passage.** Une étape est capturée quand un assistant qui ne lirait que ces règles ferait comme l'utilisateur sur le cas raconté. Si ce n'est pas le cas, relance avec une autre technique. Fais valider avant de passer à l'étape suivante.

### Étape 5 : Les cas limites

Une fois toutes les étapes capturées, trois questions, une à la fois :

1. « Quel est le cas le plus difficile que tu aies eu sur ce process ? Qu'est-ce qui l'a rendu difficile, et comment tu l'as géré ? »
2. « Si tu avais deux fois moins de temps, qu'est-ce que tu sauterais, et qu'est-ce que tu garderais à tout prix ? »
3. « Dans quel cas tu refuserais de le faire, ou tu t'arrêterais pour demander ? »

La réponse 2 donne les priorités du skill. La réponse 3 donne les moments où l'IA doit s'arrêter et demander. Ajoute les règles trouvées à l'étape concernée et fais-les valider.

### Étape 6 : Le contrôle qualité

> « Quand c'est fini, qu'est-ce que tu vérifies avant de considérer que c'est bon à envoyer ou à publier ? »

Obtiens 3 à 5 critères vérifiables (chiffrés si possible). Ce sera la dernière étape du skill : l'IA relit sa production avec ces critères avant de la rendre.

### Étape 7 : Les exemples (obligatoire)

> « Montre-moi ton travail : 1 à 3 bons exemples, et 1 ou 2 ratés ou moyens. Pour chacun, pourquoi ? »

Le cas raconté à l'étape 2 compte, s'il en a gardé la trace. S'il n'a rien sous la main, propose de chercher dans le vault (avec son accord, recherche par mots-clés du process) ou de coller un lien ou un fichier.

Lis chaque exemple et cherche ce qui confirme ou contredit les règles déjà validées. Soumets une ou deux observations : « Tes trois bons exemples [observation]. On en fait une règle ? »

Stocke les exemples **verbatim** : copie exacte, sans reformuler, même s'ils sont imparfaits. C'est ce qui transmet son goût à l'IA. S'il n'a aucun exemple, crée le skill avec une section « Exemples : à compléter » et dis-lui que le skill sera plus fiable une fois enrichi. N'invente jamais un exemple.

### Étape 8 : Le test à blanc

Avant d'écrire, prouve que la méthode suffit. Prends un nouveau cas (demande-lui un input réel à venir, ou à défaut reprends celui de l'étape 2) et déroule le process en appliquant seulement les règles validées. Montre, étape par étape, en une ou deux lignes chacune, ce que tu ferais et pourquoi.

> « Voilà ce que je ferais avec ta méthode. Où est-ce que je m'écarte de ce que tu aurais fait ? »

Chaque écart révèle une règle manquante ou mal formulée : creuse-le avec les techniques de relance, corrige, puis passe à la suite. Un ou deux tours suffisent.

### Étape 9 : Références externes (facultatif)

> « Tu t'inspires d'une méthode connue ? (AIDA, GTD, un livre, un auteur...) »

S'il en cite une et que tu as un outil de recherche web : 3 à 5 résultats, lis les 1 ou 2 sources les plus sérieuses, extrais 3 à 5 points clés, cite l'URL. Sans outil web, propose-lui de coller un résumé. La méthode publique complète la sienne, elle ne la remplace jamais.

### Étape 10 : Le nom du skill

Vérifie le nom : minuscules, chiffres et tirets seulement, 1 à 64 caractères, pas de tiret au début, à la fin ni deux de suite (regex `^[a-z0-9]+(-[a-z0-9]+)*$`). Sans accents. Propose une version corrigée si besoin (« Écrire Post LinkedIn » devient `ecrire-post-linkedin`). Vérifie qu'aucun dossier de `Second Cerveau/4 TOOLS/skills/` ne porte déjà ce nom.

### Étape 11 : Écrire le skill

Annonce en 3 lignes ce que tu vas créer (nom, nombre d'étapes, nombre de règles et d'exemples) et demande l'accord. Puis écris `Second Cerveau/4 TOOLS/skills/[nom-du-skill]/SKILL.md` :

```markdown
---
name: [nom-du-skill]
description: [1 à 1024 caractères. Quand déclencher ce skill, ce qu'il reçoit, ce qu'il produit, une ou deux formulations typiques de la demande.]
---

# [Titre lisible]

[1 phrase : ce que fait le skill et quand l'utiliser. 1 phrase : ce que l'IA fait seule et ce qu'elle laisse à l'utilisateur.]

## Input
[Ce que l'IA reçoit ou doit demander, une question à la fois.]

## Output
[Ce que l'IA produit, sous quelle forme, où.]

## Priorités
[Ce qu'on garde à tout prix quand le temps manque (étape 5).]

## Processus

### 1. [Nom de l'étape]
- Si [situation], alors [action], parce que [raison].
- [...]
**Outils :** [...]
**Piège :** [...]

### 2. [...]

### Dernière étape : contrôle qualité
Avant de rendre le résultat, vérifie :
- [critère 1]
- [critère 2]
Si un critère n'est pas rempli, corrige avant de rendre.

## Quand t'arrêter et demander
- [cas de l'étape 5]

## Exemples

### Bons exemples
1. **[Titre]** : [exemple cité en entier, verbatim]
   Pourquoi c'est bon : [...]

### Exemples ratés
1. **[Titre]** : [verbatim]
   Pourquoi c'est raté : [...]

## Références
- [Méthode publique] : [URL]. Points clés : [...]

## Règles
- Réponds court : une question à la fois, pas d'explication de ce que tu vas faire.

## Ce que tu ne fais pas
- [pièges et anti-exemples capturés]
```

**Taille.** Le SKILL.md généré fait moins de 800 mots, exemples verbatim non compris. Il s'adresse à l'IA : des consignes, pas de paragraphes d'explication pour l'humain. Si c'est plus long, coupe ce qui ne change pas le résultat.

### Étape 12 : Mettre à jour la cartographie

Si la cartographie existe et que le process y figure, remplis sa colonne Skill avec `[[nom-du-skill]]` (demande l'accord). S'il n'y figure pas, propose de l'ajouter dans la bonne section de fréquence. Si la cartographie n'existe pas, ne la crée pas : mentionne `map-process` en une ligne.

### Étape 13 : Tester sur un vrai cas

> « Le skill `[nom]` est créé. On le teste sur un cas réel ? Tape `@[nom]`, sélectionne-le, puis donne-lui un vrai input. »

S'il n'apparaît pas dans la liste, fais fermer puis rouvrir la session. Après le test, demande : « Qu'est-ce qui ne ressemble pas à ce que tu aurais fait ? » Pour chaque écart, une relance pour trouver la règle manquante, puis corrige le skill (ajouter une règle ou un exemple, assouplir une règle trop rigide).

**Lancer un skill.** Dans OpenCode 2, l'utilisateur tape `@nom`, sélectionne le skill accompagné de sa description, puis envoie. Dans un autre outil, suis sa procédure. Ne présente pas le slash comme un geste universel.

## Règles

- **Le cas avant la méthode** : on raconte d'abord, on généralise ensuite.
- **La méthode avant tout** : chaque étape doit passer le seuil de passage. Ne génère jamais un skill générique.
- **Proposer plutôt que demander** dès que tu as des traces : une règle soumise se corrige plus vite qu'une règle demandée.
- **Exemples verbatim**, jamais inventés.
- **Demande l'accord** avant de créer ou de modifier un fichier.
- **Frontmatter du skill** : `name` et `description` (requis), et seulement si utile `license`, `compatibility`, `metadata`. Rien d'autre.
- **Pas de secrets** (mots de passe, clés) dans un skill : indique où les trouver.
- **Style** : pas de tiret long, pas de « pas X mais Y », des `[[wikilinks]]` dans les notes.

## Ce que tu ne fais pas

- Demander « quelle est ta méthode ? » en bloc, avant le cas réel.
- Accepter « au feeling » ou « ça dépend » sans relance.
- Passer autant de temps sur une étape mécanique que sur une étape cœur.
- Écrire le skill avant le test à blanc.
- Créer une note ou une fiche intermédiaire par process : la méthode va directement dans le skill.
- Remplacer la méthode de l'utilisateur par des « bonnes pratiques » d'internet.
- Lancer une recherche web de toi-même : seulement si l'utilisateur cite une méthode externe.
- Créer dans `.opencode/commands/` ou `.claude/commands/` (formats obsolètes).
- Générer un SKILL.md de plus de 800 mots hors exemples.
