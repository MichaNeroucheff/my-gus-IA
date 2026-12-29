*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « le client » ou « le team member », transpose à ton système personnel, tout s'applique.*

Cette leçon explique tout du bloc Agent IA à l'intérieur de n8n. Tu auras besoin de ces blocs pour créer un agent borné pour toi (ou pour quelqu'un de ton équipe). L'idée : derrière ton ordinateur, tu as le système complet, la puissance de l'agentique dans le terminal. Mais en déplacement, ou pour une personne qui travaille avec toi sans avoir tout ton système, un chatbot borné auquel parler suffit. Tu envoies des photos, des messages vocaux, tu expliques que tu as envoyé tel devis ou fait telle dépense, et tout se met à jour côté système, pendant que tu parles à une interface beaucoup plus conviviale qu'une interface de logiciel.

C'est vraiment ça l'objectif : donner à ce type d'usage l'agent qui lui correspond. L'autre enjeu pour ces agents, c'est qu'ils soient parfaitement sécurisés, qu'il y ait uniquement les accès qui sont nécessaires, et qu'ils soient performants.

---

## La première chose à définir : le trigger

Tu as plusieurs manières de lancer un agent IA.

La première, ce serait un bloc Telegram. Quand un nouveau message arrive sur le bot Telegram, tu peux filtrer par certains utilisateurs ou par certains chats : uniquement ces chats, uniquement cet utilisateur. Dès qu'il y a un message de cet utilisateur, on passe ce message directement à un agent IA.

Tu pourrais aussi avoir la même chose qui commence par WhatsApp. Avec un WhatsApp Business Cloud, tu vas pouvoir déclencher sur un message correspondant à une propriété donnée, par exemple une personne spécifique, ou filtrer par le message. Et tu as plein d'autres manières de l'intégrer avec différentes messageries.

  Le motif des deux bornes
  Tu mets un bloc trigger WhatsApp, ensuite le bloc Agent IA, puis un autre bloc WhatsApp, cette fois en Send message. Le message entre par la première borne, l'agent répond au milieu, et la réponse repart sur WhatsApp par la seconde. Tu as les deux bornes des deux côtés, et c'est exactement pareil pour Telegram.

Dans la démonstration, je prends plutôt le chat. Le chat, ça te permet d'avoir un chat qui est hébergé par n8n. Je peux le rendre publiquement accessible : les gens qui auront ce lien pourront parler directement à mon chat. Là, il est encore inactif faute d'agent IA derrière, et c'est déjà un lien auquel les gens pourront chatter. Et je peux aussi l'embarquer sur une page : je prends ce lien, je le mets dans un embed sur mon site, et les gens ont un chatbot accessible. C'est une manière super simple de connecter ton agent à ton site avec le composant hébergé par n8n.

Tu as également la possibilité de le rendre accessible dans le chat hub. C'est une fonctionnalité que n8n vient de rajouter : au niveau du chat, tu as des chats accessibles depuis l'interface de n8n, dans les workflow agents, et tu peux rendre les tiens accessibles là.

Si tu veux un vrai chatbot sur ton site, avec les messages qui arrivent, tu prendras plutôt une intégration avec un outil de chat type Chatwoot.

| Trigger | Quand tu le prends | Ce qu'il faut prévoir |
|---|---|---|
| Telegram | Tu parles à ton système depuis ton téléphone | Filtrer par utilisateur ou par chat, et un bloc Telegram en sortie pour la réponse |
| WhatsApp | Tu as un WhatsApp Business Cloud | Filtrer sur la propriété qui identifie la personne, et un bloc WhatsApp Send message en sortie |
| Chat n8n | Un test, une page interne, un embed simple sur ton site | Le rendre publiquement accessible, ou le publier dans le chat hub |
| Chatwoot ou équivalent | Un vrai chatbot sur ton site | L'intégration côté outil de chat |

Pour l'exemple, on prend simplement le bloc de chat, sur l'événement de nouveau message. Si c'est pour créer un bot Telegram, tu mets Telegram. Si c'est WhatsApp, tu mets WhatsApp. Et tu peux aussi mettre plusieurs triggers, Telegram, WhatsApp et autres : dès qu'un message arrive sur l'un d'eux, tu connectes les trois triggers au même bloc suivant.

---

## Le bloc Agent IA

Maintenant que le trigger est défini, on passe au bloc suivant, le bloc Agent IA. Pour l'implémenter, tu vas simplement dans AI, puis AI Agent.

Ce bloc est un peu spécifique, et on va passer du temps dessus parce qu'il est différent des autres blocs qui existent dans n8n. En backend, il utilise LangChain, le framework de référence pour tout ce qui est agents IA et chatbots (on en parlait dans [[semaine-3-interface-n8n|L'interface n8n de A à Z]]). Ce qui est derrière est donc extrêmement solide, et c'est très rare que ça plante en prod, justement parce que c'est basé sur des fondations très solides.

Ce bloc Agent IA va avoir besoin qu'on lui connecte trois choses pour qu'il soit parfaitement fonctionnel.

  
    1. Le modèle de chat
    Le modèle IA qui va répondre aux questions en backend.
  
  
    2. La mémoire
    Pour que l'IA se souvienne des interactions précédentes qu'on a eues avec elle.
  
  
    3. Les outils
    Ce qui lui permet de faire des actions concrètes. On y vient plus bas.
  

---

## Le modèle de chat

Le modèle, c'est simplement le modèle IA qui va être en backend et qui va répondre aux questions.

Quand tu cliques sur le plus, tu as la possibilité de choisir le provider que tu veux, et pour chacun les différents modèles disponibles. Dans mon cas, en ce moment, je passe par OpenRouter avec un modèle open source type GLM 5.3 Flash, qui est excellent en ce moment.

Parfois, tu auras besoin de modifier un paramètre avancé ici, par exemple le format de réponse, s'il y a des usages spécifiques dans tes agents IA.

---

## La mémoire, et pourquoi la session ID est critique

Le deuxième élément qu'on connecte, c'est une Simple Memory. C'est une mémoire pour que l'IA se souvienne des interactions précédentes qu'on a eues avec elle, et elle suffit dans 90 % des cas.

Ce qu'elle fait, c'est simplement réajouter le contenu du chat qu'on a eu précédemment avec ce chatbot. Par exemple, on peut dire que les 10 précédentes interactions qu'on a eues avec le chatbot sont incluses directement en contexte dans la conversation actuelle.

  Le garde-fou du stockage local
  n8n stocke la mémoire qu'on a eue avec l'agent localement, dans l'instance n8n. Sur des usages en production avec beaucoup plus de scaling et beaucoup plus d'utilisateurs, ça risque de complètement faire exploser l'instance n8n. Dans ce cas, il vaut mieux utiliser d'autres systèmes de stockage, externes. Pour un usage personnel, la Simple Memory suffit largement.

Au niveau de la session ID, l'objectif est le suivant. Si tu as un bloc de trigger Telegram, tu voudras que la clé soit reprise à partir de l'identifiant Telegram de la personne, pour que seuls les messages envoyés par tel utilisateur soient réimportés dans la conversation actuelle. Les messages envoyés par d'autres utilisateurs ne viennent alors pas polluer les conversations des uns et des autres.

C'est extrêmement important de définir une session key, pour qu'il y ait uniquement les messages du chat avec un utilisateur qui soient réinjectés au début de la conversation.

| Trigger | Ce que tu prends comme clé de session |
|---|---|
| WhatsApp | Le numéro de téléphone, ou le WhatsApp chat ID |
| Telegram | Le chat ID ou le user ID |
| Chat n8n | Rien à faire, c'est natif dans n8n, il ne te laisse pas le modifier |
| Autre trigger | Define below, en construisant la clé toi-même |

Dans la démonstration, comme on est sur un chat ID et que c'est natif dans n8n, il ne nous laisse pas le modifier, et c'est très bien comme ça. Sinon, tu peux faire Define below, si ce n'est pas le chat trigger qui active l'agent IA.

---

## Ce qui se passe à chaque message

Avec le provider et la mémoire, on peut déjà avoir un chat classique avec notre agent.

Si je lui envoie un message, il va dans la mémoire, il voit qu'il n'y a rien eu avant, et il répond : "I'm here and working. What would you like to test and try?". Dans les logs, on voit exactement ce qui s'est passé. J'ai envoyé mon message, ça a activé le workflow, ça a envoyé à l'agent IA. Première étape, aller chercher la mémoire, en l'occurrence vide. Ensuite, router la question au modèle : l'input, c'est la question, l'output, c'est la réponse. Puis la Simple Memory sauvegarde la réponse et la pousse dans la mémoire.

Si je lui renvoie un deuxième message, le message est reçu, l'agent IA démarre, sauf que cette fois la mémoire lui donne en output la conversation qu'on a déjà eue. Il route ensuite au modèle l'ensemble de la conversation qu'on vient d'avoir, plus la nouvelle question qu'on lui a posée, et la réponse arrive.

Voilà comment ça marche. À ce stade, tu as la clarté absolue sur le fonctionnement basique de l'agent IA avec le modèle et la mémoire.

---

## Rendre le truc vraiment utile : deux facteurs

Maintenant, comment est-ce qu'on fait pour que ça devienne vraiment utile, que ça puisse faire des tâches en production au lieu de simplement nous donner une interface pour accéder au modèle ?

Pour ça, tu vas jouer sur deux facteurs.

  
    Le prompt système
    Donc les skills : ton contexte, le rôle de la personne qui parle à l'agent, et la méthode à suivre.
  
  
    Les tools
    Les outils qu'on lui connecte, directement ou via des sous-agents spécialisés.
  

---

## Les paramètres du bloc principal

La première chose sur laquelle on joue, ce sont les paramètres de ce bloc principal.

Source for Prompt, c'est concrètement quel va être le message sur lequel l'IA va s'exécuter pour répondre. Tu as deux choix.

| Option | Ce que ça fait |
|---|---|
| Connected Chat Trigger Node | C'est simplement le message qui est envoyé, celui auquel on répond |
| Define below | Tu écris le prompt toi-même. Ça peut être un prompt générique, et dans ce cas il répond toujours la même chose en ignorant ce que l'utilisateur envoie. Ou tu écris "tu es un assistant, réponds au message", suivi de l'expression du chat input |

Avec Define below et l'expression du chat input, l'IA répond bien au message posé : tout ça est envoyé dans le prompt au modèle, et le modèle répond par rapport à l'interprétation de ce prompt.

Tu as aussi la possibilité d'ajouter d'autres parties, en particulier le System Message : c'est quoi le prompt système qu'on va lui envoyer, est-ce qu'on veut le mettre ou pas. Et tu as également beaucoup d'autres paramètres.

---

## Require Specific Output Format

Un paramètre qui te sera très utile, c'est Require Specific Output Format. Quand tu l'actives, ça te permet de dire que l'IA a uniquement la capacité de répondre selon un format spécifique.

C'est utile quand tu veux un agent IA qui doit répondre dans un format déterminé, pour qu'ensuite tu puisses reprendre de manière programmatique la suite du workflow.

  L'exemple du mail à trier
  On veut regarder un mail et identifier trois choses : est-ce que l'émotion est positive ou négative, est-ce que la personne est pressée ou pas, et de quel sujet ça relève. Trois variables extraites de l'analyse de l'IA.
  Ce qu'on veut à ce moment-là, c'est que l'IA analyse et nous réponde sous un format déterministe, pour qu'on puisse prendre des actions derrière. Si elle renvoie urgent et client, on veut que ça t'envoie une notification immédiate. Si elle renvoie non urgent et admin, ça part dans le dossier à traiter de la semaine.
  Pour ça, il faut standardiser la manière dont l'IA répond. Une réponse qui commence par "je vois que c'est un message qui...", on ne pourra jamais l'interpréter.

L'Output Parser va donc être très utile pour lui indiquer qu'elle doit répondre uniquement dans un format qui est décidé à l'avance. C'est extrêmement bon pour intégrer un agent IA dans un workflow spécifique qu'on reprend en code derrière.

---

## Ce qu'on met dans le System Message

Sinon, globalement, ce que je fais généralement, c'est que je donne l'équivalent de l'`AGENTS.md` de ton système : du contexte, qui tu es, ce que tu fais, comment ton activité fonctionne. Et j'y ajoute le rôle de la personne qui va parler à cet agent.

Par exemple, si c'est un agent pour toi en mobilité : tu parles à Eliott, voilà son activité, voilà ce qu'il va te demander en temps normal, voilà comment tu dois lui répondre. Et si c'est un agent pour quelqu'un qui travaille avec toi, un assistant par exemple : tu parles à un assistant, voilà sa mission, voilà ses demandes types.

Tu mets donc tout le prompt système, tout le contexte de l'agent qu'on va envoyer à chaque discussion, ici, dans le System Message. Le prompt, en revanche, tu peux souvent le laisser tel quel, parce que tu mets tout dans le System Message.

---

## Les skills : décrire un menu de routing

Au niveau des skills, si c'est un agent qui a en réalité 5 skills à faire, tu pourrais passer tout le contexte à chaque message sous la forme d'un prompt. C'est souvent mieux recommandé de décrire à l'agent : si tu as telle requête, alors tu vas contacter tel agent. Si tu as telle requête, tu vas contacter tel agent. Tu fais une sorte de liste, un menu de routing à cet endroit-là.

  Exemple : le System Message d'un agent personnel de terrain
  
1. Tu réponds aux messages de [prénom].
2. Voilà son activité, voilà le but.
3. Tu réponds du mieux que tu peux, tu as accès à tes outils à ta disposition.
4. Si la demande touche tel skill, par exemple créer une facture ou mettre à jour l'inventaire, alors tu passes la requête et tu la redécris à tel sous-agent, de telle manière.

Ça permet de faire en sorte que l'agent IA ne soit pas surchargé de contexte et ne fasse pas 800 tours qui surchargent sa mémoire et qui coûtent trop de tokens. Il délègue à un agent spécialisé qui, lui, détient le prompt.

---

## Créer un AI Agent Tool

Comment est-ce qu'on délègue certains skills à certains outils, à certains sous-agents ? On clique sur le plus à l'intérieur du Tool, et on crée un AI Agent Tool.

Un AI Agent Tool, c'est un agent IA qui peut appeler d'autres outils, spécialisé pour appeler des outils d'une certaine manière.

Mettons que cet agent-là doit gérer ton administratif. Il doit donc être en mesure de mettre à jour ton suivi, de générer un devis, et de te faire des rapports sur ta journée. On pourrait imaginer trois AI Agent Tools.

| Sous-agent | Son périmètre |
|---|---|
| Planning | Gérer le planning et les tâches associées |
| Suivi | Mettre à jour le tableau de suivi, et rien d'autre |
| Facturation | Générer les devis et les factures |

Chacun se limite à ça. Dans le prompt système de l'agent IA de base, il sait qu'il doit router vers son collègue suivi ou son collègue planning si les demandes touchent à ces deux points-là. Et ce sont ensuite ces agents-là, spécialisés, qui ont tout un prompt système qui leur permet d'appeler correctement les outils.

À ces sous-agents, on donne un modèle et une mémoire, de la même manière que pour l'agent principal, pour qu'ils soient en mesure de répondre et de se souvenir de ce qui vient d'être dit.

---

## Donner des outils au sous-agent

Ensuite, on va leur donner accès à des outils. Pour le suivi, mettons qu'il a besoin d'un accès à Google Sheets, ou d'un accès aux Data tables, ou d'autre chose comme ça.

Ici, on lui donne les identifiants, on lui dit quelles sont les choses qu'il va faire, et on lui donne l'outil, par exemple Append or Update Row sur Google Sheets. Depuis le document qu'on choisit, et la feuille qu'on choisit. Et là, il va pouvoir tout faire automatiquement, programmatiquement. On lui donne donc un outil borné, qu'il va pouvoir utiliser pour faire des actions à l'intérieur de Google Sheets.

Et on pourrait lui donner plein d'outils différents.

| Type d'outil | Ce que ça couvre |
|---|---|
| Outils déjà connectés | Une longue liste d'intégrations disponibles directement sous forme d'outils d'agents IA |
| Outil custom en HTTP | Tout ce qui n'a pas d'intégration native. C'est souvent ce que ton IA va faire quand elle crée des workflows pour d'autres agents n8n |
| MCP Server | Un serveur MCP connecté pour avoir accès à l'entièreté du contenu qu'il expose, y compris des MCP custom |

Tu vas donc pouvoir donner concrètement à ces agents IA tous les outils dont ils ont besoin.

---

## Le prompt système du sous-agent est un skill

La manière dont je construis les workflows, c'est qu'à ce moment-là, dans le prompt du sous-agent, je le transforme en expression et je lui mets un prompt système qui ressemble à un skill.

Mettons que ce soit le skill sur la mise à jour du suivi : ça lui explique toute la méthode pour mettre à jour le suivi de A à Z. Et ensuite, ça lui dit : maintenant, traite cette demande à partir des consignes que je te donne. Ou bien tu mets à l'étape 1 : comprendre la demande de la personne et creuser.

Et là, tu fais passer le message, soit celui d'origine, l'input, soit celui d'une étape précédente. Par exemple, l'agent principal donne une consigne quand il appelle le sous-agent suivi : cette consigne, tu la repasses et tu la récupères ici pour l'intégrer à l'intérieur de ton skill.

  Ce que ça préserve
  Tu ne pollues pas le contexte de l'agent principal. Il reste avec un contexte relativement propre, il ne fait pas 56 000 tool calls qui pourraient saturer sa mémoire. Il délègue à des sous-agents qui, eux, font les appels aux outils avec les skills corrects, et remontent la réponse correcte, ou simplement le fait qu'ils ont fait l'action.

---

## L'output du sous-agent et le compte rendu

Au niveau de l'output du sous-agent, tu peux dire soit que c'est directement un format d'output spécifique que tu veux donner, soit lui laisser libre. Il va lui-même remonter la réponse de ce qu'il a fait à l'agent IA principal.

La dernière étape de ton skill peut donc être : fais un compte rendu pour l'agent principal. Avec ce compte rendu, l'agent principal peut à la limite vérifier le travail par rapport à ce qu'il devait faire, et répondre directement à l'utilisateur.

---

## Brancher les outils directement : jusqu'à 4

Tu aurais la possibilité de connecter les outils directement à ce niveau-là, pour que l'outil Google Sheets soit disponible directement à l'agent principal. Et c'est OK si tu as, disons, un maximum de 4 skills, 4 outils connectés.

Si tu commences à avoir plus d'outils et plus de skills, l'agent IA principal va se noyer sous son propre contexte.

  Ce qui se passe quand on surcharge l'agent principal
  
- Il ne va plus être pertinent.
- Tu vas avoir des erreurs en prod parce qu'il va se surcharger.
- Il va dépasser son budget et sa fenêtre de contexte.
- Il va dépasser sa Simple Memory, donc il va oublier ce qu'il était en train de faire.
- Il va exploser en vol, et tu n'auras pas de fiabilité dans les résultats.

Du coup, ce que je te recommande, c'est effectivement de déléguer aux sous-agents les différentes réponses, et que chaque sous-agent soit extrêmement borné avec des skills. Encore une fois, la valeur de cet agent et sa qualité de réponse tiennent uniquement à la qualité des skills et des fiches process que tu proposes. Le nombre de nœuds que tu mets n'y change rien. C'est exactement le même principe qu'ailleurs.

---

## Comment donner du contexte à cet agent

Tu pourrais te poser la question : comment est-ce que je fais pour donner du contexte à l'IA ?

La première réponse évidente, c'est de faire en sorte qu'elle n'ait pas besoin de contexte. C'est la faille de ce type d'agents, ce qui fait qu'ils vont se noyer et sortir de leurs contraintes de base. Ne leur donne donc pas accès à l'Obsidian si possible.

Maintenant, si c'est nécessaire, voilà les possibilités principales, dans l'ordre.

| Option | Comment ça marche | Quand la prendre |
|---|---|---|
| Le contexte dans le prompt système | Mettre le plus de contexte possible à l'intérieur des différents agents, dans leur prompt système | Toujours en premier. C'est beaucoup plus efficace que d'avoir un outil de recherche |
| La base de données vectorielle | Un cron qui, chaque soir, vectorise l'entièreté de ton coffre dans une base vectorielle, par exemple Qdrant. L'agent y fait des recherches | Quand l'agent a vraiment besoin de contexte pour répondre correctement. Par exemple un agent de support |
| Le MCP sur un outil de contexte | Charger l'entièreté du contexte dans un outil accessible par MCP, par exemple un MCP Outline ou un MCP Notion, avec des outils de recherche dans ce contexte | Quand le contexte vit déjà dans un outil qui expose un MCP |
| Le MCP custom sur le coffre | Un MCP custom qui rend simplement l'Obsidian searchable depuis le serveur | Quand le contexte reste dans le coffre et qu'on veut y accéder depuis n8n |

La base vectorielle permet à ton agent d'avoir les réponses les plus pertinentes le plus rapidement possible, sans faire 400 tool calls pour trouver une note. Parce que ce type d'agents ne travaille pas dans le terminal : c'est beaucoup plus compliqué de lui donner accès à ces notes qu'à un agent classique. Mon conseil, si tu en as vraiment besoin, c'est donc plutôt de passer par une base de données vectorielle.

Encore une fois, la réponse principale, c'est qu'il ne faudrait pas que cet agent en ait besoin, parce que ce sont des agents déterministes. Si c'est le cas, ça voudrait dire qu'il aurait plutôt besoin d'un autre type de framework de chat, vraiment agentique, capable de rechercher dans du contexte, comme celui que tu utilises depuis le début derrière ton bureau.

---

## Ce qu'est vraiment cet agent

On est loin d'une boucle agentique comme celle de Claude Code ou d'OpenCode, qui peut vraiment s'auto-améliorer petit à petit. On est plutôt sur un agent IA à boucle agentique très petite, qui a des outils et des capacités, et qui ne peut pas faire 800 messages d'affilée en enchaînant les actions et beaucoup de réflexion.

C'est un agent assez minimaliste, très bien pour ne pas payer trop de tokens sur cet étage spécifique, et qu'il faut effectivement parfaitement designer dès le départ, dès le moment où tu scopes parfaitement le besoin et les skills.

  
1. D'abord les skills : extraire la méthode.
2. Créer cet agent IA.
3. Le tester en réel quelques fois, faire quelques allers-retours.
4. Ensuite documenter l'agent (son prompt système recopié dans une note de ton coffre), pour que toi dans six mois, ou la personne de ton équipe qui l'utilise, puisse le comprendre et le faire évoluer.

---

## L'autre usage : l'agent qui rend du JSON

On a fait un exemple sur un agent IA dédié à une personne. N'oublie pas que tu peux aussi utiliser ce bloc Agent IA pour un besoin très spécifique : classifie ce message entrant, et route-le dans la bonne branche du workflow.

Auquel cas, tu pourrais simplement lui demander de te faire une réponse en JSON, et ensuite faire tout le reste de l'automatisation en déterministe. Si la réponse c'est urgent, alors tu mets un bloc Telegram pour t'envoyer une notification.

  La bonne heuristique
  Le moins tu te bases sur l'intelligence de l'agent IA et le plus tu hardcodes les éléments, le mieux ce sera. L'agent IA peut se tromper, il peut faire de mauvais tool calls, et on n'est jamais à l'abri que dans 2 % des cas il y ait un problème en prod.

Concrètement, l'agent IA rend un output, par exemple en JSON, toujours déterminé, exactement le même output à chaque fois. Ensuite, ton automatisation reprend ce JSON pour, en fonction du paramètre, router dans la bonne branche et exécuter les choses déjà hardcodées à l'intérieur d'une étape de workflow, comme on l'a vu précédemment. La version à éviter, c'est de donner un tool de messagerie à l'agent et de le laisser décider tout seul de la bonne personne, de la bonne requête et des tool calls.

Dernière recommandation : utilise les agents IA avec parcimonie. Ça ne remplace pas une automatisation. Il vaut mieux hardcoder le plus de choses possible et faire en sorte que l'agent IA soit le moins impliqué possible là-dedans.

---

## Scoper et documenter l'agent

Avant de construire, tranche toujours entre une automatisation déterministe et un agent : si c'est déterministe, pas d'agent. Pour un agent, déroule dans l'ordre : le canal (Telegram, WhatsApp, chat), le modèle, la mémoire et sa session key, le prompt système, et les outils avec la règle des quatre.

Et documente-le : une note dans ton coffre avec le prompt système recopié tel quel, la liste des outils et sous-agents, et la session key choisie. C'est cette fiche qui te permettra de reprendre l'agent dans six mois sans tout redécouvrir. La mise en place du MCP n8n, qui permet à ton IA de construire tout ça pour toi, est traitée dans [[semaine-3-configurer-mcp|la leçon sur le MCP]].

---

## Ce qu'il faut retenir

- Le bloc Agent IA se trouve dans AI, puis AI Agent. Il tourne sur LangChain en backend, ce qui le rend extrêmement solide en prod, et il a besoin de trois choses connectées : un modèle de chat, une mémoire, des outils.
- Le trigger décide de l'interface : Telegram, WhatsApp Business Cloud, le chat hébergé par n8n ou une intégration type Chatwoot. Sur Telegram et WhatsApp, tu mets les deux bornes, un bloc en entrée et un bloc Send message en sortie, et tu peux brancher plusieurs triggers sur le même agent.
- La Simple Memory suffit dans 90 % des cas, et la session key est critique : le chat ID Telegram, le numéro WhatsApp, sinon les conversations des utilisateurs se polluent entre elles.
- Le System Message porte l'équivalent de ton `AGENTS.md` plus le rôle de la personne qui parle à l'agent, et un menu de routing vers les sous-agents. Le prompt, lui, se laisse souvent tel quel.
- Au-delà de 4 skills ou 4 outils branchés directement, l'agent principal se noie dans son contexte, dépasse sa fenêtre et sa mémoire, et explose en vol. La solution, ce sont des AI Agent Tools bornés, chacun avec son skill, son modèle, sa mémoire et ses outils, qui remontent un compte rendu à l'agent principal.
- Le contexte se donne d'abord dans le prompt système, ensuite par une base de données vectorielle alimentée chaque soir par un cron, ou par un MCP sur l'outil qui porte le contexte. L'idéal reste que l'agent n'en ait pas besoin.
- Require Specific Output Format transforme l'agent en classificateur déterministe : il rend le même JSON à chaque fois, et l'automatisation route ensuite en dur. Le moins l'agent décide, le mieux ce sera.