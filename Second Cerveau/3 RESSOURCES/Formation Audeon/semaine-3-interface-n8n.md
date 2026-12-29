*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « le client » ou « le team member », transpose à ton système personnel, tout s'applique.*

Cette leçon montre toute l'interface de n8n : comment ça fonctionne, comment créer des workflows, comment les nommer, comment gérer des workflows qui sont en prod en voyant les erreurs et les exécutions passées. La leçon suivante montrera comment créer un workflow, son architecture et des exemples. Ici, on se concentre vraiment sur l'interface du logiciel.

---

## Qui produit n8n, et pour qui

Avant de parler du logiciel, il faut parler des gens qui le produisent.

n8n, sur le site officiel n8n.io, c'est un système d'automatisation qui existe depuis quelques années, avant que l'IA existe, et qui a toujours été pensé de manière assez technique, fait pour les développeurs. Il est un peu moins bien poli que Zapier, par exemple, un concurrent qui permet vraiment juste d'avoir des blocs déjà prédéfinis pour faire des actions déjà prédéfinies, en langage naturel.

n8n est un peu plus complexe. On peut vraiment voir les payloads, le JSON, le code, tout ce qui se passe, tout ce qui se trame à l'intérieur. Et surtout, on peut copier-coller du code pour ajouter ou enlever des workflows. C'est donc un système d'automatisation grand public, certes, qui se veut pour les développeurs, et qui donne beaucoup plus de puissance aussi bien sur la création que sur la prod. Pour nous, c'est exactement ce qu'il faut : c'est cette transparence qui permet à ton IA de créer et de réparer tes workflows.

---

## Le tournant des agents IA, et LangChain dessous

Ils ont vraiment pris le tournant des agents IA, dans le sens où ils ont tout leur marketing dessus : "agents and workflows, you can see and control". Ils sont vraiment sur ce segment, et c'est globalement là que se jouent les milliards du marché des agents IA.

Ils sont basés sur un framework, et c'est important de le savoir : LangChain. LangChain, c'est le framework qui permet de développer des agents IA correctement. Tous les agents IA qu'eux proposent, ce sont des blocs qui, derrière, font du code LangChain. C'est vraiment le standard du marché pour les agents, en tout cas ceux qui n'ont pas des boucles agentiques trop fortes comme celles des agents de code. Ils se reposent dessus, donc tout ce qui est fait est du solide.

Tu peux du coup combiner des agents dans des automatisations. Franchement, c'est extrêmement pertinent d'utiliser ce logiciel dès que tu veux automatiser quelque chose pour toi, voire même avoir une petite application, par exemple le parsing de comptes, ce genre de chose. Dès que tu peux éviter de faire du code et faire un workflow n8n, ce sera quasiment tout le temps rentable. Une activité entière peut tourner simplement avec un n8n et une base de données dynamique : les deux combinés, tu es déjà très bien comme ça.

---

## Prendre n8n : compte cloud ou auto-hébergement

Tu as deux façons d'avoir n8n, et elles correspondent exactement aux deux tracks de la semaine :

  
    Track A : le compte cloud n8n.io
    Tu vas sur n8n.io, Get Started, et tu crées un compte. Essai gratuit de 14 jours, puis abonnement. Zéro installation, zéro maintenance. C'est la voie recommandée si tu es en track A.
  
  
    Track B : auto-hébergé sur ton serveur
    n8n est open source : tu peux l'héberger sur ton VPS (c'est déjà fait si tu as suivi la leçon serveur, il t'attend sur automate.ton-domaine.com), voire sur un vieil ordinateur à la maison. Ça ne te coûte que le prix du serveur.
  

C'est aussi cette liberté d'hébergement qui explique la très grosse communauté autour de n8n. Et tout ce qui suit dans cette leçon est identique dans les deux cas : même interface, mêmes workflows.

---

## Les templates de la communauté

Un élément intéressant de n8n, c'est la partie communauté, qui te permet d'avoir énormément de templates. Ce sont des workflows qui ont déjà été conçus par d'autres personnes, et que tu pourras simplement copier-coller pour ton cas à toi.

Par exemple, un workflow de suivi de bugs : dès qu'il y a une soumission, ça regarde ce qui se passe et ça envoie des notifications, soit c'est résolu, soit ça ne l'est pas. Ce type de workflows est déjà conçu par d'autres personnes, et les IA comme Claude sont super efficaces pour créer des workflows à partir de là.

Ce que je te recommande de faire à ce stade : soit tu as déjà une instance n8n installée sur ton serveur (track B), et tu profites de cette leçon pour explorer l'interface avec moi, soit tu te crées un compte depuis Get Started avec les 14 jours gratuits (track A), comme ça tu pourras commencer à jouer avec.

---

## L'écran Overview : la liste des workflows

Quand tu arrives sur n8n, tu tombes directement sur cet écran qui s'appelle l'écran Overview. Tu y vois tous les workflows disponibles.

Juste en dessous, tu as Personal : uniquement les workflows que toi-même as créés. Personal, c'est concrètement une vue filtrée de l'Overview globale.

Tu peux filtrer encore plus.

| Contrôle | Ce qu'il fait |
|---|---|
| Sorting | Réordonne la liste des workflows |
| Filtre | Restreint par tag, par exemple pour n'avoir que les automatisations d'un tag donné, ou par statut, par exemple uniquement celles qui sont actuellement en prod, publiées |
| Recherche | Retrouve un workflow par une recherche spécifique |

Tu as donc les workflows, et tu as aussi d'autres onglets à côté de celui-là.

---

## Credentials : tous les accès donnés à n8n

L'onglet Credentials te permet de voir tous les accès qui auraient été donnés directement à n8n. On peut voir tous les comptes qui sont connectés à cet endroit.

C'est là que tu peux aussi créer des credentials. Par exemple, si je veux ajouter une intégration avec Gmail, je peux ajouter ici une authentification Gmail, que je pourrai ensuite utiliser dans mes automatisations.

---

## Executions : ce qui s'est passé en prod

Tu as ensuite l'onglet Executions. Ce sont toutes les exécutions en production qui sont passées.

| Colonne | Ce que tu lis |
|---|---|
| Workflow | Le workflow concerné par l'exécution |
| Statut | L'état de l'exécution, running ou succeeded |
| Running time | Le temps d'exécution |
| Started | La date de démarrage |

Quand tu cliques dessus, tu es dirigé directement vers le workflow en question, dans l'état de l'exécution du workflow : tu vois l'exécution dont il s'agit. Et quand tu ouvres les différents éléments, tu peux voir ce qui s'est passé bloc par bloc. Sur un schedule trigger, par exemple : voilà ce qui s'est passé, voilà les données qui ont transité pendant l'exécution.

C'est donc parfait pour auditer des exécutions, c'est ce dont on parlait dans la leçon [[semaine-3-pourquoi-automatiser|Pourquoi et quand automatiser]]. C'est extrêmement bon, parce qu'on peut voir ce qui s'est passé en prod précédemment, de manière visuelle.

---

## Data tables : une mini base de données interne

Une partie qui pourrait être intéressante pour toi sur cette interface, c'est la partie Data tables. Ici, tu peux créer une sorte de mini base de données qui pourra stocker des éléments.

Par exemple, si tu veux avoir une automatisation qui requiert de stocker des éléments, comme toutes les personnes qui t'ont contacté et leur numéro de téléphone, tu pourrais créer une base de données directement à l'intérieur de n8n, pour ne pas avoir à la brancher sur une base de données externe comme NocoDB ou autre.

---

## Nommer un workflow, du plus grand au plus petit

Passons maintenant à la création de workflow. Avant de créer, il faut s'intéresser au naming.

Quand on crée un nouveau workflow, on se retrouve sur cette interface avec Editor, Executions, Evaluations, dont on parle juste après. La première étape quand on crée un workflow, pour moi, c'est de le nommer, et je le nomme toujours du plus grand au plus petit.

| Ordre | Ce qu'on écrit | Dans l'exemple |
|---|---|---|
| 1 | Le projet ou l'activité auquel le workflow se réfère | Le nom du projet |
| 2 | Le domaine concerné | Comptabilité |
| 3 | Ce que le workflow fait concrètement | Facture de WhatsApp à Comptalib |

Voilà, comme ça, c'est un bon nom. Et ça te permettra, quand tu cherches des workflows, de faire une recherche par nom et d'avoir trois portes d'entrée différentes vers le workflow que tu cherches.

Une fois qu'il est nommé, tu peux aussi ajouter des tags si tu le souhaites, en fonction de tes domaines : compta, contenu, veille, admin. Quand tes workflows se multiplient, ces tags deviennent ta carte.

---

## Les trois onglets d'un workflow

| Onglet | Ce que tu y fais |
|---|---|
| Editor | Le canvas, l'endroit principal où tu vas créer et améliorer tes automatisations |
| Executions | Voir toutes les exécutions en prod qui se sont passées pour ce workflow, ouvrir un bloc et comprendre quelles étaient les données en entrée et en sortie |
| Evaluations | Tester le workflow à partir de plusieurs inputs |

Sur Evaluations, honnêtement, je ne l'ai jamais utilisé. Ça permet d'évaluer si ça marche ou pas : si tu as une data table ou un Google Sheet qui peut te donner des données d'exécution, tu peux tester d'exécuter un workflow sur, par exemple, les 20 lignes de ton Google Sheet, et voir si l'automatisation marche bien ou pas. C'est donc fait pour évaluer des automatisations avec des données réelles. Ça peut être pas mal, honnêtement c'est très overkill pour la plupart d'entre nous.

---

## Le canvas : des blocs et des connexions

Passons maintenant à la partie Editor, comment elle fonctionne et les informations principales pour naviguer dedans. Sachant qu'on laisse la création de workflow et l'architecture des workflows à [[semaine-3-architecture-automatisation|la leçon suivante]].

Concrètement, cette partie Editor, c'est avant tout un canvas. Un canvas dans lequel tu peux librement déplacer des blocs, puis connecter les blocs entre eux via ces petits points qui relient les différentes étapes d'un workflow.

Au niveau des étapes, il y a trois grands types de blocs.

| Type de bloc | Ce qu'il fait |
|---|---|
| Trigger | Le déclencheur, il va lancer les actions |
| Bloc concret | Il va sur des outils, il fait les actions, il exécute du code |
| Bloc logique | Il permet de trier des éléments, de filtrer différentes choses, de la logique |

Ensuite, tu connectes ces blocs. Par exemple, je peux dire que si cette condition est remplie, du fait qu'il y a quelque chose à l'intérieur de cet output, la branche vraie part par ici, et la branche fausse part autre part : elle part par exemple dans un agent IA qui écrit un message pour dire "attention, tu n'as pas rempli correctement".

---

## À l'intérieur d'un bloc : paramètres, input, output

J'ouvre par exemple un bloc, et je vois qu'ici je peux le configurer.

Au centre, on a les paramètres, avec les Settings, qui sont en fait des choses que tu ne vas quasiment jamais utiliser, et les paramètres du bloc en question. Ici par exemple, sur un bloc Telegram : à quel bot Telegram je vais envoyer, quel type de chose je veux faire, est-ce que c'est un chat, un message ou autre, quelle est l'opération par rapport à cette ressource, et quel est le texte que je vais envoyer par message.

Une fois que j'ai réglé les paramètres du bloc que j'utilise, je vois ici l'input, donc le contenu qui va rentrer à l'intérieur du bloc actuel, et ensuite l'output, donc ce qui va sortir de ce bloc-là. Tester, c'est voir ce qui nous revient du bloc du fait qu'il a été exécuté.

---

## Épingler des données et exécuter le step

Si j'ai des données d'input disponibles, je peux cliquer sur Execute step pour voir ce que donne l'output.

Par exemple, j'ai des données qui sont pinnées : j'avais mis des données que j'ai épinglées. Du coup j'ai mes données d'entrée, et je peux faire Execute step pour voir s'il y a effectivement des choses qui sortent. Dans la démo, il y a trois items, trois personnes qui ont un coaching aujourd'hui.

---

## Lire une sortie : schema, table ou JSON

L'output d'un bloc, je peux le visionner sous trois formats différents.

| Format | Ce que tu vois |
|---|---|
| Schema | Les différentes parties de la donnée |
| Table | La donnée sous forme de tables |
| JSON | Le contenu brut, comme dans un langage de programmation |

Ensuite, dans le bloc suivant, le If, je peux voir les différentes parties sous schema, table ou JSON. Cette fois ce sont les données d'input, et je peux voir l'output final. Avec ces données d'input, si j'exécute le step, je vois que l'output dit effectivement que c'est vrai, et donc que les données sont transmises à la branche vraie.

C'est comme ça qu'on construit chaque bloc : input, output, paramètres. Et à partir de là, on construit l'automatisation dans les tests, en pinnant des données d'input pour exécuter des steps en test et voir ce qui sort en output. C'est super intéressant de travailler comme ça avec n8n, et c'est aussi ce qui le rend intuitif pour construire des workflows, même si la plupart du temps, honnêtement, c'est l'IA qui va s'occuper de tout ça.

---

## Les sticky notes : ta documentation sur le canvas

Une dernière chose sur cette interface : la sticky note. Quand tu mets une note, ça te permet de poser une sorte de post-it qui peut décrire ce que fait une action.

C'est ta documentation à toi : le toi de dans six mois, qui rouvrira ce workflow parce qu'il est cassé, te remerciera d'avoir posé des sticky notes claires à chaque étape.

Dans la leçon suivante, on verra comment on crée un workflow et toutes les bonnes pratiques.

---

## Ce qu'il faut retenir

- n8n est un système d'automatisation pensé de manière technique : tu vois les payloads, le JSON, le code, et tu peux copier-coller du code pour ajouter ou enlever des workflows. Leurs blocs agents font du code LangChain derrière, le standard du marché.
- Deux façons de l'avoir : un compte cloud sur n8n.io avec l'essai 14 jours (track A, recommandé si tu es sans serveur), ou auto-hébergé sur ton serveur (track B). Même interface, mêmes workflows dans les deux cas.
- L'écran Overview liste les workflows, avec Personal comme vue filtrée, un sorting, un filtre par tag et par statut, et une recherche. À côté : Credentials pour tous les accès connectés, Executions pour toutes les exécutions en prod, Data tables pour une mini base de données interne.
- Un workflow se nomme du plus grand au plus petit : le projet ou l'activité, le domaine, ce qu'il fait concrètement. Ça donne trois portes d'entrée pour le retrouver. Les tags s'ajoutent par domaine.
- Un workflow a trois onglets : Editor, le canvas où tu crées et améliores, Executions, les exécutions passées de ce workflow, et Evaluations, pour tester sur plusieurs inputs, très overkill pour la plupart d'entre nous.
- Chaque bloc se lit en trois zones : l'input à gauche, les paramètres au centre, l'output à droite. Tu épingles des données d'input, tu lances Execute step, et tu lis la sortie en schema, table ou JSON. Les sticky notes portent la documentation du canvas.