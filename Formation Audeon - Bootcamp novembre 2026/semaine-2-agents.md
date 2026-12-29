Ces derniers temps, tout le monde parle d'agents. Toutes les boîtes qui vous vendaient des chats IA vous vendent maintenant des agents IA. Chacun utilise le mot à sa manière, et les promesses marketing sont incroyables. Cette leçon revient concrètement sur trois questions : c'est quoi un agent, c'est quoi l'agent qu'on utilise dans ce bootcamp, et quelle grille de lecture avoir face à ce qui est proposé sur le marché.

Même si tu penses déjà savoir ce qu'est un agent IA, reste : tu repartiras avec un framework pour comprendre les offres d'agents qui sont faites sur le marché.

---

## C'est quoi un agent ?

Pour ne pas passer par la pirouette marketing (« c'est l'équivalent d'un employé IA qui fait des tâches »), regardons ce qu'est réellement un agent sous le capot, d'un point de vue technique.

À la base, ça reste un **LLM**, un *large language model* : une IA qui prédit le mot suivant. Les nouveaux modèles comme les tout premiers (GPT-1 comme les derniers) restent des moteurs probabilistes qui prédisent le mot suivant et créent des phrases.

Ce qui fait la différence de capacité entre un chatbot et un agent, ce n'est pas le modèle : dans les deux cas, c'est un LLM. Le chatbot est ouvert dans une boucle qui ne lui donne qu'un seul outil, te répondre. L'agent, lui, est ouvert dans une **boucle agentique multi-étapes** : il peut faire plusieurs actions dans l'ordre, avec une suite dans les idées, pour remplir son objectif.

  Un agent.
  
    LLM
    ➜
    Boucle
multi-étapes
    ➜
    
      Outils
      Fichiers
      API · MCP
    
  

Tu lui demandes une présentation. À l'époque du chatbot, il te donnait le contenu à écrire sur tes slides, et c'était fini. Là, il lit tes mails, tes présentations précédentes, ouvre PowerPoint, crée une slide, une deuxième, une troisième, cherche sur le web une information qui lui manque, ajoute une image. Parfois pendant 10 minutes, parfois pendant deux jours.

Un agent se définit donc par sa **boucle agentique** (certaines sont extraordinaires, comme celles de Claude Code ou d'OpenCode que tu utilises, d'autres un peu moins bonnes, comme celle de Dust) et par **les outils qu'il peut utiliser**. Un agent de support client, on lui connecte la boîte mail, la facturation, par API ou par MCP. Un agent qui voit une nouvelle facture dans tes mails peut l'envoyer vers le bon outil et la logger dans ta compta.

  Agency.
  plus de capacité d'agir

Le mot qui décrit le mieux un agent, pour moi, c'est **agency**. Le chatbot n'a pas d'agency : il n'a pas la capacité de s'organiser pour accomplir un objectif. L'agent, lui, peut s'organiser, faire un plan et enchaîner des étapes. Le modèle ne répond plus, il agit.

---

## Combien d'agents dans notre système ?

Dans le marketing des boîtes, on te dit : tu vas avoir ton agent de recherche, ton agent de service client, ton agent de prospection, ton agent de création de contenu, et tu parleras à chacun quand tu en as besoin.

Avant de lire la suite, pose-toi la question. Dans notre système, combien d'agents a-t-on ? Les skills, est-ce que ce sont des agents ? Un seul agent, ou plusieurs ? Et est-ce qu'on devrait en avoir plusieurs ?

  Notre système.
  
    Agent principal
    
      
      
      
    
    
      Skillprocess 1
      Skillprocess 2
      Skillprocess 3
    
    La valeur est dans le skill
  

Dans le système de base, si tu ne le modifies pas, on a **un agent principal** (OpenCode, Claude Code), connecté aux outils, à qui on donne des **skills**. On ne crée pas un agent prospection, un agent service client, un agent création de contenu. On crée un skill prospection, un skill service client, un skill création de contenu.

La philosophie de départ est la même que celle du marché : encoder nos process à un endroit, puis les faire exécuter par un agent. La différence, c'est l'architecture. Le marché te vend un agent spécialisé dans un type de tâche, qui apprend tout seul son skill : un ou deux skills fusionnés dans chaque agent. Nous, on a une seule boucle agentique, holistique, qui a toujours les mêmes droits, les mêmes permissions, les mêmes outils, qui pourrait techniquement tout faire, et à qui on fait ouvrir un skill. Tu peux bien sûr en ouvrir plusieurs instances côte à côte, plusieurs fenêtres, mais c'est le même agent.

  Une boucle, pas cinq.
  
    
      1
      contexte complet
    
    
      
        
        
        
        
        
      
      trous de contexte
    
  

Une seule boucle agentique, c'est beaucoup moins de complexité, et **un seul contexte**, complet, quelle que soit la tâche. À l'inverse, si tu commences à silotter, un agent par type de tâche, et que 5, 6, 10 agents s'accumulent, ton contexte se fragmente : des trous de contexte, des agents qui ne sont plus à jour, de la dette technique.

C'est l'intuition à garder à ce stade. On va maintenant regarder si elle tient, en analysant les deux promesses du marché.

---

## Ce qu'on vous vend

  Ce qu'on vous vend.
  
    Un employé par tâche
    La proactivité
  

Ceux qui veulent qu'on s'organise en agents indépendants nous vendent deux idées. Un employé par tâche : 6 ou 7 agents pour les 6 ou 7 gros process que tu fais le plus souvent, et dès que tu veux faire l'un d'eux, tu parles toujours au même agent, qui apprend de toi. Et la proactivité : petit à petit, l'agent fait la tâche tout seul, la lance même si tu as oublié, se met lui-même des timers et des rappels. On les prend une par une.

---

## Promesse n°1 : un employé IA par tâche

  Un agent par tâche.
  
    
      Tâche A
      
      Grok bot
    
    
      Tâche B
      
      GPTs
    
    
      Tâche C
      
      Dust
    
  

Pour une tâche, par exemple la compta, tu parles toujours au même bot, le bot de la compta. Grok sait faire ça, les GPTs de ChatGPT aussi, et Dust, une boîte qui existe depuis assez longtemps : elle permet de créer des agents spécialisés, avec des permissions et un contexte spécialisés, qui peuvent se parler entre eux, avec une gouvernance simplifiée pour les entreprises.

Et on comprend pourquoi les boîtes se mettent à faire ça, parce que ça apporte de vraies choses.

  Ce que ça apporte.
  
- Contexte qui s'apprend seul
- Permissions par tâche
- Agents partagés en équipe

- **Un contexte qui s'apprend seul.** Tu écris toujours les mêmes articles avec le même bot. Quand tu le corriges, il ajoute une ligne à sa mémoire, à son skill, et il devient meilleur. Pour quelqu'un qui n'a pas structuré son contexte comme on l'a fait, c'est incroyable : on a l'impression que l'agent nous connaît de mieux en mieux.
- **Des permissions par tâche.** Ton agent de création de contenu n'a pas accès au code du site web, ni à ton compte bancaire. Sécurité et gouvernance par agent : c'est vraiment un bon argument, et c'est pour ça qu'on pousse de plus en plus ces agents spécialisés en entreprise.
- **Des agents partagés en équipe.** Le service finance peut donner au marketing un agent qui voit les chiffres, avec des permissions limitées à cet agent.

### À quoi ça ressemble : Hermes agent

  Hermes agent.
  profils · ouvert · plus tard dans la formation

Pour te montrer concrètement, je prends une des meilleures boucles agentiques pour ce mode « un agent par tâche » : **Hermes**. Pas pour les entreprises pour l'instant, mais pour les particuliers, c'est très bon, et ça va dans nos valeurs de souveraineté : tu possèdes la boucle agentique, elle tourne chez toi avec n'importe quel modèle, et tout est stocké dans un format local que tu peux auditer. Le problème des GPTs et des grandes plateformes, c'est qu'on ne voit pas comment ils apprennent de nous. Ils ont l'air pertinents, mais le jour où tu veux partir, tu ne peux pas : tu perdrais ton outil de production. Le tutoriel complet de Hermes est en [[semaine-3-hermes-agent|semaine 4]].

*Petit disclaimer : je ne l'utilise pas à titre perso, tu vas voir pourquoi. Je l'ai monté pour l'exemple.*

J'ai créé trois bots : un bot principal, un bot **Research** qui ne fait que de la recherche, et un bot **Super Planner** qui m'aide à faire mon planning. Un bot, c'est un agent spécialisé. On le définit par :

- **un titre et une description** : ce qu'il doit faire et comment, l'équivalent d'une fiche process, d'un skill ;
- **des capacités** : les outils autorisés (pas de navigateur, pas de terminal…) et les skills qu'on lui donne ;
- **un SOUL.md** : sa personnalité, si tu veux que chaque agent ait la sienne ;
- **son provider et son modèle** : un tout petit modèle pour l'agent qui gère ton inbox, par exemple.

Par défaut, dans la plupart des systèmes d'agents spécialisés, tu as un **auto-apprentissage** : à la fin d'une discussion, ou chaque jour, l'agent regarde les échanges et s'auto-observe pour améliorer ses capacités. Cet apprentissage est silotté : ce qu'un agent apprend ne pollue pas un autre, puisqu'ils n'ont pas accès au même contexte.

Les agents peuvent aussi se parler. Le Super Planner peut contacter le Researcher : « demande au Researcher l'analyse des actus de la semaine, et mets-moi dans mon planning un moment pour la lire ». Tu peux faire des groupes de bots pour qu'ils se coordonnent sur un projet, ou avoir un orchestrateur principal qui les pilote.

### Les limites

Tout ça a l'air tout beau, tout rose. Reviens au schéma : une boucle, pas cinq.

Ce qui est agréable avec un second cerveau, c'est que l'IA est holistique. Tu lui demandes ce que tu veux, tu as l'impression qu'elle lit dans ton cerveau. Que tu lances le skill compta ou le skill création de contenu, elle ne déçoit pas. C'est ce qu'on essaie de créer : un système qui amplifie l'humain, ou l'entreprise. Et je te garantis que tu n'auras pas la même expérience si tu silotes le contexte par agent.

**À court et moyen terme, la dérive du contexte.** Chaque agent écrit dans son propre contexte, avec ses propres outils et ses propres skills, ce qu'il apprend. Petit à petit, ton contexte global est de moins en moins holistique. Ton agent copywriting à qui tu demandes un article sur tes idées de la semaine ne sait pas ce que tu as fait cette semaine. Ce que sait le planner est dans sa mémoire à lui. Il faut alors que les agents se parlent, avec des tokens en plus et de la complexité en plus, pour obtenir une information qui aurait dû être accessible dès le départ.

**À long terme, la dette technique.** Chaque nouvel agent crée de la dette technique. Tu veux faire évoluer ton système ? Il faut le faire à cinq endroits. Tu as changé un outil ou une règle ? Ce ne sera peut-être pas répercuté sur l'agent que tu n'as pas utilisé depuis un mois. De la complexité, sans bénéfice.

Avec un agent principal et des skills, on garde tous les bénéfices. Ton agent, c'est ton employé rêvé, holistique, l'extension de toi-même. Tu lui demandes de faire ta compta, il le fait très bien parce qu'il a le skill. Tu lui demandes d'améliorer le skill, et l'amélioration est notée dans le skill, pas dans un agent qui emprisonne le skill.

### Le verdict sur la promesse n°1

- **Pour le grand public**, celui qui ne veut pas suivre un bootcamp ni faire de l'IA son métier : les GPTs et équivalents, c'est très bien. Il goûte à l'IA agentique et a beaucoup de retour sur investissement sans rien construire.
- **Pour toi, seul, avec un second cerveau** : sexy, mais inutile. Tu as déjà structuré ton contexte et tes skills, ce mode d'orchestration ajoute de la dette technique sans rien apporter.
- **Pour une entreprise qui a besoin d'administration** : réel. Dust, par exemple, gère très bien les permissions, le partage et la collaboration entre employés : tu peux créer un agent pour une autre équipe, avec des permissions sur des services que tu as configurés.

Et si tu passes à des agents pour des raisons d'administration, sache que ça ne change rien à tout ce qu'on a vu. Tu prends un skill, tu l'écris avec le même niveau de qualité, tu le mets dans la description de l'agent, et l'agent devient le skill. Il faut toujours qu'il soit ouvert dans un contexte qui lui donne ce dont il a besoin, et que les bons outils lui soient connectés. Ça permet simplement de contrôler la boucle agentique, ce à quoi elle a accès.

---

## Promesse n°2 : la proactivité

  Proactivité.
  OpenClaw : « il agit pour vous »

C'est ce qui fascine les gens : un agent qui te rappelle ce que tu as oublié, qui fait la tâche à ta place, qui te décharge du répétitif. Est-ce que ça vaut le coup de mettre ça en place ?

  Ce qui a de la valeur.
  
    Process répétitifs
    ➜
    Agent
    ➜
    Se lance seul
  

Reviens à ce qui a de la valeur, on l'a vu cette semaine : tes process répétitifs, qui apportaient déjà de la valeur avant l'IA, explicités sous forme de skills, confiés à un agent. La proactivité utile, ce serait de ne même plus avoir à lancer ce skill toi-même et à le surveiller : qu'il se lance tout seul, tous les jours à telle heure ou dès qu'un événement se produit. Plus de charge mentale.

  Fiabilité ?

Le mot important, c'est **fiabilité**. Si tu veux un agent autonome, il faut pouvoir être sûr à 100 % que ce qui part en production est ce que tu veux. Surtout quand c'est devant un client, ou quand une erreur part chez un autre agent qui l'amplifie. Or un agent autonome, tu ne peux pas lui faire confiance : il hallucine, il y a toujours des problèmes. Et ce n'est pas résolu par le prochain meilleur modèle. Il fera peut-être 10 % d'erreurs au lieu de 20 %, puis 5 %, mais jamais 0 %. Sur 100 exécutions par mois d'une même action autonome, tu auras toujours 5, 10, 15 % d'erreurs ou de résultats imparfaits. Tu n'as plus confiance, donc tu n'atteins jamais l'autonomie.

L'exemple type : un agent proactif qui gère ton support client, connecté à ta boîte mail et à ta facturation, qui se dit « tiens, je vais répondre ce truc-là, je vais aller voir la facture et le rembourser ». C'est complètement irréaliste. Il te faut des règles strictes, avec des workflows stricts qui appliquent des politiques strictes.

  Autonome, mais vérifiable.
  
    
      Agent autonome
      boîte noire
    
    
      Automatisation
      auditable · vérifiable
    
  

Pour atteindre l'autonomie, il faut des automatisations qu'on peut vérifier. Un support client vraiment autonome, ce n'est pas trois outils connectés à une fiche process. Ça demande :

1. un système qui comprend le contexte complet du client, sur plusieurs mois ;
2. des politiques encodées dans une base de données, et une sélection des bonnes politiques ;
3. une rédaction confiée au LLM seulement une fois que toutes les décisions ont été prises ;
4. une validation en aval, pour être sûr que tout s'est bien passé : pas de remboursement à quelqu'un qui a payé il y a 20 jours si la politique dit 14 jours.

Seulement ensuite, on envoie le mail, ou on crée un brouillon. L'autonomie vient d'un système vérifiable, auditable, avec des failsafes. On le construit en détail en semaine 4, dans [[semaine-3-modeles-de-decision|Les modèles de décision]]. L'agent garde sa place : en boucle avec toi, sur tes skills.

### Le verdict sur la promesse n°2

La promesse de l'agent IA autonome peut marcher un peu pour de la veille, des choses comme ça. Mais je n'ai quasiment jamais vu quelqu'un à qui une tâche personnelle automatisée par un agent proactif a beaucoup apporté. Pour tout ce qui a vraiment de la valeur ajoutée, tu n'arriveras pas à un résultat satisfaisant avec un agent complètement autonome. Il faut une automatisation, qui demande du design, pour avoir de la fiabilité à chaque exécution.

---

## La grille de lecture

| Tu veux… | Ce qu'on fait |
|---|---|
| Faire tes process avec l'IA, seul | Un agent principal et des skills : le système tel qu'il a été designé |
| Des process qui tournent tout seuls | Une automatisation vérifiable (semaine 4), pas un agent proactif |
| Administrer l'IA dans une entreprise | Des agents aux accès restreints, partagés entre team members : regarde du côté de Dust |

Pour tout le reste, ne t'embête pas avec les agents spécialisés, proactifs, qui apprennent tout seuls. Reste sur le système : il t'apportera beaucoup plus de bénéfices sur le long terme, moins de casse-tête technique, plus de pertinence dans les réponses, moins de dérive avec le temps et moins de dette technique.

Pour creuser : le [[semaine-3-hermes-agent|tutoriel Hermes]] et les automatisations, en semaine 4.

---

## Ce qu'il faut retenir

- Un agent, c'est un LLM ouvert dans une boucle agentique multi-étapes, connecté à des outils. Ce qui le distingue d'un chatbot, c'est l'agency : la capacité de s'organiser pour atteindre un objectif.
- Notre système, c'est un agent principal, holistique, à qui on donne des skills. La valeur est dans le skill. Une boucle, pas cinq : un seul contexte, complet.
- Le marché vend un agent par tâche : un contexte qui s'apprend seul, des permissions par tâche, des agents partagés. Réel pour une entreprise qui a besoin d'administration (Dust), inutile pour toi qui as déjà ton contexte et tes skills : dérive du contexte et dette technique.
- Le marché vend la proactivité : un agent autonome n'est jamais fiable à 100 %. L'autonomie vient d'une automatisation vérifiable, avec des failsafes.
- Si tu passes à des agents, rien ne change : un skill bien écrit, mis dans la description de l'agent, avec les bonnes permissions.