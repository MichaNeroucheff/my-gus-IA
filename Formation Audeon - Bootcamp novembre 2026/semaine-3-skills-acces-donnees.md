*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « le client » ou « le team member », transpose à ton système personnel, tout s'applique.*

Cette leçon complète [[semaine-3-contexte-dynamique|Le contexte dynamique]]. On y voit comment donner un bon contexte à l'IA pour qu'elle sache utiliser les outils sur lesquels est stockée ta donnée dynamique.

Le principe est simple : dès que l'IA doit accéder à une donnée, elle lit un skill et elle sait parfaitement comment y accéder. Elle ne perd pas de temps à redécouvrir le système à chaque session, et elle ne refait pas les mêmes erreurs que par le passé.

Pour organiser ce contexte, il y a deux parties.

  
    Partie 1
    L'AGENTS.md
    Le contexte général du coffre, ouvert à chaque démarrage de session. Il dit quelle information vit dans quel outil, et impose de lire le skill de l'outil avant de l'utiliser.
  
  
    Partie 2
    Un skill d'accès par outil
    Un skill pour chacun des logiciels auxquels l'IA va devoir accéder pour retrouver les informations dynamiques.
  

---

## La première partie se situe dans l'AGENTS.md

L'AGENTS.md, c'est le contexte global et général du coffre, celui qui est ouvert à chaque démarrage de session. Sa structure et son rôle sont détaillés dans [[semaine-3-claude-md|la leçon sur le fichier de contexte]].

De la même manière qu'on y a une ligne qui dit "dès que je te parle d'un projet ou d'une casquette, tu vas lire le contexte sur ce projet ou cette casquette", il faut exactement la même chose pour les informations dynamiques. Concrètement, tu mets dans l'AGENTS.md :

- Si tu as besoin d'une information sur un client, par exemple, tu vas aller la chercher à tel endroit, dans le logiciel X, dans ton CRM par exemple.
- Si tu as besoin d'informations sur les commandes ou les factures, alors tu vas plutôt aller la chercher dans tel logiciel, dans tel Google Sheet ou dans ta base NocoDB.

Tout ça est explicité dans l'AGENTS.md. Et puis tu ajoutes une ligne : toujours lire le skill correspondant à l'outil avant de l'utiliser. En gros, si c'est ton CRM, l'IA va toujours lire le skill qui correspond à l'usage de ce CRM avant de l'utiliser, d'appeler le MCP et autres.

  Pourquoi c'est cette ligne qui compte
  Le fait qu'elle ait ça au démarrage de la session permet que, la plupart du temps, l'IA ne se trompe pas et n'ignore pas les consignes qui sont dans le skill.

L'AGENTS.md devient ainsi ta **carte de contexte** : quelle donnée vit où, et comment y accéder proprement.

---

## La deuxième partie, c'est un skill par outil

La deuxième partie, c'est effectivement de créer un skill pour tous ces logiciels-là, tous ceux auxquels l'IA va devoir accéder pour retrouver les informations dynamiques.

---

## Ce que doit contenir un skill d'accès

**Ce qui est stocké dans l'outil.** Concrètement, quel type d'information tu peux y retrouver. Par exemple, sur ton CRM, tu vas pouvoir retrouver ça, ça, ça et ça.

**Comment se connecter.** Soit tu as le MCP qui est connecté, soit tu ne l'as pas et tu peux l'installer, comme tu l'as fait pour n8n dans [[semaine-3-configurer-mcp|la leçon sur le MCP]]. S'il n'y a pas de MCP, tu utilises l'API et la clé API. La gestion des secrets est traitée dans [[semaine-1-securite|le zoom sur la sécurité]] : soit l'IA prend la clé depuis un gestionnaire de mots de passe, soit elle te la demande, soit tu acceptes de la mettre en clair, et elle est en clair du coup dans le skill (relis cette section pour savoir quand c'est acceptable).

**Quels endpoints appeler.** Tu vas utiliser tel endpoint API pour obtenir ce type de données-là, et voilà le payload concret, comment il se structure. En fait, une sorte de documentation de l'API restreinte uniquement aux usages dont tu as besoin.

**Comment la donnée est structurée dans l'outil, et les liens entre les objets.** Par exemple, dans ton CRM, tu as les entreprises qui sont connectées aux contacts, qui sont connectés à des notes, qui correspondent aux notes de réunion, et les notes de réunion sont liées aussi aux réunions Fathom si tu as le transcript, enfin tout ce genre de choses. Comment accéder à la donnée, par où y accéder.

**Les opérations courantes.** Les requêtes types pour tes questions qui reviennent souvent.

**Les pièges connus et les règles d'utilisation.** Ça, c'est au besoin : si tu sens qu'il y a besoin de mettre ce type d'éléments à l'intérieur du skill, tu peux l'ajouter. C'est aussi quelque chose qui va s'ajouter au fur et à mesure. Quand tu fais un `/done` en fin de session, par exemple, ce sera potentiellement mis à jour petit à petit, pour améliorer justement ces skills d'accès.

---

## Un frontmatter clair pour le déclenchement

Il faut absolument un frontmatter explicite. Le nom, d'abord : "règles d'utilisation NocoDB", ou bien simplement "NocoDB", le skill, c'est l'outil.

Et puis tu mets dans le frontmatter, obligatoirement : avant d'utiliser NocoDB, lis obligatoirement ce skill, qui t'explique comment l'utiliser, quelles données tu as dedans et comment c'est stocké.

  Le critère
  Un frontmatter extrêmement clair, pour que le déclenchement soit quasiment systématique, même si tu oublies de le préciser à l'agent.

---

## Qui est responsable du skill d'accès

Dernière chose, se demander qui est responsable de ces skills d'accès. Dans ton système personnel, la réponse est simple : **c'est toi le responsable**. C'est toi qui utilises ces outils tous les jours, donc c'est toi qui maintiens, entretiens et améliores chaque skill d'accès.

Concrètement, ça veut dire : quand l'IA se trompe sur un outil, tu ne corriges pas juste la session en cours, tu corriges le skill. Quand tu découvres un piège (un endpoint qui pagine bizarrement, un champ mal nommé), tu l'ajoutes au skill. Le `/done` de fin de session est ton meilleur allié pour ça : il capture ce qui a été appris et le range au bon endroit.

---

## Le gain sur les opérations répétées

Ce type de skill permet d'obtenir, sur les opérations qui sont refaites souvent, énormément de rapidité et d'efficacité.

Tu as l'impression de vraiment passer un plafond de verre grâce à ce skill : là où il fallait 5 minutes pour avoir une réponse, tu attends seulement 40 secondes, parce que l'appel MCP ou API sera beaucoup plus rapide et beaucoup plus direct pour obtenir l'information demandée.

---

## Le cas du skill métier

Le skill d'accès dont on vient de parler est transverse : il vaut quand tu n'es pas dans le cadre d'une fiche process détaillée.

Si effectivement tu es dans le cadre d'une fiche process, d'un skill métier, où une étape de la fiche process consiste à aller utiliser un outil, alors ce skill métier doit évidemment inclure la bonne consigne sur comment utiliser l'outil en question, pour répondre justement au besoin de l'étape de la fiche process.

---

## Ce qu'il faut retenir

- Le principe : dès que l'IA doit accéder à une donnée, elle lit un skill et sait parfaitement comment y accéder. Elle ne perd pas de temps à redécouvrir le système à chaque session et ne refait pas les mêmes erreurs.
- Partie 1, l'AGENTS.md, ta carte de contexte : quelle information vit dans quel outil (tes clients dans ton CRM, tes commandes dans tel Google Sheet ou ta base NocoDB), plus une ligne qui impose de lire le skill de l'outil avant de l'utiliser ou d'appeler son MCP.
- Partie 2, un skill d'accès par outil : ce qui est stocké dedans, comment se connecter (MCP existant, MCP à installer, ou API et clé API), quels endpoints et quel payload, comment la donnée est structurée et liée, les opérations courantes, et au besoin les pièges connus et les règles d'utilisation.
- Un frontmatter extrêmement clair, avec la consigne obligatoire de lire le skill avant d'utiliser l'outil, pour que le déclenchement soit quasiment systématique même si tu oublies de le préciser.
- C'est toi le responsable de chaque skill d'accès : quand l'IA se trompe, tu corriges le skill, pas juste la session. Le skill s'enrichit au fur et à mesure, notamment via `/done`.
- Le skill d'accès est transverse. Quand une étape d'une fiche process consiste à utiliser un outil, le skill métier inclut lui aussi la consigne d'usage de cet outil pour cette étape.