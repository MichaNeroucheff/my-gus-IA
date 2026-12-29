*Vidéo issue de notre formation entreprise, celle qu'on donne aux team members des boîtes qu'on implémente. Quand tu entends « vous, team members » ou « votre implémenteur », transpose : l'implémenteur dans ta boîte, c'est toi.*

Des documents qui courent partout. Des comptes-rendus dont personne ne sait où est passée la dernière version. Des informations qu'on retrouve en fouillant des échanges de mails vieux de trois semaines. C'est le quotidien de la plupart des entreprises, et c'est exactement ce que le coffre d'entreprise vient remplacer.

Dans la leçon sur [[ambassadeur-comprendre-le-setup|le setup mis en place]], on a vu que la qualité de l'IA dépend de trois facteurs : le contexte qu'on lui donne, la puissance du modèle qu'on utilise, et les outils connectés à son environnement. De ces trois facteurs, le contexte est de loin le plus important. Une IA qui est dans votre contexte obtient des résultats ultra pertinents, du premier coup, au niveau de qualité que vous attendez sur le livrable.

Et il y a une bonne manière de structurer le contexte d'une entreprise, et une mauvaise. Cette leçon vous montre la bonne : les 3 couches qui composent un contexte, les critères qui font qu'il fonctionne, l'ontologie IPDRA qu'on utilise pour ranger les connaissances, à quoi ressemble le coffre en vrai, comment il est possédé et partagé, et comment on le maintient vivant sur le long terme. À la fin, vous saurez lire le coffre de votre entreprise, y ranger vos notes au bon endroit, et comprendre pourquoi il est structuré comme ça.

## Les 3 couches d'un contexte

Quand je parle de contexte, je parle en réalité de trois choses différentes qui existent en simultané.

  
    S
    Statique
    Le Business Brain, le second cerveau de l'entreprise. L'identité de la boîte, qui change lentement : projets, domaines, offres, vision, organigramme.
  
  
    D
    Dynamique
    Les bases vivantes, la donnée qui change en permanence : factures, devis, paiements, mails, comptes-rendus de réunion, projets vendus par client.
  
  
    P
    Process
    Les méthodes encodées : la façon dont la boîte fait ses devis, son onboarding, ses relances. Les skills que vous donnez à l'IA.
  

La couche statique, c'est le Business Brain. Il représente une vue holistique de tous les projets et de tous les domaines que l'entreprise porte : la documentation de tous les projets en cours, ceux qui vont apporter de la valeur ajoutée à l'entreprise, mais aussi tous les domaines de la boîte et comment ça marche dans chacun d'eux. Les offres, comment on les vend, l'organigramme, la vision, la weekly, la roadmap : tout est centralisé dans un Business Brain central. Quand vous dites à votre IA « j'aimerais bosser sur ce projet, pour ce client », elle va chercher directement au bon endroit toute la documentation qui existe autour de ce projet, de ce client, de cette offre. Elle est pertinente immédiatement, parce que la documentation est rangée correctement. Et c'est tout aussi clarifiant pour vous : une clarté absolue sur l'ensemble de la documentation, projet par projet, domaine par domaine, et un vrai déchargement de la charge mentale.

La couche dynamique, ce sont tous les flux d'information qui traversent votre entreprise. L'objectif est de structurer cette donnée pour que l'IA comprenne en un instant tous les flux et comment ils se rattachent à vos clients ou à vos missions. Un exemple concret : vous dites à l'IA « je vais travailler sur Amélie Dupont, je dois lui envoyer une proposition commerciale ». L'IA se dit « je vais chercher le contexte dynamique d'Amélie Dupont », fait une seule recherche dans les bases structurées, et accède à l'ensemble des factures éditées pour elle, aux dernières transcriptions des réunions que vous avez eues avec elle, aux échanges de mails avec elle et avec les autres collaborateurs de son entreprise, au statut du project management sur les projets et produits que vous lui avez vendus. Les dynamiques d'une entreprise, ce sont le plus souvent les clients, les entreprises, les projets, les factures : tout cela est structuré au niveau de l'entreprise pour que l'IA y ait accès.

La couche process, ce sont les fiches process. Maintenant que l'IA sait ce qu'on fait et qu'elle a accès à ce sur quoi on travaille, il faut qu'elle sache comment on fait les choses, pour produire des livrables du premier coup, de la bonne façon, avec vos méthodes. Pour ça, on documente tous les skills et toutes les méthodes que vous utilisez pour vos différentes tâches : on donne des compétences à l'IA. Et ce qui fait qu'une compétence marche, c'est qu'elle soit basée sur votre sensibilité et réalisée par le team member qui a la responsabilité de l'action. La leçon sur [[ambassadeur-importance-des-skills|l'importance des skills]] y est entièrement consacrée.

  Pourquoi les 3 couches comptent
  Un contexte à une seule couche est médiocre. Branchée sur les 3, l'IA produit comme vous, au lieu de produire comme Internet.

Ceci étant dit, la couche avec laquelle vous aurez le plus d'interactions au quotidien, c'est la couche statique, le Business Brain. Vous l'aurez sur votre ordinateur, ce sera un ensemble de notes, vous allez travailler dedans et vous y partager des notes. Il faut donc que vous compreniez comment il marche, comment il est structuré, et les prémisses qui ont mené à cette structure, pour que vous soyez en pleine maîtrise de ce contexte. C'est l'objet du reste de cette leçon.

## Les critères d'un bon contexte

Pourquoi a-t-on choisi de structurer le contexte de votre entreprise de cette manière ? Trois critères ont guidé la décision.

Premier critère : le contexte doit être holistique et à jour. Imaginez que vous demandiez à l'IA de travailler sur un projet, pour un client donné. Si le contexte est incomplet, par exemple parce que des choses se sont dites dans votre réunion de la semaine dernière sans être ajoutées au coffre, alors l'IA est en retard par rapport à votre niveau de connaissance. Elle commence à vous embêter avec des propositions à côté de la plaque. Vous commencez à travailler sans elle. Comme vous travaillez sans elle, elle reçoit encore moins d'informations nouvelles. Petit à petit, elle tombe en désuétude, et vous l'abandonnez.

  Le contexte prend du retard
  →
  l'IA devient moins pertinente
  →
  vous travaillez sans elle
  →
  elle reçoit encore moins d'infos
  →
  abandon

Pour qu'un système marche, il faut donc qu'il reste holistique : presque omniscient sur la boîte, et reflétant l'état réel d'aujourd'hui. Vous verrez dans la dernière partie de cette leçon que des routines s'en chargent, la weekly review et le /done de fin de conversation.

Deuxième critère : le contexte doit être intentionnel. Beaucoup de boîtes qui proposent d'implémenter l'IA créent un contexte pour l'IA seule : des systèmes compliqués, des bases de données vectorielles, pour essayer de faire en sorte que l'IA se souvienne de ce que vous lui avez dit. Je suis convaincu que cette approche échoue : l'IA se met à faire des hypothèses sur vous, sans le niveau de pertinence nécessaire pour des outputs réussis du premier coup, et vous n'y gagnez aucune clarté sur les projets que vous menez. Pour que ce soit vraiment efficace, il faut partir de l'intention de l'entreprise. Or c'est quoi, l'intention d'une entreprise ? Créer des projets à forte valeur ajoutée, et améliorer les process qui apportent déjà de la valeur dans ses domaines : l'acquisition, le delivery, et les autres. On crée donc une ontologie, une manière d'organiser les connaissances, alignée sur cette intention et sur les objectifs des humains dans l'entreprise. C'est pour ça que tous vos projets auront leur dossier, tous vos domaines auront leur dossier, et que le contexte est structuré autour de ça.

Troisième critère : le contexte doit être accessible à l'humain ET à l'IA. On prend le meilleur format des deux mondes, on le combine avec nos principes de résilience vus dans les vidéos précédentes, et on arrive à la meilleure solution technique du moment : l'ensemble des notes de l'entreprise, stockées sur le disque local de votre ordinateur. Aucune plateforme externe, aucun appel par Internet pour accéder à vos données. Un format universel, le plus low-tech possible, qui s'ouvre dans des milliers de logiciels dans le monde. Pour l'IA, c'est extraordinaire : elle est native pour travailler avec des documents, donc elle est chez elle dans vos fichiers, avec une puissance sans commune mesure avec les autres technologies. Et pour vous, c'est un contrôle et une souveraineté parfaite sur vos données.

  
    1
    Holistique et à jour
    Presque omniscient sur la boîte, et reflétant l'état réel d'aujourd'hui. Sinon, la spirale de l'abandon s'enclenche.
  
  
    2
    Intentionnel
    Orienté vers les outputs et l'amélioration des workflows qui produisent de la valeur. Une doc qui expire n'aide personne.
  
  
    3
    Humain ET IA
    Du markdown en local, l'IA ouverte à l'intérieur. Lisible par vous, exploitable par elle, souverain pour l'entreprise.
  

Voilà les trois critères d'un bon contexte. C'est pour ces raisons qu'on structure le contexte de cette manière, sur votre disque, plutôt que dans des bases de données externes, des Notion, des Odoo ou autres.

## IPDRA : ranger par utilité

Concrètement, quelle ontologie utilise-t-on pour stocker les connaissances ? La chose à comprendre, c'est qu'on sort de l'ancienne manière de stocker, celle qu'on a prise avec Word et consorts : le rangement par thématique. Le problème du rangement par thématique, c'est qu'il y a toujours plusieurs endroits possibles pour une même connaissance. Imaginez que vous vouliez ranger une vidéo de votre fille en plein spectacle de danse. Dossier famille ? Dossier enfants ? Dossier sport ? Dossier art ? Dossier 2026 ? Cinq dossiers différents, tous défendables, et dans six mois vous ne saurez plus lequel vous avez choisi.

Si on range par utilité, en revanche, on se pose une seule question : à quel moment est-ce que j'aimerais retomber sur cette connaissance ? Et là, tout change. Premier avantage : les dossiers deviennent mutuellement exclusifs. Il ne peut y avoir qu'un seul endroit pour une donnée, et on obtient une carte parfaite de l'entreprise. Second avantage : ça nous permet d'avancer sur tous nos projets et tous nos domaines en parallèle, on va voir pourquoi juste après.

  Concept clé
  On range par « à quoi ça sert ? ». La structure porte environ 70% de l'information utile, pour l'humain qui navigue comme pour l'IA qui lit.

Voici les cinq dossiers à votre disposition dans cette manière d'organiser les connaissances. Leurs initiales donnent son nom à la structure : IPDRA.

  
    I
    0 InboxL'endroit où arrive tout ce qui n'est pas encore traité ni rangé : vos notes de réunion, vos captures. Un skill dédié, l'inbox processor, re-range ensuite ces éléments dans le reste du contexte.
  
  
    P
    1 ProjetsTout ce qui a une fin. Un début, une fin, une roadmap pour aller de l'un à l'autre, un output défini. Exemple : un gros chantier pour améliorer le delivery. Quand c'est terminé, on archive.
  
  
    D
    2 DomainesLes aires de responsabilité permanentes de l'entreprise, qui ne finissent jamais : l'acquisition, le pilotage, les RH. Un contexte très important y vit, pour l'IA comme pour les humains.
  
  
    R
    3 RessourcesTout ce qui ne sert actuellement ni à un projet ni à un domaine, mais qui sera utile plus tard : infrastructure, références.
  
  
    A
    4 ArchiveTous les projets et domaines terminés. On y glisse ce qui est fini, et le coffre reste une carte de ce qui est vivant.
  

La distinction la plus importante de cette structure, c'est projet contre domaine, parce que c'est elle qui vous permettra de ranger vos propres notes et vos propres process au bon endroit. Un projet est temporaire : une deadline, un output défini, archivé quand c'est fini. Un domaine est permanent : une aire de responsabilité qui ne finit jamais. Dans le domaine Pilotage, par exemple, on trouve la vision, l'organigramme, les phases de business, les roadmaps : rien de tout ça n'aura jamais de deadline.

  Projet ou domaine ?
  Le test binaire : « ça a une fin ? ». Une fin, une deadline, un output défini : projet. Une responsabilité qui continue tant que la boîte existe : domaine.

L'intérêt de cette structure, c'est l'heuristique de décision qu'elle vous donne. Quand vous voulez ranger un fichier, vous vous demandez : est-ce que ça nous fait avancer sur un projet ? Oui ou non. Est-ce que ça nous fait avancer sur un domaine ? Oui ou non. Sinon, est-ce que c'est une ressource pour plus tard ? Oui ou non. Sinon, c'est l'archive. Un tri parfaitement clair, sans cas ambigu. Et l'avantage caché, c'est que ce tri nous donne un contexte holistique sur tous nos projets et tous nos domaines à la fois : chaque note rangée fait avancer, sans qu'on le sente, l'ensemble du système.

## À quoi ressemble le coffre d'entreprise

Votre coffre, votre contexte d'entreprise, votre Business Brain : les trois mots désignent la même chose, et elle ressemble à ça.

  Coffre d'entreprise/
  ├── 0 Inbox/capture rapide, temporaire
  ├── 1 Projets/ce qui a une fin
  ├── 2 Domaines/
  │   ├── Vision & Contexte/livré d'office
  │   ├── Pilotage/livré d'office
  │   └── Domaines métier/créés par le CEO, avec ses mots
  ├── 3 Ressources/infrastructure, process, références
  └── 4 Archive/ce qui est terminé

À l'intérieur de 2 Domaines, deux dossiers sont transversaux à toutes les entreprises, et donc livrés d'office. Vision & Contexte, d'abord : dès que l'IA cherche à comprendre la vision de l'entreprise ou son contexte de base, elle sait qu'elle retrouve tout à cet endroit, y compris l'organigramme. Pilotage, ensuite, parce que chaque entreprise a besoin d'être pilotée : les roadmaps, les revues hebdo, les cycles stratégiques y vivent. Le reste de Projets et de Domaines se remplit en fonction de votre entreprise : la personne en charge de l'équipe, ou le CEO, décharge son contexte pour que les premiers projets et domaines apparaissent, avec ses mots à lui, comptez 5 à 8 domaines métier pour une PME de 10. Ensuite, l'équipe prend le relais, et le responsable d'un domaine devient responsable du contexte de ce domaine : si une personne est responsable des RH, elle est responsable du dossier RH dans le coffre. Voilà comment la responsabilité est partagée à l'intérieur du coffre.

Pour mesurer à quel point les domaines changent d'une boîte à l'autre, voici deux entreprises avec le même squelette.

  
    
      Boîte de logistique
    
    
      1 Projets/
      ├── Migration de l'ERP
      └── Ouverture de l'entrepôt de Lyon
      2 Domaines/
      ├── Vision & Contexte
      ├── Pilotage
      ├── Achats & Fournisseurs
      ├── Entrepôt & Livraisons
      ├── Comptabilité
      └── Commercial
    
  
  
    
      Boîte de formation
    
    
      1 Projets/
      ├── Lancement de la cohorte de septembre
      └── Refonte du site
      2 Domaines/
      ├── Vision & Contexte
      ├── Pilotage
      ├── Contenu
      ├── Acquisition
      ├── Vente
      ├── Delivery
      └── Support
    
  

  Vision & Contexte et Pilotage sont communs à toutes les boîtes. Seuls les domaines métier, en bleu, changent. Votre entreprise n'aura évidemment aucun des domaines de la mienne, et c'est normal : chaque entreprise a des domaines complètement différents.

Pour que vous voyiez ce que ça donne rempli, je vous montre dans la vidéo le coffre de ma propre entreprise, celle qui fait de l'implémentation IA. Dans 1 Projets, tous les projets actuellement menés par l'équipe sont listés : une conférence qu'on donne bientôt, un bootcamp à faire prochainement, un festival qu'on organise, différents lancements, différents produits, et un projet de recrutement. Juste en dessous, tous les domaines : des produits qu'on améliore en continu, une casquette admin, le support, la veille. Des aires de responsabilité, sans début ni fin.

Ouvrons le projet « Recrutement été ». À l'intérieur, un dossier par profil qu'on recrute : les closers, les coachs. Toutes les réunions qu'on fait en équipe arrivent dans l'inbox, puis sont retriées dans le projet approprié : chaque entretien avec chaque candidat est donc rangé dans le dossier de son profil, avec nos réflexions et nos débriefs. Si dans notre weekly on dit une information qui concerne un de ces profils, une note s'ajoute au contexte de ce profil. Résultat : je demande à mon IA « j'aimerais avancer sur le recrutement de cet été, pour tel poste ». Elle comprend que c'est un projet en cours, trouve le dossier, se balade à l'intérieur, ouvre le dossier du closer, voit qu'il y a 5 transcriptions d'entretiens et les notes partagées, et me répond « je vois que tu as passé 5 entretiens, voilà ce qui s'est dit, est-ce que tu veux que je les analyse et que je te fasse un scoring ? ».

C'est ça qui est absolument merveilleux : l'IA devient comme une extension de vous-même et de votre entreprise, parce qu'elle a un contexte holistique sur tout ce qui s'y passe. L'exemple porte sur le recrutement, mais ce serait pareil avec n'importe quel autre projet : on parle du festival en réunion, une note de contexte s'ajoute au dossier du festival, et petit à petit le contexte devient parfaitement holistique et parfaitement orienté projet. Quand vous travaillez avec l'IA, c'est toujours pour avancer sur un projet, améliorer un domaine ou dérouler un process. L'ontologie est faite pour être intentionnelle : rien qu'en parcourant la structure des dossiers, l'IA comprend en un coup d'oeil tous vos projets en cours, tous vos domaines, et a un contexte parfait sur vous et sur l'entreprise.

## Un coffre possédé et partagé

L'objectif, c'est que l'ensemble de l'entreprise ait un socle unique. Tout le monde y mappe ses process, tout le monde entretient ce coffre, pour que les informations de tous les team members soient centralisées à un seul endroit. Il n'y a plus aucune rétention d'information chez l'un ou chez l'autre : si vous voulez une vue d'ensemble sur ce qui se passe dans un domaine ou sur un projet, vous l'avez, et l'IA l'a aussi.

La plupart des choses sont donc partagées en équipe. Trois cercles d'accès cohabitent.

  
    1
    Partagé équipe
    Le socle commun à tous : les projets, les domaines, les process. Le mode par défaut du coffre.
  
  
    2
    Restreint
    Les domaines sensibles, réservés aux team members concernés : finance, contrats, RH.
  
  
    3
    Privé individuel
    Vos dossiers à vous : des réflexions que vous ne voulez pas encore mettre dans le coffre, des skills uniquement pour vous.
  

Vous gardez donc toujours la capacité d'avoir des dossiers privés : des réflexions pas encore mûres pour le coffre d'entreprise, ou des compétences qui vous sont propres et n'ont pas vocation à être partagées avec le reste de la team. Différents niveaux de permission sur les domaines et les projets rendent tout ça possible.

  Possédé
  Le coffre, ce sont des fichiers markdown, exportables à tout moment, branchables sur n'importe quel modèle, aujourd'hui et dans 2 ans. On loue l'IA. On possède tout ce qui la rend puissante.

## Le maintien : un contexte vivant

Reste la question du critère numéro un : comment garder le contexte holistique et à jour dans la durée ? Parfait le jour de l'installation, un contexte ment 6 mois plus tard s'il n'a pas bougé. Un contexte figé devient faux, et une IA qui lit du faux produit du faux avec assurance. Trois mécanismes maintiennent le coffre vivant.

  
    Mécanisme 1
    Les rituels humains
    Les revues hebdomadaires : préparer votre call de weekly review, et au passage entretenir le contexte de l'entreprise.
  
  
    Mécanisme 2
    Le /done
    À la fin de chaque conversation avec l'IA. Le réflexe le plus important pour maintenir le contexte à jour.
  
  
    Mécanisme 3
    L'agent quotidien
    Un agent qui tourne en arrière-plan tous les jours et met à jour le coffre depuis les sources dynamiques.
  

Premier mécanisme, les rituels humains. Vous ferez des revues hebdomadaires, dans tous les cas pour préparer votre call de weekly review, mais aussi pour entretenir le contexte de votre entreprise. La leçon dédiée à la weekly review vous montre le rituel en démonstration.

Deuxième mécanisme, le skill done, et c'est le réflexe à prendre en priorité. À la fin de chacune de vos conversations avec l'IA, dans OpenCode V2, tapez @done, sélectionnez le skill proposé, puis envoyez. L'IA examine les informations utiles de la discussion et propose de mettre à jour le contexte. Le skill done fait partie des réflexes détaillés dans [[semaine-1-parler-a-lia|la leçon sur les 6 principes]].

Troisième mécanisme, l'agent quotidien. Un agent tourne en arrière-plan, tous les jours, pour mettre à jour les données depuis les sources dynamiques : votre Slack si vous en avez un, les échanges de mails entre équipes, et les autres flux de l'entreprise. Vous n'avez rien à faire, il travaille pour vous.

Avec ces trois mécanismes, la connaissance reste holistique : toutes les informations d'un projet dans son dossier de projet, toutes les informations d'un domaine dans son dossier de domaine, et tout parfaitement à jour. C'est à cette condition que l'IA devient vraiment cette extension de vous-même et de votre entreprise qu'on a vue dans la démonstration, pertinente sur absolument tous les besoins que vous lui confiez.

Et si certains éléments restent flous à ce stade, aucune inquiétude : quand vous installerez le contexte directement sur votre ordinateur, dans la leçon [[semaine-1-installation-technique|Installation des outils]], tout va s'éclairer. Vous pourrez commencer à jouer avec, et vous serez guidés dans l'installation dans tous les cas.

## Ce qu'il faut retenir

- Un bon contexte a 3 couches : statique (le Business Brain), dynamique (les flux de données), process (les méthodes encodées). Cette leçon s'est concentrée sur la couche statique, celle avec laquelle vous interagissez au quotidien.
- Les 3 critères d'un bon contexte : holistique et à jour (sinon la spirale de l'abandon s'enclenche), intentionnel (orienté projets et amélioration des workflows), bon pour l'humain ET pour l'IA (markdown en local, souverain).
- On range par utilité, avec l'ontologie IPDRA : Inbox, Projets, Domaines, Ressources, Archive. La structure porte environ 70% de l'information utile.
- Projet contre domaine, le test binaire : « ça a une fin ? ». C'est la clé pour ranger vos notes et vos process au bon endroit.
- La même structure vaut pour toutes les entreprises : Vision & Contexte et Pilotage sont livrés d'office, seuls les domaines métier changent, créés par le CEO avec ses mots.
- Le coffre est un socle unique, possédé et partagé : trois cercles d'accès, des fichiers markdown exportables, et un contexte maintenu vivant par les revues hebdo, le /done et l'agent quotidien.