Vidéo extraite de la Certification Implémenteur IA
  Cette vidéo, et l'ensemble du module automatisations, sont extraits de notre formation pour devenir **implémenteur IA**. Le ton s'adresse donc à des implémenteurs qui installent des systèmes chez des clients : certains passages ne s'appliquent pas à ton cas (clients, team members, prestations), mais les conseils et la méthode sont exactement les mêmes. Fais abstraction du cadrage, et prends tout le contenu qui est pertinent pour toi.

Cette leçon prend toute la théorie autour de l'automatisation. Elle répond aux grandes questions du module : quand est-ce qu'il faut automatiser, quand est-ce qu'il faut garder au stade de skill, à quel moment un skill mature passe en automatisation, et comment créer une automatisation sans avoir à prendre en charge la dette technique, qui est le revers de la médaille.

À la fin, tu as les modèles mentaux qui te permettent de décider seul, devant n'importe quel process de ton système, s'il se skillifie, s'il s'automatise, ou s'il reste au stade de l'humain.

---

## La règle de départ : n'automatise que tes propres process rodés

Premier principe, et c'est la thèse de ce module : **n'automatise que tes propres process rodés**. Un process que tu fais déjà, que tu connais par cœur, dont tu maîtrises chaque étape.

Pour comprendre pourquoi, il faut comparer ce que tu risques dans les deux cas.

Un skill créé trop tôt, sur un process pas encore mûr, quel mal ça peut faire ? Un skill que tu n'utilises pas, ou un rendu pas assez qualitatif. C'est décevant, ça reste contenu : tu le corriges à la prochaine session.

Une automatisation créée trop tôt, c'est autre chose. Ce que tu crées là, c'est de la **dette technique** : un truc qui tourne tout seul, en prod, et qu'il faut maintenant surveiller, maintenir et réparer.

  
    Un skill prématuré
    Tu ne l'utilises pas, ou le rendu n'est pas assez bon. Le coût s'arrête à une déception, corrigée à la session suivante.
  
  
    Une automatisation prématurée
    De la dette technique chez toi, un flux d'incidents qui ne s'arrête jamais, et du temps de maintenance volé à ton vrai travail.
  

Pourquoi cette différence ? Parce qu'une automatisation, **ça casse toujours**. Ça peut durer six mois, un an parfois, et parfois ça casse au bout d'une semaine. Ou bien tu voudras améliorer quelque chose, changer légèrement le format du rendu, prendre en compte une nouvelle subtilité. Compte en moyenne au moins un incident ou une retouche par mois, par automatisation. Multiplie par le nombre d'automatisations que tu fais tourner, et tu vois le problème arriver.

Chaque automatisation que tu mets en prod est un engagement de maintenance. C'est pour ça qu'on n'automatise pas tout, et qu'on n'automatise jamais trop tôt.

---

## On automatise ce qui est déclaratif

Premier modèle mental pour comprendre le monde des automatisations : **on automatise un process déclaratif**.

Concrètement, écrire une vidéo YouTube ne sera jamais un bon process à automatiser. Pourquoi ? Parce qu'il y a beaucoup de créativité, et beaucoup de variabilité entre les itérations. Une fois tu choisis ce type d'accroche, la fois suivante un autre, la fois d'après encore un autre. À chaque fois il y a une sensibilité, une créativité humaine, qui fait que l'accroche est qualitative. Une tâche qualitative, on ne l'automatise pas, parce qu'on n'obtiendra pas les bons résultats.

Les seules tâches bonnes à automatiser, ce sont les tâches déclaratives, celles où c'est toujours la même chose.

  
    Déclaratif, donc automatisable
    
- Ta veille documentaire du lundi : récupérer les sources, les extraire, les ranger dans un dossier, faire un sommaire.
- Un paiement arrive, la personne est enrichie dans ta base, un mail de bienvenue personnalisé part.

    C'est toujours la même chose, donc on peut l'automatiser.
  
  
    Qualitatif, donc à laisser au skill
    
- Écrire une vidéo YouTube, ou son accroche.
- Toute tâche où le choix change à chaque itération.

    Ta sensibilité fait la qualité du rendu. L'automatiser dégrade le résultat.
  

---

## L'exception : l'agent IA borné

Une précision tout de même sur un cas d'usage spécifique que tu vas apprendre à faire dans ce module : créer des agents IA qui sont **bornés**.

Derrière ton ordinateur, tu as la puissance complète de l'agentique : le terminal, le coffre, les skills. Mais il y a des moments où ce n'est pas la bonne interface. Toi en déplacement, sans ordinateur. Ou quelqu'un qui travaille avec toi (un assistant, un associé, un proche qui t'aide) et qui n'a pas besoin de tout ton système, ça le desservirait même : il faudrait qu'il s'adapte à un outil qui n'est pas fait pour son usage.

À l'inverse, tu peux donner (ou te donner) un bot Telegram ou WhatsApp à qui parler. Pour dire, par exemple : "note que j'ai envoyé le devis à Marie", "ajoute cette dépense à la compta". Bref, un interlocuteur avec qui dialoguer.

  Le périmètre d'un agent borné
  Cet agent IA a accès uniquement à cinq outils, les cinq outils utilisés tout le temps, avec cinq fiches process qui correspondent aux cinq demandes qui reviennent en boucle. Une boucle agentique très bornée, construite dans n8n.

Et ça, ça peut très bien fonctionner. C'est la seule exception à la règle. La règle dit que tout ce qui est déclaratif peut être automatisé avec de la valeur ajoutée, et que tout ce qui est qualitatif ne l'est pas. L'exception, ce sont les moments où tu as justement besoin d'un agent IA scopé, ce qu'on apprend aussi à faire cette semaine, dans la leçon sur le bloc Agent.

---

## La ligne de partage entre automatisation et agent IA

Concrètement, devant un process, tu poses deux questions dans cet ordre.

  
    1. Est-ce que c'est la même action, au même moment, à chaque fois, tout le temps ?
    Si oui, ça va clairement aller vers une automatisation déclarative dans n8n. Ça peut aussi être la même action pas au même moment : on ira alors la lancer sur un trigger spécifique, ou un trigger manuel.
  
  
    2. Sinon : est-ce qu'une méthode existe ?
    Si une méthode n'existe pas, ce n'est pas encore mature. Ça reste au stade de l'humain, et tu ne t'embêtes ni à faire une automatisation, ni à faire un skill d'ailleurs.
  
  
    Si une méthode existe
    Ça devient un agent IA, un skill, que tu peux lancer sur des triggers en autonomie. Comme ce n'est pas déclaratif, ça restera un agent IA au stade de skill.
  

La méthode, c'est ce que tu as appris à extraire en semaine 2 : c'est là que le skill naît de ton process à toi, et c'est ce skill qui devient plus tard le candidat à l'automatisation.

---

## L'exemple de la veille documentaire du lundi

La veille est un bon exemple pour voir la ligne de partage à l'œuvre sur un vrai process.

Imagine : chaque semaine, tu dois produire du contenu (une newsletter, des posts, une vidéo) et tout part d'une veille dans ton domaine. Chaque lundi, tu demandes à l'IA de lancer une veille. Elle va chercher toutes les sources, elle passe peut-être 400 000 tokens et vingt minutes à retrouver les articles, puis elle fait l'analyse. À chaque fois, c'est une perte de temps et une perte d'argent.

Si tu vois que ça se répète chaque semaine, et que c'est concrètement la même chose qui est demandée à l'IA, à savoir constituer un dossier documentaire dans lequel tu vas piocher, alors il y a un énorme intérêt à automatiser ce process. Quand tu commences ta session d'écriture, tu commences dans un dossier documentaire déjà créé.

  Ce que ça donne concrètement
  Un schedule, tous les lundis à 7h : prendre toutes les sources, tous les articles, les télécharger, les extraire, les injecter dans un dossier, et poser une première analyse, par exemple un sommaire. Tu ouvres ton ordinateur le lundi matin, et tu as déjà la liste de toutes les sources à regarder, avec des premiers comptes rendus faits par l'IA.

Ensuite, quand tu travailles sur l'écriture elle-même, ce sont des skills de rédaction, qui ne pourraient pas être automatisés, parce que ce n'est pas déterministe.

Voilà un bon exemple pour montrer qu'une partie du process (la collecte) est déclarative, donc automatisable, pendant que le reste (l'écriture) reste au stade du skill.

---

## Pourquoi on automatise avec n8n plutôt qu'avec du code

Une question qui pourrait te rester à ce stade : pourquoi n8n plutôt que du code ? n8n est le sujet des prochaines leçons, où je te montre tout en détail, et il faut d'abord comprendre ce choix.

Pour qu'un workflow tienne en prod, il lui faut deux choses. Une historisation très claire des versions, pour comprendre ce qu'on a modifié, à quel moment, et quel effet ça a eu. Et une historisation très claire des logs, pour savoir ce qui s'est passé, par étape, à tel moment.

C'est extrêmement compliqué à construire quand on part sur du code custom. Un morceau de code qui s'exécute tous les jours, tu vas avoir beaucoup de mal à le faire tourner dans un environnement capable de loguer toutes ses interactions avec la donnée et d'historiser les versions. Tout ça, tu devrais le recoder, parce que le code est brut, il est nu, il n'y a pas de logging de base.

Et donc personne ne voit rien. Tu ne peux pas contenir un bug, tu ne sais pas d'où il vient, tu ne peux pas le diagnostiquer. Un workflow en code est bien plus difficile à diagnostiquer qu'un workflow n8n, et ça crée de la dette technique.

| | Du code custom | n8n |
|---|---|---|
| Versions | À recoder entièrement | Contrôle des versions intégré |
| Logs | Rien de base, le code est nu | Historique des exécutions, étape par étape |
| Lisibilité | Personne ne voit rien | Le canvas se lit, les étapes sont visibles |
| Diagnostic d'un bug | Difficile, il faut un dev | Tu lis l'exécution et tu trouves l'erreur toi-même |
| Modification | Il faut replonger dans le code | Tu modifies le bloc concerné, avec ton IA |
| Effet dans la durée | De la dette technique opaque | Un workflow auditable que tu maîtrises |

Tous ces outils de monitoring et de contrôle des versions sont intégrés à n8n. Tu peux voir l'ensemble des itérations et des runs qu'il y a eu sur un workflow, et tout auditer. Il y a également beaucoup de choses déjà précodées, préfaites.

Ce qu'il faut comprendre, c'est que dans tous les cas, à la fin, n8n génère du code à partir du JSON, et c'est ce code qui est exécuté. Tu as simplement une manière visuelle de le voir, et tout ce qui l'entoure permet d'avoir un workflow fiable, en prod, à qui tu peux faire confiance, sans être développeur.

Et n8n est parfaitement **open source** : tu peux l'utiliser en cloud (track A) ou l'héberger sur ton serveur (track B), c'est le même outil, et tes workflows s'exportent librement de l'un à l'autre.

---

## Quand automatiser : mappé, skillifié, exécuté au moins 50 fois

Maintenant, à quel moment est-ce qu'il faut automatiser ? Ce que je te recommande vraiment : au moment où tu t'apprêtes à automatiser quelque chose, tout doit déjà avoir été défini en amont.

Idéalement, tu n'automatises qu'un process qui a déjà été **mappé, skillifié, et exécuté au moins 50 fois**. L'objectif de ces 50 exécutions, c'est d'être sûr que la méthode est la bonne, qu'elle a été itérée plusieurs fois, et que tu es sûr d'avoir la bonne version qui sort à la fin.

On commence donc toujours un process de manière manuelle, et on monte les crans un par un.

  
    Cran 1
    Manuel
    Tu fais le process à la main. Tu le mappes et tu en tires une fiche process.
  
  
    Cran 2
    Monitoré
    Le skill tourne, tu relis et tu corriges à chaque exécution.
  
  
    Cran 3
    Semi-automatique
    Le skill est lancé par toi, et tu gardes une étape de validation.
  
  
    Cran 4
    Autonome
    Le skill n'a quasiment jamais besoin d'être retouché. Il n'y a plus de validation à faire, c'est correct 100% du temps.
  

Le cran 4, concrètement, ça veut dire : sur 50 exécutions, il y en a 50 faites de manière autonome, sans relecture, avec à chaque fois un résultat parfait du premier coup. Si tu arrives à ce moment-là, un moment où le process est parfait, alors tu peux t'intéresser à l'automatiser dans un workflow n8n. Pas avant.

Donc si tu te surprends à te dire "tiens, j'aimerais automatiser ça" sur un process que tu n'as jamais skillifié, reviens d'abord sur la partie process : mappe-le, trouve la méthode, améliore-la, exécute le skill plusieurs fois. Quand ça fera 50 fois que tu le fais tourner sans rien avoir à redire au résultat, là tu pourras l'automatiser.

  Le calcul honnête
  C'est beaucoup plus rapide et beaucoup moins technique de faire une fiche process que l'IA exécute pour toi, que de créer un workflow. Tu vas voir qu'un workflow, c'est du travail, et surtout c'est de la dette technique : quelque chose qui tourne, qu'il faut monitorer et qu'il faut maintenir.

---

## La responsabilité : chaque automatisation a un propriétaire, toi

Dernier principe : chaque automatisation a un propriétaire nommé, et dans ton système personnel, ce propriétaire, c'est toi.

C'est toi qui veilles à ce que le workflow marche correctement, toi qui te demandes comment l'améliorer, toi qui le répares quand il casse. Ton IA t'aide à chaque étape (elle lit les logs, elle diagnostique, elle corrige), mais la responsabilité ne se délègue pas à l'IA : c'est toi qui décides qu'un workflow entre en prod, et toi qui assumes ce qu'il fait ensuite.

  Le test
  Avant de mettre un workflow en prod, demande-toi : quand il cassera dans trois mois, est-ce que je saurai le voir, et le réparer avec mon IA ? Rien ne part en prod sans une branche erreur qui te prévient, toi.

Pour faire un résumé rapide : n'automatise que ce qui a été prouvé en exécution réelle, ce qui marche du premier coup, et ce qui est le plus déclaratif possible. Un workflow lancé trop tôt va créer des erreurs, parce qu'il y a trop de qualitatif par rapport à ce qui est déclaratif et mécanique. Et le propriétaire de chaque automatisation, c'est toi.

---

## La suite du module

Dans les prochaines leçons, on va directement dans n8n :

1. **L'interface n8n de A à Z** : le tour complet du logiciel, de l'écran Overview aux sticky notes
2. **Créer une automatisation : architecture et exemples** : les triggers, les webhooks, les blocs, le chaînage
3. **Le MCP n8n** : brancher ton IA sur n8n pour qu'elle crée les workflows à ta place
4. **Le bloc Agent** : créer des agents scopés, accessibles depuis Telegram ou WhatsApp

---

## Ce qu'il faut retenir

- N'automatise que tes propres process rodés. Une automatisation casse toujours : compte au moins un incident ou une retouche par mois et par automatisation.
- On automatise ce qui est déclaratif, là où c'est toujours la même chose : la veille documentaire du lundi, le paiement qui déclenche un mail de bienvenue. Ce qui est qualitatif, comme écrire une vidéo YouTube, reste au stade du skill.
- La ligne de partage : même action, au même moment, à chaque fois, tout le temps, ça va vers une automatisation déclarative dans n8n. Sinon, si une méthode existe, ça devient un skill. Si aucune méthode n'existe, ça reste au stade de l'humain.
- L'exception à la règle : l'agent IA borné, cinq outils et cinq fiches process pour les cinq demandes qui reviennent en boucle, construit dans n8n.
- n8n plutôt que du code parce que c'est visible, auditable et contrôlable : historisation des versions et des logs intégrée, et tu peux lire l'exécution, trouver le bug et modifier toi-même. Et c'est open source : cloud ou auto-hébergé, même outil.
- On n'automatise qu'un process mappé, skillifié, exécuté au moins 50 fois, avec des exécutions autonomes parfaites du premier coup. Les crans : manuel, monitoré, semi-automatique, autonome.
- Chaque automatisation a un propriétaire, et c'est toi. Rien ne part en prod sans une branche erreur qui te prévient.