*Vidéo issue de notre formation entreprise, celle qu'on donne aux team members des boîtes qu'on implémente. Quand tu entends « vous, team members » ou « votre implémenteur », transpose : l'implémenteur dans ta boîte, c'est toi.*

Des agents IA autonomes, des automatisations, des systèmes qui travaillent à votre place : le marché vous vend tout ça à longueur de journée. Et une question revient à chaque fois : concrètement, c'est quoi ? Quelle est la différence avec le ChatGPT que vous connaissez déjà ? La réponse courte va vous surprendre : l'agent le plus impressionnant du marché et la petite fenêtre de chat tournent sur le même moteur. Toute la différence se joue autour de ce moteur.

Dans cette leçon, je vous explique et je vous montre concrètement l'environnement IA qu'on met en place dans votre entreprise, brique par brique. Ce qu'on va voir, dans l'ordre : ce qu'est un modèle IA, ce qu'est un environnement, la bascule du chat vers l'agent, la connexion de vos outils, et enfin le lien entre cet environnement et votre contexte. Je termine en vous montrant tout ça en direct sur mon écran.

À la fin, vous saurez nommer chacune des briques du système installé chez vous. Et le marketing autour des agents IA ne vous impressionnera plus.

## Un modèle IA, c'est quoi à la base

Commençons par la base de la base. Un modèle IA, c'est un moteur qui génère du texte. L'architecture s'appelle un LLM, un large language model : c'est l'IA qu'on utilise pour réfléchir, celle dont tout le monde parle. Et elle a été entraînée pour une seule chose : prédire le mot suivant.

Son fonctionnement tient en une boucle. Le moteur regarde votre question et prédit le premier mot que vous aimeriez lire à la suite de cette question. Puis il prend votre question plus ce premier mot, et se demande quel serait le deuxième. Puis la question et les deux premiers mots pour le troisième. À chaque mot généré, l'entièreté du texte repasse dans le moteur pour produire le mot suivant. C'est juste ça, un modèle IA.

  
    Étape 1
    Le moteur lit votre question et prédit le premier mot de la réponse.
  
  
    Étape 2
    Il relit la question plus le mot 1, et prédit le mot 2.
  
  
    Étape 3
    La question plus les mots 1 et 2 : il prédit le mot 3.
  
  
    En boucle
    À chaque mot, tout le texte repasse dans le moteur.
  

Comment ce moteur est construit ? Purement et uniquement pendant l'entraînement, par des calculs mathématiques qui ajustent le modèle par rétropropagation pour qu'il apprenne à prédire de mieux en mieux. Une fois l'entraînement effectué, les poids sont figés et le modèle est publié. À ce moment-là, un modèle IA, c'est simplement un ensemble de matrices : des tableaux de chiffres. Imaginez des tableaux Excel remplis de nombres, qu'on appelle des poids dans le langage IA. Répondre, c'est multiplier ces chiffres entre eux, avec les chiffres qui représentent le mot en cours d'analyse, puis sortir une probabilité sur les quelque 200 000 mots du dictionnaire.

  Quel est le mot suivant ? La sortie du moteur, pour un exemple donné
  
    
      « modèle »45%
      
    
    
      « capacité »20%
      
    
    
      « banane »4%
      
    
  
  Le moteur affiche le token le plus probable, puis recommence pour le mot d'après.

Que de simples multiplications de nombres fassent émerger autant d'intelligence est complètement bluffant. C'est le même phénomène que dans le cerveau : plein de petits neurones très simples font émerger des capacités. Mais gardez la définition en tête : un modèle IA, c'est un moteur qui produit la probabilité du mot suivant. Point, c'est tout.

Depuis les premiers LLM, ce qu'ont fait les labos de recherche, c'est améliorer l'entraînement et grossir les modèles : plus de poids, plus de paramètres, des modèles plus gros globalement. Augmenter la taille améliore un petit peu les capacités de réflexion, le mot prédit est souvent plus pertinent. Ceci étant dit, le plus gros gain de performance de l'IA est venu d'ailleurs : de l'amélioration de l'environnement autour du modèle.

  Le modèle est une brique
  Le modèle est interchangeable : une brique parmi d'autres, et le système se construit autour. Chez vous, il a été choisi et scopé en amont avec le CEO, notamment pour le traitement de vos données.

## Un environnement, c'est quoi

Un environnement IA, c'est l'endroit dans lequel on ouvre le modèle. Et c'est lui qui donne au modèle plus ou moins de capacités.

Revenons au tout début des chatbots, celui que vous avez découvert avec ChatGPT. Vous posiez une question dans une petite fenêtre de chat, le modèle pouvait éventuellement faire une recherche sur internet (au tout début, même pas), et il vous donnait une réponse. Il y a environ deux ans, vous avez vu apparaître la réflexion : le modèle réfléchit aux étapes à suivre pour vous donner la bonne réponse, fait une ou deux recherches sur le web, puis répond.

  Vous posez une question
  →
  
    Modèle
    réflexion · recherche web
  
  →
  Une réponse rendue

Cet environnement est pauvre. On donne très peu d'outils au modèle : la seule chose qu'il peut faire, c'est réfléchir, chercher sur internet et vous répondre. On reste dans une dynamique de chatbot. Il vous donne du conseil, de l'analyse, et toute l'action reste pour vous : copier, coller, exécuter derrière.

Puis, à un moment, on a vu apparaître des environnements beaucoup plus capables pour ouvrir les modèles : Claude Code, Codex, OpenCode, et d'autres logiciels du même type. Le modèle, lui, ne change pas. C'est toujours la même chose, un moteur qui prédit le mot suivant. On l'ouvre simplement dans un environnement qui lui donne plus d'outils, donc plus de capacités.

  
    Environnement ouvert
    On peut y ouvrir n'importe quel modèle. L'entreprise garde la main sur le choix du modèle, aujourd'hui et demain. C'est ce qu'on recommande.
  
  
    Environnement fermé
    Lié à un seul modèle (Claude Code avec Claude, Codex avec ChatGPT). Plus simple, moins souple.
  

## La bascule du chat vers l'agent

À quoi ressemble un environnement riche ? Imaginez que le modèle est ouvert sur votre ordinateur, dans un dossier, et qu'il peut lancer des commandes dans votre terminal. Le terminal, c'est l'endroit où des commandes permettent de faire des dizaines d'actions sur votre machine : tout ce que vous pourriez faire par l'interface, vous pourriez le faire par la commande. Concrètement, l'IA peut donc lire tous vos fichiers d'un coup, faire une recherche dans vos fichiers, créer un PowerPoint directement sur votre ordinateur, écrire du code et l'exécuter pour, par exemple, ranger tous vos fichiers automatiquement.

  
    Terminal, commandes locales
    Accès au web
    Lire et écrire vos fichiers
  
  
    Environnement IA
    Modèle
    OpenCode, Claude Code, Codex...
  
  
    Faire des plans, des to-dos
    Vos outils connectés
    Exécuter et vérifier
  

On lui donne également un accès au web, et la capacité de lire et d'écrire dans vos fichiers. Et pour qu'elle puisse agir sur le long terme en autonomie, on lui donne la capacité de se faire des plans. Vous avez peut-être vu apparaître le mode plan : l'IA réfléchit à ce qu'elle va faire, se crée une liste de to-dos, puis la suit petit à petit. Comme ça, elle garde son objectif de base et travaille pendant longtemps sans qu'on lui donne de consigne. Aujourd'hui, si vous êtes très clair sur l'intention, que le plan est bon et assez long à exécuter, l'IA peut travailler quatre ou cinq heures d'affilée pour produire votre résultat.

On connecte enfin, dans cet environnement, vos outils : votre outil de mail, votre suite bureautique, votre outil de compta, votre CRM, votre project management. L'IA les utilise elle-même pour faire le travail, plutôt que de vous donner des conseils dans un chatbot. Elle peut également vérifier son propre travail et exécuter des programmes.

  La règle qui explique tout
  Plus l'environnement a de capacités, plus l'IA a d'agency : la capacité à s'organiser et à produire des résultats toute seule.

Et c'est là que j'aimerais casser un mythe, parce qu'on voit beaucoup de marketing mensonger autour des agents IA autonomes. C'est quoi, un agent IA ? Concrètement, c'est un modèle. Le modèle ne change pas, j'y reviens pour la vingtième fois : il prédit juste le mot suivant. On prend ce même modèle et on l'ouvre dans un environnement avec plus de capacités. Plus de capacités, ça donne plus d'agency. Et comme il a plus d'agency, on peut l'appeler agent IA : il fait des actions à votre place et exécute des choses. L'analogie qui résume la bascule : le chatbot est un consultant qui donne un avis, l'agent est un collaborateur qui fait le travail.

  
    Chatbot
    Il répond à une question, puis ça s'arrête.
  
  
    + outils
    L'agent fait le travail tout seul.
  
  
    + serveur
    Il tourne en autonomie, en continu.
  

Le niveau final, c'est l'automatisation. Prenez votre compta. La première fois que vous la faites avec votre IA, ça ne marche pas très bien. La deuxième fois, vous avez amélioré la méthode, et cette fois c'est très bien. Au bout de trois, quatre, cinq fois d'amélioration, votre IA produit le résultat parfaitement du premier coup. Alors pourquoi continuer à lancer le skill à la main pour lui demander de faire votre compta ? On peut simplement automatiser ce process : l'IA se lance toute seule tous les matins à 9 heures pour faire votre compta, ou une fois par mois pour envoyer vos déclarations. Sans vous, ou avec un simple contrôle de validation finale de votre part.

Il existe donc différents niveaux d'autonomie de l'IA, en fonction du contexte qu'on lui donne et surtout, surtout, de la méthode qu'on lui donne : est-ce que la fiche process, ce qu'on appelle le skill, est bonne ? On en revient à ce que je vous disais dans la leçon [[ambassadeur-implementer-lia|C'est quoi implémenter l'IA]]. On vous vend beaucoup de marketing sur ce sujet, mais finalement, c'est toujours une question d'environnement : quels outils l'IA a-t-elle à sa disposition, est-ce que le contexte est bon, est-ce que la méthode est bonne ? Voilà ce que c'est, un agent. J'espère vous avoir cassé quelques mythes, pour que vous compreniez de quoi il s'agit concrètement quand vous entendez ce mot.

## Connecter l'environnement à vos outils

Une fois cet environnement en place, on le personnalise. On le personnalise en connectant vos outils : ceux que vous utilisez déjà, plus certains nouveaux si un process en a besoin. Par exemple, si aujourd'hui vous faites votre prospection en trouvant à la main tous les gens que vous voulez prospecter, il serait probablement pertinent de donner à l'IA un outil de scraping, qui parcourt tout internet à la recherche de prospects pour vous. On connecte donc des outils nécessaires pour améliorer des process. Mais la plupart du temps, on commence d'abord par les outils que vous utilisez déjà, pour que l'IA puisse simplement faire le travail dedans. Et la quasi-totalité des logiciels que vous utilisez peuvent être connectés à l'IA de manière assez simple.

  
    1
    Vous dites à votre IA : « Connecte-moi l'outil X. »
  
  
    2
    Elle lit la note de l'outil dans l'Infrastructure du coffre, et le credential qui y est référencé.
  
  
    3
    Elle installe la connexion et la documente.
  

La mécanique est déjà prévue dans le système qu'on vous installe. Vous dites simplement à votre IA de se connecter à tel outil, et elle réussit à le faire directement : elle va chercher la note de cet outil dans l'Infrastructure du coffre, lit où vit la clé d'accès référencée, installe l'outil et documente ce qu'elle a fait. Le catalogue de ces outils a été préparé en amont par le CEO et l'implémenteur. Vous ferez la manipulation vous-même, avec vos propres outils, dans la leçon [[semaine-1-installer-outils-ia|Connecter ses outils]].

## Ouvrir l'IA dans le contexte

Récapitulons le puzzle. On a le modèle IA, qui prédit toujours le mot suivant. On l'a ouvert dans un environnement qui lui donne beaucoup de capacités, pour obtenir une IA dite agentique, qui peut faire du travail pour vous. Puis on a connecté à cet environnement, déjà très bien de base, tous les outils dans lesquels vous travaillez. La dernière chose à faire pour assembler l'entièreté du puzzle, c'est d'ouvrir cet environnement à l'intérieur de votre contexte.

Le contexte, c'est littéralement un dossier sur votre ordinateur. C'est aussi simple que ça : un dossier qui contient des notes. Et tout le schéma qu'on vient de construire, le modèle, l'environnement, les outils, on l'ouvre à l'intérieur de ce dossier qui contient les notes de votre entreprise. On ouvre l'IA à l'intérieur du contexte.

L'objectif à ce stade, c'est d'avoir le moins d'intermédiaires possible entre l'IA et le contexte, et de rendre ce contexte le plus souverain possible. Dès qu'on met un intermédiaire entre l'IA et les notes, Notion ou un autre logiciel, chaque lecture devient un appel API : l'IA appelle un service externe, attend la réponse du web, consomme beaucoup de tokens, et vous êtes moins souverain dans vos données parce qu'elles se baladent dans la nature. Ce qu'on veut, c'est le moins de friction possible : des commandes super simples, économes en tokens, exécutées en local à l'intérieur de votre ordinateur.

  
    Avec un intermédiaire
    
- Notion ou un autre logiciel entre l'IA et les notes
- Chaque lecture est un appel API vers un service externe
- Lent, douloureux, très coûteux en tokens
- Vos données se baladent dans la nature

  
  
    L'IA dans les fichiers
    
- De simples fichiers Markdown en local sur votre ordinateur
- Des commandes locales, rapides et économes en tokens
- Souverain : vos données restent chez vous
- Bon pour l'humain ET pour l'IA

  

C'est pour ça que vos notes sont dans le format le plus simple possible : le Markdown, du fichier texte. Vous savez ce qui se passe quand on essaye de convertir un document Word en Google Doc : la mise en forme saute, parce que ce sont des formats propriétaires, peu portables. On s'éloigne de ça. On donne à l'IA le format le plus simple possible, qui pourra surtout être lu par n'importe qui, avec n'importe quel logiciel, pour être le plus souverain et le plus résilient possible. Et ce format est bon pour l'humain autant que pour l'IA : vous lisez et écrivez au même endroit qu'elle.

## Sur mon écran : à quoi ça ressemble une fois installé

Pour mettre tout ça en perspective, la fin de la vidéo se passe en direct sur mon écran. Voici ce que vous y voyez, étape par étape, et ce que vous retrouverez chez vous une fois le système installé.

D'abord, un dossier sur mon ordinateur, en local, dans l'explorateur de fichiers : un dossier parmi d'autres. Dedans, dans les projets, je retrouve par exemple le projet de la certification, une formation que je suis en train de créer, avec tout mon contexte : des notes au format Markdown, enregistrées en local. C'est ce que vous aurez à terme sur votre ordinateur : le contexte de votre entreprise ressemblera à ça.

Ensuite, j'ouvre les mêmes fichiers par une autre interface : le logiciel de prise de notes. Même dossier, mêmes notes, au même endroit sur mon ordinateur ; on jongle simplement entre deux interfaces sur les mêmes fichiers. C'est là que vous passerez du temps à visualiser votre contexte, réfléchir, créer des plans, et prendre certaines notes directement.

Puis j'ouvre l'environnement IA à l'intérieur de ce dossier. L'interface est décidée avec la personne qui prend la prestation : parfois l'entreprise veut rester sur Claude, donc Claude Code ; parfois sur ChatGPT, donc Codex. Nous, on recommande les interfaces ouvertes, et je fais la démonstration avec OpenCode : une interface complètement ouverte, dans laquelle on peut mettre n'importe quel modèle, et qui donne les mêmes capacités que Claude Code ou Codex. Dans OpenCode, un projet est un dossier : j'ajoute un projet, j'ouvre le dossier de notes, et voilà. L'IA est ouverte à l'intérieur du contexte.

Je lance alors une session de discussion et je demande : fais-moi un récap de la note d'ébauche de plan pour le projet de certification. L'IA fait une recherche locale dans mes notes, lit mon fichier d'ébauche, et me rend sa réponse à partir du contexte. C'est très rapide et ça consomme peu de tokens, parce que tout se passe en local, avec des capacités proches de ses capacités d'origine. C'est en se baladant dans le contexte, exactement comme nous on se balade dans le dossier, qu'elle arrive à être pertinente sur tous les projets et tous les domaines de l'entreprise.

Deux détails encore. Sur le côté, tous les outils que j'utilise au quotidien sont connectés et à disposition de l'IA : mes messages, mes mails, la génération d'images, la recherche web, les dashboards, mes lectures. Et je peux choisir un modèle différent selon le niveau de confidentialité voulu : dans la démonstration, j'utilise un modèle open source en ZDR, zero data retention, ce qui veut dire que mes données sont entièrement privées et effacées après le traitement de ma réponse.

  Le détail qui compte : la souveraineté
  Je pourrais ouvrir exactement le même projet dans Claude Code ou dans Codex. On ne dépend ni d'un fournisseur de modèle ni d'une application, parce que tout est en local, dans un format universel. Le contexte appartient à l'entreprise, en dehors de tout outil.

Grâce à ce montage, l'IA est à la fois ultra puissante, parce qu'elle est connectée partout, et super pertinente, parce qu'elle a accès à tout votre contexte. La structure de ce contexte, ses trois couches statique, dynamique et process, c'est l'objet de la prochaine leçon : [[ambassadeur-structurer-le-contexte|Comment on structure le contexte]].

## Ce qu'il faut retenir

- Un modèle IA reste toujours un moteur qui prédit le mot suivant : des matrices de poids figés qui sortent une probabilité sur les 200 000 mots du dictionnaire. C'est une brique interchangeable, choisie et scopée en amont avec le CEO.
- L'environnement est l'endroit où on ouvre le modèle, et c'est lui qui donne les capacités : réfléchir, aller sur le web, lire et écrire des fichiers, exécuter, accéder à des outils, se faire des plans. Il est ouvert (n'importe quel modèle dedans) ou fermé (lié à un seul).
- Un agent est un modèle à qui on donne plus d'outils. Plus de capacités, c'est plus d'agency : la capacité à s'organiser et à produire des résultats tout seul. Le chatbot est un consultant qui donne un avis, l'agent un collaborateur qui fait le travail.
- Le niveau final est l'automatisation : quand la méthode est rodée après plusieurs itérations, le process se lance tout seul, avec au plus un contrôle de validation finale. Le niveau d'autonomie dépend du contexte et surtout de la qualité de la méthode.
- On connecte vos outils existants (mail, bureautique, compta, CRM, project management) via le catalogue préparé en amont dans l'Infrastructure du coffre, en demandant simplement à l'IA de le faire.
- L'IA s'ouvre à l'intérieur du contexte : un dossier de fichiers Markdown en local, sans intermédiaire, pour être le plus performant et le plus souverain possible.