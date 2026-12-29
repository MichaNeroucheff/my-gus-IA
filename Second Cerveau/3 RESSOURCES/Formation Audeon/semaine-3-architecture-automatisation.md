*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « le client » ou « le team member », transpose à ton système personnel, tout s'applique.*

Cette leçon entre dans le cœur de n8n : comment créer des automatisations, quelle est leur architecture, différents exemples, et les conseils principaux à garder pendant la construction. L'interface du logiciel a été visitée dans [[semaine-3-interface-n8n|L'interface n8n de A à Z]]. Ici, on construit.

C'est la référence écrite à rouvrir pendant que tu montes un workflow.

---

## On apprend à l'usage

Un truc à comprendre dès maintenant : tu vas apprendre à l'usage. Quand tu vas créer de nouvelles automatisations, tu vas découvrir de nouveaux blocs, de nouveaux systèmes logiques, de nouvelles logiques de programmation, et tu vas les apprendre à ce moment-là.

Je suis convaincu que c'est comme ça qu'on apprend le mieux, parce que globalement, c'est l'IA qui va la plupart du temps te faire les recommandations et te suggérer les blocs. Tu n'as donc aucun enjeu particulier à connaître tous les blocs par cœur pour savoir lequel utiliser à quel moment. Une fois le MCP branché ([[semaine-3-configurer-mcp|la leçon sur le MCP]]), c'est souvent l'IA elle-même qui construit le workflow.

Tu n'as pas intérêt à connaître tout ça de manière holistique, comme un dictionnaire. Et surtout, tu vas apprendre parce que tu connectes tes outils concrets à toi : ton formulaire, ta banque, ta messagerie, ta base de données. D'un projet à l'autre, les outils changent, et tu comprendras les principes transverses qui transcendent les spécificités.

Dans cette leçon, je te montre des exemples pour te faire comprendre la logique et commencer à avoir l'intuition en toi-même.

---

## Ce qu'est une automatisation

Commençons par la base. Une automatisation, c'est un ensemble d'étapes, qu'on appellera des nœuds, qui amène à un résultat.

Le premier de ces nœuds sera toujours un nœud trigger, un nœud déclencheur, parce qu'il faut bien que la suite des actions se lance à un moment.

Par rapport à ce nœud trigger, tu as plusieurs options.

| Type de trigger | Ce qu'il fait | Ce qu'il faut en savoir |
|---|---|---|
| Manuel | Dès que je clique, ça se lance | Le plus simple de tous |
| Schedule | Dès qu'il est 7 heures tous les matins, ça se lance | Très simple, et très souvent utilisé |
| Formulaire ou message | Dès que ce formulaire est rempli, dès que quelqu'un m'envoie un message | Des nœuds assez faciles à comprendre, tu fais ton workflow derrière |
| App event | Un webhook déjà configuré et packagé avec une application définie | À privilégier dès que l'application est disponible : l'intégration est bien supérieure |
| Webhook custom | Un webhook que tu configures toi-même, méthode et URL | Pour toutes les applications qui ne sont pas encore dans les app events |

Les nœuds que tu peux customiser en les connectant à d'autres applications, c'est ce qu'on appellera toujours des webhooks. C'est la partie qui demande le plus d'explication, donc on la prend maintenant.

---

## Le webhook : le paquet qui part quand il se passe quelque chose

Quand une application fait quelque chose, elle peut envoyer ce qu'on appelle un webhook. Par exemple, ton logiciel de compta reçoit une nouvelle transaction bancaire : à ce moment-là, il peut envoyer un webhook.

C'est une sorte de petit paquet qui va être envoyé à une adresse spécifique, l'adresse du webhook, avec des informations qui transitent.

  L'exemple bancaire, déroulé
  On crée un webhook dans notre logiciel de compta pour que, dès qu'il y ait une nouvelle transaction sur le compte bancaire, ça envoie tous les détails de la transaction directement à ce webhook. Ça envoie donc, à une adresse du type `https://ton-n8n.com/webhook/bank-automatisation`, une petite requête HTTP, un paquet qui va passer par internet avec un ensemble de données.

Les webhooks, globalement, c'est ce qui permet à l'ensemble du web de se connecter de manière programmatique dès qu'il se passe quelque chose quelque part. Ailleurs, il y a toujours un webhook qui a été envoyé pour lancer une fonction, pour lancer quelque chose, pour lancer une automatisation, et ainsi de suite.

Ces webhooks, tu les prends de deux façons.

  
    Le webhook nu
    C'est à toi de le configurer. Tu dis quelle est la méthode du webhook, ensuite tu prends ton URL et tu vas la copier-coller à l'endroit où tu crées le webhook, côté application.
  
  
    L'app event
    Tu le prends déjà configuré. Ils ont packagé un certain nombre de webhooks avec des applications déjà définies : un webhook au niveau des emails pour déclencher une action dès qu'un mail arrive, des webhooks avec différentes applications, un CRM par exemple.
  

Donc si tu commences une automatisation à partir d'une application déjà disponible dans les app events, tu vas privilégier les app events, parce que l'intégration est bien supérieure. Si par contre tu as un autre type de trigger, par exemple une application qui n'est pas encore dans les app events, alors tu peux simplement faire un webhook call customisé.

---

## L'exemple en prod : l'attestation de compétences

Pour te donner un exemple très concret, on a une automatisation en prod actuellement chez Perspectives qui fait la chose suivante.

Une fois que les membres ont fini le bootcamp, ils peuvent nous demander une attestation de compétences. Ils remplissent un formulaire, et nous, on reçoit leur demande dans une base de données NocoDB.

Ce qu'on fait ensuite : on regarde leur petite vidéo de candidature à l'attestation, et s'ils sont acceptés, on change une catégorie manuellement, on leur dit "OK, ils sont acceptés".

À ce moment-là, ce qu'on veut, c'est que tout se déclenche automatiquement, sans avoir à le faire manuellement et sans que l'IA ait à le faire à chaque fois, parce qu'on envoie souvent des diplômes.

  
    1. La génération du PDF
    Un PDF qui ressemble à un diplôme est généré.
  
  
    2. L'upload du PDF vers NocoDB
    Le fichier remonte dans la base.
  
  
    3. La mise à jour de NocoDB avec le PDF
    L'enregistrement porte maintenant le diplôme.
  
  
    4. L'envoi du diplôme à la personne
    Le PDF part par mail.
  

Il fallait bien connecter à un moment notre NocoDB avec notre système, et pour ça, on a effectivement utilisé un webhook. Le webhook accepte en mode POST : dès qu'on envoie concrètement un signal, un petit paquet en HTTP avec la méthode POST directement à cette URL, ça reçoit les données, les données se mettent en place, et ensuite on peut utiliser ces données dans la suite de l'automatisation.

Côté NocoDB, j'ai fait en sorte que dès que le record, donc l'objet, passe en mode accepté, ça envoie un webhook directement à cette URL. Et quand ça envoie un webhook à cette URL, tout le reste se déclenche.

Tu verras maintenant partout, dans toutes les applications que tu utilises, il y a toujours un onglet webhook, souvent dans l'onglet developer. Maintenant, tu sais à quoi ça sert.

Tu pourrais imaginer la même chose chez toi.

| Application source | Le déclenchement | Ce qui part derrière |
|---|---|---|
| Ton outil de vente, Stripe | Dès qu'une personne achète | Je lui donne accès à mon produit |
| Stripe | Dès que ça fait un mois qu'une personne a acheté | Je lui renvoie un message |
| Ton logiciel bancaire | Dès que je reçois une nouvelle transaction | J'envoie un message sur Telegram : prends une photo du justificatif de ce restaurant |

Tout ça va donc être initié souvent par des webhooks que tu vas mettre de manière custom. C'est vraiment la seule chose technique que tu as vraiment à apprendre à faire et à maîtriser, à part les app events qui sont déjà intégrés de base.

---

## Le bloc webhook, en détail

Plusieurs choses à noter sur le bloc webhook.

**Les méthodes.** Il y a plusieurs méthodes pour les faire : DELETE, GET, HEAD, PATCH, POST, PUT. Ce sont simplement des conventions différentes qui permettent de communiquer des informations différentes. C'est toujours très important que la méthode soit alignée de part et d'autre, c'est la seule manière que ça fonctionne.

**Les deux URLs.** Tu vas avoir deux URLs, la test URL et la production URL. Tu peux changer le path de l'URL directement dans le bloc.

  Le piège classique : rester en test URL
  La test URL, tu vas l'utiliser pour tester pendant que tu crées ton automatisation. Ensuite, il ne faudra pas oublier de changer le webhook du test à la production, pour être sûr que ça fonctionne en production par la suite. Si tu oublies de changer, il n'y aura tout simplement aucun événement qui arrivera à la production URL.

Le déroulé de construction est donc toujours le même.

| Étape | Ce que tu fais |
|---|---|
| 1 | Tu prends la test URL et tu la mets dans ton webhook côté application |
| 2 | Tu lances Test webhook dans n8n, ce qui te permet d'avoir les données qui arrivent |
| 3 | Tu épingles ces données pour les garder et les conserver pour la suite de l'automatisation |
| 4 | Tu bascules en production URL, de manière à ce que les prochaines exécutions arrivent en production et non en test |

  Pourquoi on épingle
  Les données du webhook arrivent une fois. En les épinglant, tu les gardes sous la main pour construire tous les blocs suivants sans avoir à redéclencher l'application source à chaque essai.

Tu verras ensuite les données des webhooks arriver, et l'output directement disponible. L'output, c'est ce qui va être transmis au bloc suivant de ton automatisation.

**L'authentification.** Un point extrêmement important sur les webhooks, pour finir là-dessus : il faut que ce soit authentifié.

  Un webhook nu est une porte ouverte
  Sinon, n'importe qui qui a l'URL du webhook peut t'envoyer des paquets avec la bonne méthode, et défoncer ton automatisation. Quelqu'un pourrait s'envoyer des diplômes, ou faire planter ton système parce qu'il enverrait énormément de requêtes à ce lien.

Pour que ce soit sécurisé, tu mets en place une authentification, pour qu'il y ait une clé privée échangée et une vérification cryptographique faite au moment où tu acceptes le webhook, pour le déchiffrer. De cette manière-là, tu sécurises ton automatisation.

Demande toujours à ton IA de le mettre en place. Souvent, elle va y penser, et c'est de toute façon la bonne pratique pour qu'au moins personne ne puisse accéder à ton webhook ou t'envoyer simplement trop d'informations en même temps.

Voilà pour la partie des triggers. Les triggers les plus fréquents que tu vas utiliser : le trigger webhook, l'app event parfois, et le schedule très souvent. Tous les jours à 7 heures, tu réponds au mail. Toutes les 10 minutes, tu réponds au mail. Toutes les semaines, tu fais un bilan de la semaine. Ce genre de choses que tu peux évidemment aller lancer comme ça, ou sinon avec les autres triggers que tu voudras.

---

## Les blocs d'action dans une application

Une fois que le trigger est fait, tu vas pouvoir mettre en place des blocs. Le bloc IA sera couvert en détail dans [[semaine-3-bloc-agent|la leçon sur le bloc Agent]]. Pour le reste, ça va vraiment être ton agent IA qui va te guider sur quel bloc utiliser.

Tu as d'abord des blocs qui sont déjà préconfigurés dans les applications : faire telle chose dans telle application. Si on reprend l'exemple de NocoDB, tu as des éléments déjà préconfigurés, par exemple créer une nouvelle ligne. Tu dis dans quelle base tu vas créer, dans quelle table, et tu vas créer de nouvelles entrées.

  Une automatisation hyper simple qui pourrait exister
  Dès qu'une personne remplit un formulaire, ça l'ajoute directement à la base de données avec le nom, le prénom et le reste, en mappant les différents champs du formulaire vers la base de données derrière. Et puis ensuite, ça envoie un mail à la personne, avec Mailgun ou simplement avec Gmail, pour lui dire merci beaucoup pour ton inscription, on te recontacte rapidement.

Ça, c'est pour les app actions, quand tu veux qu'il se passe des choses dans les applications déjà définies.

---

## Le bloc HTTP request, quand l'application n'est pas packagée

Souvent, tu vas avoir besoin de mettre en place quelque chose qui est de l'ordre d'une HTTP request, quelque chose qui n'a pas encore été configuré sous la forme d'une app package.

Le HTTP request va te permettre, avec une méthode et une URL, de faire quelque chose. Tu transmets un body ou des headers pour effectuer une action. En gros, tu fais un appel à une API, donc à un portail programmatique pour interagir avec une application.

Par exemple : dès que les personnes remplissent leur formulaire, ça leur envoie une facture. Ou bien tu peux interagir avec ton logiciel bancaire par l'API, en envoyant directement un appel HTTP à cette API.

Dans l'automatisation des attestations, j'ai trois blocs HTTP request, parce que je parle avec mon propre site, avec un truc programmatique sur mon site, pour générer justement le PDF. Et ensuite, je parle de manière programmatique à NocoDB.

  Quand ton IA sort des blocs préconfigurés
  Là, en l'occurrence, j'aurais pu utiliser le bloc NocoDB directement, sur update a record en remplissant les différentes actions. Mon IA a jugé plus rapide pour elle de programmer tout ça en blocs HTTP request. C'est souvent ce qu'elle fait : elle va te proposer des blocs HTTP request, des blocs d'extraction de données manuelles, des blocs de code manuel, elle va un peu sortir de ce qui est proposé de base, parce que c'est plus rapide pour elle de coder quelque chose qui est parfaitement efficace par rapport à l'usage que tu veux. En réalité, c'est très bien comme ça.

Donc tu la laisses faire. Tu la laisses faire, et tu comprends ce qui se passe à chaque bloc. Tu peux aussi demander à ton IA de te mettre des petits post-its à côté de chacun des blocs, pour que tu comprennes ce que fait concrètement chaque étape.

---

## Les blocs que tu as à ta disposition

Pour finir sur les blocs, voici la carte complète.

| Bloc | Ce qu'il fait |
|---|---|
| Bloc IA | On le verra dans la leçon sur le bloc Agent, ce sont les plus importants pour nous |
| Action dans une app | Si l'API est intégrée, c'est honnêtement la manière de faire l'intégration |
| Bloc code | Exécuter du code en JavaScript ou en Python à l'intérieur de la sandbox d'exécution, pour aller plus rapidement, par exemple du travail de comparaison ou du travail financier |
| HTTP request | L'appel à une API, quand l'application n'est pas packagée |
| Filtre | On filtre seulement si le statut est accepté, par exemple |
| Route | On route à tel endroit si une condition est respectée |
| Loop | Boucler sur des items. Si tu as cent emails à envoyer, tu fais une loop sur chaque item, ça va envoyer le mail petit à petit |
| Merge | Merger deux tableaux ensemble pour la suite de l'automatisation |
| Wait | Attendre une heure avant d'envoyer une relance, par exemple |

Tu peux aussi chaîner des workflows, en ayant comme trigger le déclenchement d'un autre workflow. Par exemple, si je vois que la personne a payé plus de mille euros, alors je l'envoie vers un autre workflow.

Encore une fois, c'est l'IA qui va mieux les connaître que toi. En fonction du workflow que tu fais, tu découvriras de nouveaux blocs, et tu apprendras à les utiliser en fonction.

---

## Comment on chaîne des blocs

Il nous reste maintenant à voir comment on chaîne des blocs.

Ce qu'il faut comprendre, c'est qu'un workflow, c'est un trigger, puis des actions, et ces actions sont connectées entre elles par cette petite flèche qui les relie. Une petite flèche ne fait rien en tant que telle : elle permet simplement aux deux blocs de communiquer, et il faut les brancher ensemble.

Pour les brancher, tu vas à chaque fois connecter l'output du bloc précédent avec l'input du bloc suivant.

  Le principe, en une phrase
  Tu connectes des inputs avec les paramètres du nœud, pour que le nœud transforme ces inputs en de nouveaux outputs, que ces outputs soient utilisés dans un nœud suivant, et ainsi de suite. C'est toujours une suite logique de nœuds qui transforment des inputs en outputs, et prennent ces outputs pour être retransformés par d'autres nœuds, jusqu'à ce que tu atteignes le résultat final.

---

## Le déroulé de construction, bloc par bloc

Prenons le bloc create a row, donc créer une ligne dans ma base de données. Je veux créer dans ma base un nouveau contact quand le webhook arrive.

Comment je fais ? Je dois mapper les données du bloc précédent avec le bloc actuel pour qu'il donne un output.

| Champ de la base | Ce que je mappe |
|---|---|
| Nom complet | Eliott M |
| Note interne | Son statut |
| Numéro de téléphone | Je ne l'ai pas ici |
| Email | Celui qui arrive du bloc précédent |
| Statut | En attente, ou onboarded |

Je peux mettre en place les autres champs suivants, puis je peux exécuter pour faire le test, justement sur ces données : est-ce que ça a réussi à créer l'élément en l'occurrence ? Oui. Là, je peux épingler ces données pour être sûr de les garder et de pouvoir les utiliser en test, justement pour continuer à construire mon workflow.

Et si je vais directement dans NocoDB, le champ est directement apparu. Le statut onboarded, l'email et le nom sont correctement arrivés, ce qui est absolument merveilleux.

Ensuite, je peux continuer à brancher un autre nœud derrière, par exemple un email, pour envoyer un mail à la personne et l'informer que c'est bon, elle est enregistrée.

| Paramètre du bloc mail | Ce que je mets |
|---|---|
| Destinataire | Je reprends l'email, depuis NocoDB ou bien depuis le webhook |
| Sujet | Je le customise en créant une expression : bonjour avec le prénom de la personne, puis l'objet, et accepté ou non |
| Corps du mail | Soit en expression, avec des variables à l'intérieur du message, soit en dur si tu veux envoyer le même message à tout le monde |
| Options | Ne pas donner l'attribution à n8n, pour ne pas indiquer que c'est n8n qui a envoyé le mail. Mettre en copie toi-même ou une autre personne |

N'hésite pas à aller voir dans les options : tu peux ajouter à chaque fois des propriétés.

Là, tu peux encore une fois exécuter le step. J'envoie les mails, on regarde s'ils s'envoient effectivement à mon adresse mail, et si je le reçois. En l'occurrence, ça a été sent.

Ensuite, je peux par exemple passer ce libellé de mail à un assistant IA suivant, qui va relire le mail. On peut imaginer ce qu'on veut. Je voulais surtout te montrer la mécanique de branchement.

---

## Le mapping, et le JSON derrière

Pour mapper ces différents éléments, tu vas voir que quand tu vas glisser les différents champs des nœuds du schéma vers le paramètre, ça va se transformer en JSON.

Le JSON, c'est le format qu'on utilise, c'est la structure de la donnée. Si on regarde concrètement le champ, il ressemble directement à ça, avec ses paramètres. Si tu prends par exemple le nom complet et que tu le déposes dans un paramètre, ce sera en fait une forme de JSON qui permet d'aller chercher la variable, et tu peux voir la prévisualisation de ce résultat juste à côté.

---

## Publier, puis monitorer

Une fois que tu as fini de créer ton workflow et que tu es satisfait, tu cliques directement sur Publish, tu mets le nom de version, par exemple V1 pour tests, et tu peux lancer la publication.

Une fois que le workflow est publié, ça va fonctionner. Dans la démo de la vidéo, ça ne marche pas, parce que j'ai repris un path qui était déjà utilisé pour le webhook, je voulais simplement déjà enregistrer.

Ensuite, tu pourras voir les premières exécutions en prod se faire : les exécutions tests ou les exécutions réelles. Et tu pourras à chaque fois monitorer.

| Ce que tu regardes | Ce que ça te donne |
|---|---|
| L'input du bloc | Ce qui est entré dans l'étape |
| La configuration | Ce qui s'est passé à ce moment-là dans le bloc |
| L'output | Ce qui en est sorti |
| Les logs | La vue en bas de l'écran, pour mieux créer ton automatisation |

Ça te permet d'être super précis dans ce qui s'est passé, de continuer à améliorer et à monitorer les différentes parties.

---

## Des exemples d'assemblages de blocs

Voici maintenant des exemples d'automatisation avec des assemblages de blocs, pour te rendre compte un peu de ce que ça peut faire.

**La veille documentaire, du déclaratif pur.** Tous les matins à telle heure, tu viens fetch les actualités, donc tu vas prendre l'API d'un endroit pour récupérer les articles, tu construis le dossier de veille avec du code custom, et puis tu envoies le dossier par mail. Voilà, des blocs enchaînés de manière très facile. C'est exactement le type de process dont on parlait dans [[semaine-3-pourquoi-automatiser|Pourquoi et quand automatiser]].

**La réunion qui se range toute seule.** Dès que la réunion se termine, donc là un webhook, par exemple dès qu'une réunion est terminée sur Fathom, ça transforme la réunion en fiche, ça reprend le transcript, ça range dans le coffre au bon endroit, et puis ça confirme la réception.

**Le paiement qui remplit la base et choisit sa branche.** Dès qu'il y a un paiement qui est fait, ça remplit ta base de contacts et ça décide de la bonne branche. Par exemple, un nouveau paiement supérieur à 1 000 euros : ça remplit la base, et ça te prévient en te disant attention, quelqu'un d'important t'a acheté un produit très cher, tu devrais regarder qui c'est et potentiellement lui envoyer un mail.

  L'assemblage de blocs, dans le détail
  On a un bloc webhook qui reçoit tous les paiements depuis Stripe : Stripe envoie dès qu'il y a un nouveau paiement. Puis ça filtre en fonction du champ montant, pour voir si le montant est plus grand que 1 000 euros. Si oui, ça passe par une branche, sinon ça passe par l'autre. D'un côté, ça ajoute le manual mapping et ça écrit dans la base, de l'autre ça te prévient directement.

**Le LLM bordé dans un flux déterministe.** Le flux décide, le LLM rédige. Chaque matin, il y a des règles qui se passent, et puis tu as le LLM qui rédige les choses spécifiques avec un prompt système très clair : rédige un court texte de relance pour tel contact, en français, qui dit ça, avec tel jour, tu ne décides d'aucune promesse. Et puis ensuite, le message est prêt à l'envoi et mis dans Gmail. Ça pourrait être une super automatisation aussi.

**Le bloc agent.** On va le voir en détail dans [[semaine-3-bloc-agent|la leçon dédiée]], donc je ne t'en dis pas trop. Il y a des agents assez simples, un agent hotline par exemple, et des agents beaucoup plus complexes, par exemple un agent personnel auquel tu peux parler sur WhatsApp, qui a différents outils, avec une mémoire et un modèle.

Dans les prochaines leçons, on branche le MCP pour que l'IA te construise les workflows, puis on voit comment gérer les blocs d'IA agentiques.

---

## Ce qu'il faut retenir

- Une automatisation est un ensemble d'étapes, les nœuds, qui amène à un résultat. Le premier nœud est toujours un trigger : manuel, schedule, formulaire ou message, app event, webhook custom. Les plus fréquents en pratique sont le webhook, le schedule très souvent, et l'app event parfois.
- Un webhook est un petit paquet HTTP envoyé à une adresse spécifique dès qu'une application fait quelque chose. Quand l'application existe dans les app events, tu prends l'app event, l'intégration est bien supérieure. Sinon tu configures un webhook custom, et c'est vraiment la seule chose technique que tu as à maîtriser.
- Sur le bloc webhook : la méthode doit être alignée des deux côtés, tu construis avec la test URL puis tu bascules en production URL sans oublier, tu épingles les données reçues pour continuer à construire, et tu mets toujours une authentification pour que personne ne puisse envoyer de paquets à ton URL.
- Les blocs à disposition : le bloc IA, l'action dans une app quand l'API est intégrée, le bloc code en JavaScript ou Python dans la sandbox, le HTTP request pour appeler une API non packagée, et les blocs de logique, filtre, route, loop, merge, wait. Tu peux aussi chaîner un workflow vers un autre workflow.
- On chaîne en connectant l'output du bloc précédent avec l'input du bloc suivant, en mappant les champs, ce qui produit une expression JSON avec sa prévisualisation. Chaque nœud transforme des inputs en outputs, jusqu'au résultat final.
- Ton IA sortira souvent des blocs préconfigurés pour aller vers du HTTP request, de l'extraction manuelle ou du code, parce que c'est plus rapide pour elle et parfaitement efficace. Tu la laisses faire, et tu comprends ce que fait chaque bloc.