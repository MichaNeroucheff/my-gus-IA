*Si tu préfères le format vidéo, la première partie de ma revue d'actu (jusqu'à 18 minutes environ) présente Jev et montre le workflow de support client qui l'utilise en production. C'est le meilleur moyen de voir un exemple concret. Ensuite, ou à la place, lis la leçon : toute la théorie est dessous, et elle va plus loin que la vidéo.*

Tu sais maintenant construire une automatisation dans n8n, et tu sais poser un bloc Agent au milieu. Cette leçon traite du problème que tu vas rencontrer dès qu'une automatisation avec de l'IA doit tourner en production, sans quelqu'un derrière pour corriger : elle n'est pas fiable. On va voir pourquoi, ce qu'on fait à la place, et une nouvelle famille de modèles qui rend ça beaucoup plus simple : les modèles de décision, dont Jev est le plus connu.

---

## Le problème : on laisse le LLM tout faire

La manière la plus naturelle de mettre de l'IA dans une automatisation, c'est de tout confier à un agent. Un événement arrive, on le donne à un LLM, on lui branche des outils, et on lui demande de se débrouiller.

C'est exactement comme ça que fonctionnait mon premier workflow de support client. Un mail arrivait, il était envoyé à un modèle (un DeepSeek ou équivalent). Ce modèle avait accès à des outils : un pour voir les accès du client, un pour voir ses factures, un pour lire le site, un pour lire le contenu des cours. Il cherchait ce dont il avait besoin, puis il rédigeait un brouillon de réponse.

  L'automatisation « tout agent »
  
    
      Un mail arrive
    
    →
    
      Un LLM avec des outils
      Il comprend, il cherche, il décide, il applique les règles, il rédige. Tout en même temps.
      
        Accès
        Factures
        Site web
        Contenu des cours
      
    
    →
    
      Un brouillon
    
  

Même en affinant le prompt de plus en plus, 30 à 40 % des brouillons restaient à retoucher. Le modèle hallucinait un peu, écrivait parfois une phrase qu'on ne voulait surtout pas qu'il écrive, n'appliquait pas les politiques de façon constante, et ne tenait pas toujours le bon style.

Ce n'est pas une question de prompt mal écrit. Un LLM, c'est une prédiction statistique du mot suivant. Il n'y a rien de vérifiable dedans. Quand tu lui demandes de comprendre la situation, de choisir quoi faire, de respecter des règles et de rédiger dans la même foulée, chacune de ces étapes peut dérailler, et tu ne sais pas laquelle a déraillé.

Et plus tu lui donnes de règles, pire c'est. Dans notre support, on a aujourd'hui 110 politiques : la garantie de 60 jours, le droit de rétractation de 14 jours, les règles sur les accès, sur les reports de cohorte, et ainsi de suite. Donner ce tableau à un LLM en lui disant « parcours-le et trouve ce qui correspond à la demande », c'est au moins 10 % des cas où il fait n'importe quoi.

  Pourquoi ça bloque la mise en production
  Pour toi, à titre perso, 10 % d'erreurs se rattrapent : tu relis. Pour une entreprise qui veut un retour sur investissement sans abîmer son image, ce n'est pas acceptable. Il suffit de 2 % de réponses complètement délirantes envoyées à des clients pour que l'automatisation coûte plus qu'elle ne rapporte.

---

## L'autre extrême : le déterminisme bête

Le réflexe inverse, c'est de tout faire en code. Un logiciel classique ne connaît que des oui et des non : si le mail contient le mot « remboursement », on route vers l'équipe remboursement.

C'est parfaitement fiable, au sens où le code fera toujours la même chose. Mais il est aveugle. « Je souhaite mettre un terme à mon abonnement » ne contient pas le mot remboursement. « Toujours pas de réponse ?? » ne dit rien de la demande d'origine. Une catégorisation par mots-clés passe à côté du sens, et elle n'est pas fiable non plus, pour la raison inverse.

  Deux extrêmes, deux défauts
  
    
      Le code pur
      Toujours le même résultat, vérifiable, gratuit.
      Mais il ne comprend rien à la situation.
    
    
      Le neuro-symbolique
      L'IA perçoit la situation, le code décide et exécute.
      Ce qu'on cherche.
    
    
      Le LLM qui fait tout
      Il comprend tout, il s'adapte à tout.
      Mais on ne sait jamais ce qu'il va faire.
    
  

On veut du déterminisme, mais pas un déterminisme bête. Parfois, il faut de la décision et de la perception : comprendre ce que veut vraiment la personne, à quel point elle est frustrée, quelle règle s'applique à son cas.

---

## Le principe neuro-symbolique

C'est ce qu'on appelle l'approche neuro-symbolique de l'IA. On sépare deux fonctions et on donne chacune à l'outil qui la fait bien.

  
    N
    Neuro : la perception
    Lire un texte en langage naturel et comprendre la situation : l'intention, le ton, l'urgence, ce qui est pertinent. C'est ce que les réseaux de neurones font mieux que n'importe quel code.
  
  
    S
    Symbolique : la logique
    Appliquer des règles explicites, arbitrer, vérifier, exécuter. Une partie extrêmement fiable, qui fait toujours la même chose et dont on peut lire chaque décision.
  

La perception, tu la laisses à l'IA. Ensuite, tu as une partie déterministe, symbolique, qui vérifie et qui arbitre. Le problème, jusqu'ici, c'était le pont entre les deux : pour que du code puisse reprendre la main après la perception, il faut que l'IA rende sa compréhension sous une forme que le code sait lire. Avec un LLM, tu peux demander un output structuré (on l'a vu avec *Require Specific Output Format* dans [[semaine-3-bloc-agent|le bloc Agent]]), mais tu restes sur un modèle qui génère du texte, qui coûte cher à chaque appel, et qui peut toujours inventer.

C'est exactement ce pont que viennent combler les modèles de décision.

---

## Les modèles de décision : Jev

Jev est un modèle sorti par Type Safe AI, une boîte de San Francisco qui a levé 40 millions de dollars pour le construire. Ils l'appellent un *System One model* : une classe de modèle faite pour prendre des décisions rapides et structurées, directement utilisables par du logiciel. On parle aussi de *decision APIs*.

Sa particularité : il ne sait pas écrire une seule phrase. Il a été conçu pour un seul usage, faire des choix.

Tu lui donnes deux choses en langage naturel :

- **le state** : le contexte sur lequel il doit réfléchir (un mail, l'historique du client, ce que tu veux) ;
- **les questions** : ce que tu veux savoir, avec pour chacune les options possibles et leur définition.

Il lit tout, et il te rend une réponse structurée par question, que ton code peut lire directement pour continuer le workflow.

  Ce qui entre, ce qui sort
  
    
      
        State
        Le mail d'un client qui n'arrive plus à accéder à la plateforme
      
      
        Questions
        Vers quelle équipe router ? · Niveau de frustration ? · Est-ce urgent ?
      
    
    →
    
      
        Jev
        ≈ 1 seconde
      
    
    →
    
      
        équipe"acces"
      
      
        frustrationélevée
      
      
        urgent ?plutôt oui
      
      Du JSON, que le code lit directement
    
  

### Les trois types de réponse

Chaque question que tu poses est d'un des trois types suivants.

  
    choice
    Un choix
    Une option parmi une liste que tu définis.
    Quelle est l'intention ? → remboursement
  
  
    score
    Un score
    Un niveau sur une échelle dont tu décris chaque palier.
    Niveau de frustration ? → « légèrement contrarié »
  
  
    noul
    Un oui ou non, en probabilité
    Une probabilité entre 0 et 1 que la réponse soit oui.
    La demande est-elle claire ? → proche de 1
  

Le noul est le plus précieux pour arbitrer : comme tu as une probabilité et pas seulement un oui ou un non, c'est ton code qui décide du seuil. Tu peux dire « au-dessus de 0,5, on considère que c'est oui », ou être beaucoup plus exigeant sur une décision sensible.

### Pourquoi c'est plus rapide, moins cher et plus fiable

Selon les chiffres annoncés par Type Safe AI (des benchmarks qu'ils ont faits eux-mêmes, donc à prendre comme tels), sur ce type de tâche, Jev est de 20 à 200 fois plus rapide et de 40 à 400 fois moins cher qu'un modèle frontière. Ça tient à la façon dont il fonctionne.

| | Un LLM | Un modèle de décision |
|---|---|---|
| Ce qu'il produit | Du texte, mot après mot | Une réponse structurée par question |
| Comment il lit | Il lit, puis génère sa réponse token par token | Il lit tout le contexte en une passe, et traite toutes les questions en parallèle |
| Ce que tu paies | Les tokens d'entrée et les tokens de réponse | Essentiellement la lecture : il n'y a pas de texte de réponse à facturer |
| Le risque | Il peut inventer, sortir du format, dériver | La réponse est forcément une des options que tu as définies |
| Contexte d'entrée | Variable selon le modèle | Jusqu'à 32 000 tokens de state et de questions |

Dans notre support, qualifier un mail coûte de l'ordre d'un millième de centime. Le même travail confié à un LLM coûterait environ un dixième de centime : on est sur un rapport de l'ordre de 100.

La fiabilité vient du fait qu'il ne peut répondre qu'avec ce que tu as prévu. Il n'a pas de phrase à écrire, donc pas de phrase à halluciner.

---

## Sous le capot : rien de magique

Ça vaut le coup de comprendre comment ce type de modèle est construit, parce que ça te dit à quoi il sert, et que tu n'es pas obligé de dépendre de Jev.

Les LLM comme ChatGPT ou Claude sont des transformers dits *decoder only*. On les entraîne à prédire le mot suivant : on leur donne le début d'une phrase, on cache la suite, ils doivent deviner. C'est cet apprentissage qui leur a fait apprendre le vocabulaire, la grammaire, la logique. Ils sont faits pour générer.

Il existe une autre famille, les transformers *encoder only*, dont le fondateur est BERT, sorti en 2018. On les entraîne en masquant des mots au hasard au milieu d'une phrase, et le modèle a le droit de lire ce qu'il y a avant et après le mot caché. Il ne sait pas bien générer la suite d'un texte, mais il encode beaucoup mieux le sens global d'un document, en une seule lecture. Ces modèles, plus petits et moins chers à faire tourner, sont excellents pour ranger un texte dans une catégorie.

  
    Decoder only · les LLM
    
      Je
      voudrais
      être
      ?
    
    Il ne voit que ce qui précède et devine le mot suivant. Fait pour générer.
  
  
    Encoder only · type BERT
    
      Je
      voudrais
      ?
      mon
      argent
    
    Il lit avant et après le mot caché. Fait pour comprendre le sens et classer.
  

Les modèles de type BERT avaient un gros défaut : pour un nouveau cas d'usage (classer des textes juridiques au lieu de fiches de compta, par exemple), il fallait les réentraîner avec des exemples. Un marteau pour un seul clou.

Type Safe AI n'a publié ni papier, ni poids, ni architecture. Mais vu d'où ils viennent, et vu la quantité de clones open source sortis dans les jours qui ont suivi (une page Hugging Face en recense déjà des dizaines), on sait à peu près ce qu'ils ont fait. Deux chemins sont possibles :

1. **Un encoder de type BERT** à qui on fait prédire quelques tokens masqués, placés là où doivent aller les réponses. La probabilité de chaque token devient la réponse structurée. C'est à mon avis le chemin le plus probable.
2. **Un petit LLM qu'on arrête avant qu'il écrive.** On lui fait lire toute la question, on le stoppe juste avant son premier token de réponse, et on lit la répartition des probabilités qu'il aurait données à chaque option. C'est la voie qu'ont prise plusieurs clones open source.

Ce qu'ils apportent réellement, ce sont quatre choses :

  
    Aucun réentraînement
    Les questions, les options et leur définition sont données dans la requête, en langage naturel. Tu l'utilises comme un LLM.
  
  
    Une grande fenêtre d'entrée
    Jusqu'à 32 000 tokens pour décrire la situation, les questions et les options.
  
  
    Un calcul en parallèle
    Le texte est lu d'un coup et toutes les questions sont traitées en même temps. D'où la vitesse et le prix.
  
  
    Des probabilités honnêtes
    Un modèle spécialisé finit souvent par répondre 0 ou 1. Ici, les probabilités sont entraînées pour refléter le vrai degré de certitude.
  

Techniquement, ce n'est donc pas une révolution. Dire que Jev, c'est juste BERT, c'est un peu comme dire que Dropbox, c'est juste un serveur FTP : la valeur est dans le packaging, la simplicité, le prix, le fait que ça marche dès le premier jour. Retiens surtout l'idée : il existe maintenant des modèles de décision faciles à utiliser, et si demain un clone open source fait mieux, tu changes de modèle sans changer ton architecture.

---

## Le motif : percevoir, arbitrer, exécuter

Voilà ce que ça change concrètement dans la manière de construire une automatisation. Au lieu d'un agent qui fait tout, tu enchaînes trois étapes, et chacune est confiée à ce qui la fait le mieux.

  Une automatisation perceptive
  
    
      1 · Percevoir
      Le modèle de décision
      Lit la situation et répond à des questions fermées : quelle intention, quel niveau d'urgence, quelle règle s'applique.
    
    →
    
      2 · Arbitrer
      Le code
      Lit les réponses et décide, avec des règles explicites et des seuils : quelle branche, quelle politique, faut-il un humain.
    
    →
    
      3 · Exécuter
      Des workflows de code
      Router, mettre à jour une base, créer un brouillon, notifier. Toujours de la même façon.
    
  

C'est ce qui te permet de construire des automatisations intelligentes, perceptives, là où ce n'était pas possible avant : soit tu avais un code fiable mais aveugle, soit un agent intelligent mais imprévisible. Tu as maintenant la compréhension d'un modèle de langage avec un output contrôlé, qui n'hallucinera pas, sur des briques qui coûtent presque rien.

Et le LLM qui génère du texte garde sa place : il intervient à la fin, quand il faut rédiger ou créer, une fois que toutes les décisions ont été prises.

---

## Un exemple complet : notre support client

Voici le workflow qui rédige les brouillons de réponse au support client d'Audeon, tel qu'il tourne en production dans n8n. Il a l'air complexe, il est en réalité simple : chaque bloc fait une seule chose.

  
    Jev (perception)
    Code (déterministe)
    LLM (rédaction)
    Humain
  
  
    
      1
      Assembler le contexteLe mail, ses accès, ses paiements, tous les mails qu'il a déjà envoyés au support. Un seul document.
    
    
      2
      Jev n°1 : qualifier la demandeIntention (choice), urgence et frustration (score), demande claire, question produit, attend une réponse (noul).
    
    
      3
      Présélectionner les politiques et les connaissancesDu code pur : à partir de l'intention, on ne garde que les politiques et les connaissances de la bonne catégorie.
    
    
      4
      Jev n°2 : choisir les bonnes règlesUn score de pertinence pour chaque politique candidate. Le code garde celles qui passent le seuil.
    
    
      5
      Le LLM rédige, sans outilsIl reçoit un prompt fermé : les règles de style, la demande, les politiques retenues, le contexte vérifié. Il n'a rien à chercher ni à décider.
    
    
      6
      Garde-fous en codePas d'emoji, pas de tiret long, la bonne signature… Tout ce qui peut être vérifié par du code l'est.
    
    
      7
      Jev n°3 : vérifier le brouillonPour chaque politique : le brouillon la respecte-t-il ? Aucune promesse qu'on ne peut pas tenir, aucune donnée personnelle.
    
    
      8
      
        La gate : le code décide
        
          Tout passe → brouillon créé dans Gmail
          Un échec → nouvelle rédaction avec le motif, 2 tours maximum
          Toujours un échec → la main passe à un humain
        
      
    
  

### On suit un mail de bout en bout

Prenons une demande simple : « Bonjour, je vous écris concernant mon inscription au bootcamp. Après réflexion, je préfère finalement ne pas poursuivre le programme et souhaite profiter du délai de 14 jours pour demander le remboursement de mon inscription. »

**Jev n°1 qualifie la demande.** Voici une partie des questions qu'on lui pose, telles qu'elles sont écrites dans le workflow :

```json
"intention": {
  "type": "choice",
  "instructions": "Quelle est l'intention principale du dernier message de l'expéditeur, lu à la lumière du fil précédent ?",
  "criteria": {
    "acces": "Accès ou connexion : n'arrive pas à se connecter, mot de passe, accès à la plateforme… Pas pour : un bug d'outil pendant la formation (technique).",
    "remboursement": "Remboursement, annulation, résiliation, désinscription… Pas pour : un simple report vers une autre cohorte (programme).",
    "paiement": "Problème ou question de paiement : échec, prélèvement inattendu, échéancier…",
    "…": "…"
  }
},
"urgence": {
  "type": "score",
  "instructions": "Quel est le niveau d'urgence apparent du dernier message ?",
  "criteria": [
    "Calme, sans urgence particulière",
    "Demande normale, à traiter dans la journée",
    "Demande pressante ou relance d'un message resté sans réponse",
    "Urgence exprimée explicitement, client bloqué ou échéance imminente"
  ]
}
```

Il répond : intention **remboursement**, urgence au niveau **calme**, demande **claire**, pas une question sur le produit, et elle **attend une réponse**. Pour un coût d'environ un millième de centime.

**Le code présélectionne.** Nos politiques vivent dans une table. Chacune a un identifiant (par exemple *garantie bootcamp 60 jours*, *rétractation 14 jours*, *bootcamp hors délai*), une catégorie, une condition d'application et la règle à suivre. Puisque l'intention est un remboursement, le code ne garde que les politiques et les connaissances de cette catégorie. C'est ce filtre qui évite de mettre les 110 politiques devant un modèle.

**Jev n°2 choisit les règles.** On lui donne les candidates et il donne un score par politique :

  
    Rétractation 14 jours
    
    0,91
  
  
    Modalités bancaires du remboursement
    
    élevé
  
  
    Garantie 60 jours
    
    bas
  

La rétractation de 14 jours est la bonne règle, la garantie de 60 jours ne s'applique pas puisque la première est plus pertinente. Coût : de l'ordre d'un centième de centime.

**Le LLM rédige.** À ce moment-là, toutes les décisions sont prises : on sait quelles politiques appliquer et on a tout le contexte de la personne. Le LLM n'a pas d'outils, il ne peut donc pas aller chercher une mauvaise information ni prendre une mauvaise décision. Il reçoit un prompt complètement déterminé (« tu es l'équipe Audeon et tu vas écrire le message final », les règles de style, la demande, les politiques retenues) et il rédige. Le brouillon confirme le remboursement sur le moyen de paiement sous 2 à 5 jours selon la banque, l'annulation des mensualités restantes et le retrait des accès, et demande ce qui a motivé la décision.

**La vérification.** Les garde-fous en code passent. Jev n°3 vérifie que chaque politique est respectée, qu'il n'y a pas de promesse qu'on ne peut pas tenir et pas de donnée personnelle. Tout est au-dessus du seuil : le brouillon est créé dans Gmail. Une personne de l'équipe le relit, fait l'action technique et l'envoie.

  Ce que Jev ne peut pas garantir, le code le garantit
  C'est la règle qu'on s'est donnée en construisant ce workflow. Tout ce qui se vérifie mécaniquement (un emoji, une signature, un format) est vérifié par du code. Jev ne sert que pour ce qui demande de comprendre. Et si le validateur ne répond pas, on ne laisse rien passer sans contrôle : le brouillon part chez un humain.

### Le résultat

J'ai refait passer les 200 derniers mails reçus dans les deux versions du workflow.

  
    L'ancien workflow · tout agent
    ~60 %
    de réponses que j'aurais validées selon nos politiques
  
  
    Le nouveau · neuro-symbolique
    97 %
    de réponses valides
  

Ça reste un brouillon relu par quelqu'un, mais c'est déjà énorme.

---

## Un deuxième usage : surveiller les actions d'un agent

Le même principe s'applique à ton propre agent, dans OpenCode, Claude Code ou Codex. À chaque fois que l'IA fait quelque chose (écrire un fichier, lancer une commande), elle fait ce qu'on appelle un *tool call*. Selon tes permissions, tu dois l'accepter à la main ou il passe tout seul. En pratique, la plupart d'entre nous finissent par tout autoriser, parce qu'on n'a pas envie de passer la journée à cliquer sur « accepter ».

Le problème : l'IA n'est pas garantie de respecter les consignes que tu lui as données dans le texte, que ce soit dans le prompt ou dans ton AGENTS.md. Si tu ajoutes un appel à un modèle de décision à chaque tool call, tu peux vérifier que l'action respecte tes règles avant qu'elle ne s'exécute.

  Un harnais symbolique autour de l'agent
  
    
      L'agent veut agir
      Tool call : écrire dans une note du coffre
    
    →
    
      Modèle de décision
      Politique : « tu n'écris pas dans les notes sans demande explicite ». La demande était-elle explicite ?
    
    →
    
      Oui → le tool call s'exécute
      Non → refusé, et on rappelle à l'agent la règle qu'il allait enfreindre
    
  

C'est une manière de mettre un agent dans un bac à sable avec des règles qui sont réellement appliquées, au lieu d'espérer qu'il les respecte.

---

## Quand utiliser un modèle de décision

| Situation | Ce qu'on fait |
|---|---|
| Une automatisation avec de l'IA doit tourner en production | Oui : la perception passe par un modèle de décision, le reste en code |
| Router, trier, prioriser des demandes entrantes | Oui : choice pour la catégorie, score pour l'urgence |
| Choisir la bonne règle parmi beaucoup de règles | Oui : un filtre en code, puis un score par règle candidate |
| Vérifier qu'un texte produit par un LLM respecte tes règles | Oui : un noul par règle, le seuil est décidé dans le code |
| Contrôler les actions d'un agent | Oui : un appel au moment du tool call |
| Rendre un logiciel plus intelligent sans mettre un LLM au milieu | Oui |
| Rédiger un texte, créer, reformuler | Non : c'est le rôle du LLM, en fin de chaîne |
| Vérifier une chose qui se vérifie mécaniquement (format, mot interdit, signature) | Non : du code suffit, et il est gratuit |

### Bien écrire ses questions

La qualité de la réponse dépend de la façon dont tu définis tes options, exactement comme un skill dépend de sa méthode. Trois réflexes, tirés de ce qui a fait progresser notre workflow :

  
    Définir chaque option
    Pas seulement « remboursement », mais ce que ça recouvre : annulation, résiliation, désinscription, mécontentement qui appelle une compensation.
  
  
    Donner des exemples
    Des phrases réelles que tu reçois : « je ne peux plus me connecter », « j'ai le bootcamp mais pas le Discord ».
  
  
    Dire ce que ce n'est pas
    Un « Pas pour » sur chaque option qui se confond avec une autre : un report de cohorte n'est pas un remboursement.
  

Et pour savoir si tes questions sont bonnes, fais comme pour n'importe quelle automatisation : rejoue tes vrais cas passés et compte combien de réponses tu aurais validées.

---

## Ce qu'il faut retenir

- Une automatisation où un LLM avec des outils fait tout n'est pas fiable en production : il comprend, décide, applique les règles et rédige en même temps, et chacune de ces étapes peut dérailler.
- Le code pur est fiable mais aveugle. On veut du déterminisme, pas un déterminisme bête.
- L'approche neuro-symbolique sépare la perception (l'IA) de la logique (le code) : percevoir, arbitrer, exécuter.
- Les modèles de décision comme Jev font le pont : ils lisent un contexte en langage naturel et répondent à tes questions par un choix, un score ou une probabilité, dans un format que le code lit directement. Rapides, très peu chers, et ils ne peuvent répondre qu'avec ce que tu as prévu.
- Techniquement, ce n'est pas une révolution (c'est la famille de BERT), et des clones open source existent. Ce qui compte, c'est l'architecture de ton workflow.
- Le LLM garde la rédaction, en fin de chaîne, sans outils, une fois les décisions prises. Ce qui se vérifie mécaniquement est vérifié par du code.
- Sur notre support client, passer de l'agent qui fait tout au workflow neuro-symbolique a fait passer les réponses valides d'environ 60 % à 97 %.