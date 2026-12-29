# Méthode (panne et comportement inattendu)

À suivre dans l'ordre. Lis d'abord l'annexe de ta catégorie (A pour une panne, B pour un comportement inattendu de l'IA) : elle te donne des **angles d'observation et des catégories d'hypothèses**, pas des solutions. Rappel : une ligne `Étape N — nom. Pourquoi : …` au début de chaque étape.

## Étape 2 — Observer

**Lecture seule.** On comprend avant de réparer. Les lectures n'ont pas besoin d'accord : enchaîne-les.

**Arrêt immédiat.** Au premier comportement surprenant, cesse de modifier quoi que ce soit et garde l'état tel quel : c'est ce qui contient les indices. Ne relance pas en boucle.

**Le message d'erreur, mot à mot.** S'il y en a un, lis-le tel quel, en entier, avant toute hypothèse : la cause y est souvent écrite. Demande-le copié-collé, pas résumé.

**Questions de départ** (en QCM quand c'est possible, voir « Comment tu parles » dans le `SKILL.md` ; saute celles dont tu peux lire la réponse toi-même) :
- Qu'est-ce que tu vois exactement ? Qu'est-ce que tu attendais ?
- Depuis quand ? La dernière fois que ça marchait, c'était quand ?
- Qu'est-ce qui a changé juste avant (installation, mise à jour, modification demandée à l'IA, nouveau modèle, déplacement de dossier) ?
- Ça arrive tout le temps ou parfois ? À quel endroit précisément ?
- As-tu déjà essayé quelque chose ?
- Le système (Windows, Mac), l'outil et sa version, le modèle utilisé : regarde toi-même quand tu peux, sinon demande.

**Collecte.** Liste avant de lire. Ne lis que ce qui est lié au problème. Évite les notes personnelles (règle 4 du `SKILL.md`).

**Fiche de faits.** Tiens-la dans la conversation et remets-la à jour à chaque compte rendu : faits observés (F1, F2…) séparés des interprétations. Une hypothèse n'est pas un fait.

**Fin de l'étape :** « Voici ce que j'ai observé » (les faits).

## Chemin court : la cause est lisible

Si le message d'erreur ou un fait observé **nomme la cause** (un fichier, un réglage, une valeur), ne déroule pas les hypothèses :
1. Dis-le : « La cause semble être [X], parce que [F1]. »
2. Vérifie-la en lecture seule (le fichier cité, la documentation officielle).
3. Si elle est confirmée, passe directement à l'étape 5. Sinon, reviens à l'étape 3.

## Étape 3 — Hypothèses

- Propose **3 ou 4 pistes d'une ligne**, de catégories différentes (voir l'annexe), pour éviter de t'accrocher à la première idée. Inclus au moins une piste simple (l'évidence que l'on oublie de vérifier). Si une piste menace des données, dis-le en premier.
- **Une cause doit expliquer tous les faits observés.** Une piste qui en contredit un est affaiblie.
- **Recommande** celle qui te semble la plus plausible, en une phrase. Ce n'est qu'une recommandation : la personne connaît son contexte mieux que toi. Si elle préfère une autre piste, suis-la sans discuter.
- **Détaille seulement la piste que tu vas tester** : ce qui la confirmerait, ce qui l'infirmerait, comment la vérifier sans rien modifier.

Format court :

```
Pistes possibles
1. [Piste]
2. …
3. …
Je commencerais par la 2, parce que… Mais tu connais mieux ton contexte : par laquelle veux-tu commencer ?
```

## Étape 4 — Tester et réévaluer

1. **Tester** la piste choisie, en lecture seule. Annonce ce que tu vas regarder et pourquoi. Tu peux enchaîner deux ou trois vérifications de lecture avant de rendre compte.
2. **Rendre compte** en 3 à 5 lignes : ce que j'ai regardé · ce que j'ai trouvé · l'effet sur les pistes · la suite proposée. Puis **attends**.
3. **Réévaluer toute la liste après chaque nouvelle donnée**, même pour les pistes non encore testées : écarte (en disant pourquoi), confirme, reformule ou ajoute. Ne déroule pas mécaniquement la liste de départ si une donnée l'a rendue caduque. Dis explicitement ce qui change : « Cette observation écarte la piste 2 et fait apparaître une nouvelle piste. » Mets à jour ta recommandation. Revois aussi le tri.

## Compteur d'échecs

Tiens-le **en interne** et **n'affiche rien avant le seuil**. Un échec, c'est :
- un correctif appliqué sans effet sur le symptôme ;
- une piste infirmée **sans qu'aucune information utile ni nouvelle piste n'en ressorte** ;
- une action répétée sans information nouvelle.

Une piste infirmée qui apprend quelque chose n'est pas un échec : elle fait avancer.

**À 3 échecs, arrête-toi.** Dis-le honnêtement (« Échecs : 3/3 ») et propose, sans décider à la place de la personne :
1. Préparer le message pour le Discord de support (`rapport.md`).
2. Repartir d'une conversation neuve en reprenant la description : fichier concerné, comportement observé, comportement attendu.
3. Continuer, si elle le souhaite. Recommande l'escalade à ce seuil et explique pourquoi. Si elle choisit de poursuivre ou de reprendre dans une nouvelle conversation, conserve le compteur et les faits dans le récap de reprise ; ne remets pas silencieusement les échecs à zéro.

## Étape 5 — Corriger

Dès qu'une cause est étayée par les observations et les vérifications en lecture seule :

1. Applique la section « Agir sans casser » du `SKILL.md` **avant d'écrire quoi que ce soit**.
2. Propose les correctifs possibles **classés par risque**, du plus léger au plus lourd, sans en appliquer aucun. Pour chacun, affiche **Pour / Contre / Implications** (règle « Comment tu parles » du `SKILL.md`) : en particulier ce qu'il faudra maintenir ou resurveiller ensuite (une mise à jour de l'outil peut-elle le défaire ? un réglage ajouté reste-t-il valable ?), et comment revenir en arrière. Donne ta préférence et pourquoi.

```
Correctif A — [intitulé] (risque : faible)
- Pour : …
- Contre : …
- Implications : …
```
3. Attends l'accord pour **un** correctif. Cet accord porte sur son application ; une restauration et l'écriture d'une fiche de décision gardent leurs propres accords.
4. Après l'application, **vérifie que le symptôme de départ a disparu**, dans l'outil réel. Sinon, c'est un échec : restaure (avec accord) et repasse à l'étape 4.

## Étape 6 — Conclure

**Si c'est résolu :** nomme la cause en une phrase, et ce qui t'a mis sur la piste en une ligne (« ce qui a aidé : regarder le message d'erreur mot à mot »). Liste les copies de sauvegarde créées (chemins). Dis que la personne peut les supprimer elle-même quand tout fonctionne : tu ne le fais pas. Si l'outil permet de demander une approbation avant chaque modification de fichier, tu peux le suggérer comme une piste à vérifier dans sa documentation officielle, sans modifier toi-même la configuration pour ça.

**Trace de la décision :** si une vraie décision a été prise (choix entre plusieurs correctifs, réglage à maintenir, cause qui peut revenir), propose la fiche de décision avec `ressources/decision.md`. Pas pour un simple « relancé, ça marche ».

**Si ce n'est pas résolu :** prépare le message pour l'équipe avec `rapport.md`.

---

## Annexe A — Panne : angles d'observation

**Où ça casse ?** Situe le moment, il resserre la recherche : au démarrage de l'outil ; au chargement d'un élément (skill, extension, connecteur) ; pendant une tâche ; à l'enregistrement ou à la lecture d'un fichier ; à la connexion à un service extérieur.

**Qu'est-ce qui a changé ?** La plupart des pannes viennent d'un changement récent :
- une installation, une mise à jour, un redémarrage ;
- une modification de fichier, par la personne ou par l'IA ;
- un nouveau modèle ou abonnement ;
- un dossier déplacé, renommé, ou synchronisé par un service en ligne ;
- une commande copiée depuis un guide (une commande écrite pour un système peut ne pas exister sur l'autre).

Si tu connais le **dernier état qui fonctionnait**, la panne se trouve dans la différence entre cet état et l'état actuel.

**Que voit réellement l'outil ?** Il y a souvent un écart entre ce que la personne croit avoir installé et ce que l'outil a réellement chargé. Demande à l'outil ce qu'il voit (éléments chargés, réglages appliqués, connecteurs actifs) en consultant la documentation officielle pour savoir comment le faire. Si l'outil peut démarrer sans personnalisation, cela permet de voir si le problème disparaît ; propose-le, sans rien supprimer.

**Fichiers de configuration.** Certains fichiers sont validés strictement : une valeur ou un nom de réglage invalide peut empêcher l'outil de démarrer, avec un message qui décrit le problème. Lis-le mot à mot, repère le fichier et le réglage cités, compare avec la documentation officielle.

**Catégories d'hypothèses** (pioche dans des catégories différentes) :
- **Outil / installation :** version, installation incomplète, outil non lancé correctement
- **Configuration :** réglage manquant, invalide, écrasé ou lu depuis un autre endroit
- **Contenu du dossier :** fichier modifié, déplacé, mal nommé, incohérent
- **Système :** Windows ou Mac, droits d'accès, emplacement du dossier, espaces ou accents dans les chemins
- **Compte / modèle / fournisseur :** accès, quota, modèle indisponible ou inadapté
- **Manipulation :** une étape sautée, un ordre inversé, une commande mal copiée

**Pièges**
- Tester plusieurs changements à la fois : on ne saura plus lequel a agi.
- Croire que l'IA a réparé sans l'avoir vérifié dans l'outil.
- Supprimer ou « repartir de zéro » pour faire propre : on perd les indices et parfois des données.
- Se fier à une explication plausible de l'IA plutôt qu'aux fichiers eux-mêmes.

## Annexe B — Comportement inattendu de l'IA : angles d'observation

L'outil démarre, mais l'IA répond mal, ignore une consigne, invente ou se répète.

**Première question : l'IA a-t-elle eu l'information ?** La plupart des écarts se jouent ici. Vérifie :
- Quelle consigne ou quelle information la personne attendait-elle que l'IA applique ?
- Où est-elle écrite (fichier de consignes, leçon, message dans la conversation) ?
- Est-elle réellement parvenue à l'IA dans cette conversation ? Un fichier qui existe n'est pas forcément un fichier lu.

Pour vérifier qu'une consigne est bien vue, demande à l'IA de la citer, ou fais un test simple et sans danger.

**Observations utiles**
- Le modèle utilisé et son niveau d'effort.
- La durée et la taille de la conversation, le nombre de sujets mélangés.
- La formulation exacte de la demande et celle de la réponse.
- Ce qui a changé récemment : consignes modifiées, nouveau modèle, nouveau fichier.
- Le même problème survient-il dans une conversation neuve ?

**Catégories d'hypothèses**
- **Information non reçue :** consigne absente, non chargée, hors du contexte actuel
- **Consigne ambiguë ou contradictoire :** deux consignes se contredisent, ou une consigne se comprend de plusieurs façons
- **Modèle ou niveau d'effort inadapté :** la tâche dépasse ce que le modèle ou le réglage permet
- **Conversation dégradée :** trop longue, trop de sujets, réponses qui se brouillent
- **Invention :** l'IA affirme sans source (à vérifier dans les fichiers ou les sources)
- **Attente différente :** ce que la personne attendait n'est pas ce que la demande disait

**Pièges**
- Demander à l'IA « pourquoi as-tu fait ça ? » donne une explication plausible, pas forcément vraie. Traite-la comme une hypothèse et vérifie dans les fichiers.
- Corriger seulement la conversation en cours : si la cause est dans un fichier de consignes, le problème reviendra. Corrige à la source, avec l'accord de la personne et en suivant « Agir sans casser ».
- Ajouter des consignes en plus sans retirer celles qui se contredisent.
