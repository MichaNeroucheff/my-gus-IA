*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « votre implémenteur » ou « le CEO », transpose à ton système personnel, tout s'applique.*

Commence par cette vidéo de 22 minutes : pourquoi tes skills sont ta vraie valeur, l'anatomie d'un skill, et la démo d'un skill réel.

Tu as cartographié tes process. Tu sais où sont tes leviers. On passe à la création.

Un skill IA, c'est **une méthode décrite dans un fichier markdown**. Un dossier dans ton coffre, un fichier `SKILL.md` à l'intérieur, et les instructions que l'IA suit pour t'aider à réaliser une tâche. La façon de le lancer dépend de ton outil et de sa version. On la voit plus bas avec `create-skill`.

C'est ça qu'on construit dans cette leçon.

  À retenir avant de commencer
  Skill = fiche process. Une seule entité.
  Dans la première promo du bootcamp, on séparait "fiche process" (le document méthode) et "skill" (la commande exécutable). C'était une erreur : **impossible à maintenir, et le contenu divergeait dès la deuxième itération**. À partir de maintenant, **ton skill EST ta fiche process**. Le SKILL.md contient à la fois la méthode (le quoi/comment) et l'exécution (les instructions pour l'IA). Une seule source de vérité, modifiée à un seul endroit.

---

## Le pipeline complet

  
    
      Étape 1
      Cartographier
      Brain dump par fréquence
    
    →
    
      Étape 2
      Créer ses skills
      Méthode + exécution dans 1 fichier
    
  

---

## Skill ou automatisation : 3 questions

Avant d'écrire quoi que ce soit, décide quel **type** d'outil ce process mérite.

**Un skill** contient une méthode que tu demandes à l'IA de suivre. Elle l'exécute avec toi (ou pour toi). Par exemple, tu lances le skill `newsletter` pour préparer ton édition.

**Une automatisation** tourne sans toi. Un déclencheur, des règles, zéro intervention. n8n, Make ou Zapier.

3 questions pour trancher :

1. **Le déclencheur est manuel ou automatique ?**
2. **Une intervention humaine est nécessaire ?**
3. **Si oui : validation simple (oui/non) ou jugement complexe ?**

| Situation | Outil | Exemple |
|-----------|-------|---------|
| Déclencheur manuel + supervision (goût humain à chaque étape) | Skill | `youtube` : angle, hook, structure, titre validés un par un |
| Déclencheur manuel + validation simple | Skill | `sync-compta` : tu valides le résumé avant le push Google Sheets |
| Déclencheur auto + validation simple | Automatisation + validation | Workflow n8n qui crée un brouillon de réponse pour chaque email Gmail reçu, tu cliques "envoyer" |
| Déclencheur auto + zéro intervention | Automatisation pure | Workflow n8n qui donne accès aux produits aux clients dès qu'ils achètent |

Cette leçon couvre les skills. Les automatisations n8n arrivent en semaine 4.

---

## L'échelle d'un skill : une session de travail

Deuxième décision avant d'écrire : le bon niveau de zoom. Un skill couvre **une session de travail**. Un déclencheur, un déroulé, un livrable en sortie.

- **Trop grand :** "créer du contenu". C'est une casquette entière, pas un skill. L'IA ne sait ni par où commencer ni quand s'arrêter, et toi non plus.
- **Bon :** "écrire un script vidéo". Une session, une méthode, un output.

Si ton process couvre plusieurs sessions (créer du contenu = idéation + script + tournage + montage + publication), découpe-le : un skill par étape qui tient dans une session. Tu pourras toujours les enchaîner.

---

## Architecture skills : où vivent tes skills

Un skill, c'est un dossier avec un fichier `SKILL.md` dedans :

```
Second Cerveau/
└── 4 TOOLS/
    └── skills/
        ├── newsletter/
        │   └── SKILL.md
        ├── youtube/
        │   └── SKILL.md
        └── preparecoaching/
            └── SKILL.md
```

Dans notre Workspace, tes skills sont rangés dans `Second Cerveau/4 TOOLS/skills/`. Le fichier **`opencode.json`**, à la racine du Workspace, indique à OpenCode où les chercher :

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": {
    "paths": ["./Second Cerveau/4 TOOLS/skills"]
  }
}
```

Le champ `paths` indique le dossier à parcourir. Tu peux en ajouter d'autres plus tard : un coffre équipe, un projet client. Ce réglage permet à OpenCode de trouver tes skills. Pour en lancer un dans la version utilisée ici, tape `@` suivi de son nom, puis sélectionne le skill proposé.

On le fait ensemble dans la section « Créer ton skill avec `create-skill` » de cette leçon.

Si tu utilises Claude Code, suis sa leçon de configuration : `opencode.json` configure OpenCode.

**Pourquoi dans `4 TOOLS/skills/` et pas ailleurs ?** Tes méthodes restent dans ton coffre, à côté de ton contexte. Si tu synchronises ce dossier avec Obsidian Sync, tes fichiers de skills suivent ton coffre sur les appareils connectés. Pour les utiliser ailleurs, l'IA doit aussi savoir où les trouver et disposer des outils et des accès nécessaires. Sur ton serveur, suis la procédure de synchronisation du cours.

---

## Anatomie d'un SKILL.md

Dans le bootcamp, garde ce format commun : un en-tête, appelé *frontmatter*, avec le nom et la description, puis les instructions du skill. Cela facilite son utilisation d'un outil à l'autre.

```markdown
---
name: nom-du-skill
description: Une phrase qui décrit QUAND déclencher ce skill. Spécifique, pas générique.
---

# Nom lisible du skill

[1 phrase : ce que fait le skill et quand l'utiliser]

## Input

[Ce que l'agent reçoit ou doit demander : arguments, fichiers, contexte]

## Output

[Ce que l'agent produit]

## Processus

### Étape 1 : [Nom court]

**Méthode :** [Comment faire bien. Critères, principes. Le coeur du skill.]
**Outils :** [Ce qu'utilise l'IA pour cette étape]
**Piège :** [Ce qu'il faut éviter]

[Instructions précises pour l'IA]

### Étape 2 : ...

## Exemples

### Bons exemples
1. **[Titre]** : [Exemple verbatim, copié exact]
   > Pourquoi c'est bon : [...]

### Mauvais exemples
1. **[Titre]** : [Exemple verbatim]
   > Pourquoi c'est raté : [...]

## Règles
- [Règle explicite 1]
- [Règle 2]

## Ce que tu ne fais PAS
- [Anti-pattern 1]
- [Anti-pattern 2]
```

Trois repères pour remplir cet en-tête :

- **Le `name`** : utilise des minuscules et des tirets, sans espaces, et donne le même nom au dossier. Par exemple : `newsletter`, `prepare-coaching`, `sync-compta`. Cette convention évite les différences de nommage entre les outils.
- **La `description`** : c'est ce que l'IA lit pour décider quand utiliser ton skill. Sois spécifique. Mauvais : « Aide pour la newsletter ». Bon : « Rédige la newsletter hebdomadaire Audeon : nouvelles personnelles et article de fond au format long, dans le style de Tomas Pueyo, avec choix du sujet en dialogue. »
- **Pour commencer, garde seulement `name` et `description` dans l'en-tête.** Tu n'as pas besoin d'ajouter `allowed-tools` pour suivre cette leçon.

---

## La méthode : 60 à 70 % de ton skill

C'est la section la plus importante. Celle qui fait la différence entre un skill qui produit du générique et un skill qui produit du sur-mesure.

L'IA sait suivre des étapes. Ce qu'elle ne peut pas deviner :

- Ton style
- Tes critères de qualité
- Ce que tu considères comme "bien fait"
- Ce que tu évites absolument
- Les nuances entre un travail moyen et un travail excellent

Tout ça vit dans la **méthode**, étalée sur chaque étape du processus et dans la section "Règles".

### Le changement de paradigme

Avant l'IA, pour déléguer un travail de qualité, tu embauchais quelqu'un de qualifié (cher) ou tu formais quelqu'un pendant des mois (long). Dans les deux cas, la connaissance restait implicite dans la tête de la personne.

Avec l'IA, le paradigme change. **Tu prends un coach ou un expert une fois. Tu captures la méthode dans ton skill. L'IA exécute à l'infini.**

  
    
      Avant l'IA
      
        
          ✗
          Embaucher un expert
Cher. Connaissance implicite.
        
        
          ✗
          Former quelqu'un
Long. Des mois d'apprentissage.
        
      
      Coût récurrent + dépendance
    
    
      Avec l'IA
      
        
          ✓
          Expert UNE fois
Coach, livre, formation.
        
        
          ✓
          Méthode dans le skill
L'IA exécute à l'infini.
        
      
      Investissement unique + réutilisable
    
  

### Ce qu'une bonne méthode contient

- **La structure exacte** de ce que tu produis (plan, format, organisation)
- **Les règles de style** : ce que tu fais toujours, ce que tu ne fais jamais
- **Les critères de qualité** : comment tu sais que c'est "bien fait"
- **Le formatage** : longueurs, tons, niveaux de détail
- **Les pièges à éviter** : les erreurs classiques que tu as appris à contourner
- **Des exemples verbatim** : bons et mauvais, copiés exactement, avec une analyse

C'est ça qu'on met dans le SKILL.md, étalé sur les sections "Processus" (méthode par étape), "Exemples", "Règles" et "Ce que tu ne fais PAS".

### Si tu n'as pas encore de méthode

Si tu fais ce process "à l'instinct" sans méthode claire : prends un livre de référence, une formation, ou une session avec un expert. Une bonne méthode publique (AIDA, GTD, pyramide de Freytag, SPIN Selling) condense des années d'expertise. Tu l'embarques dans ton skill, tu l'enrichis avec tes propres règles, et tu as un skill solide en une après-midi.

Voir le complément [[semaine-2-trouver-methodes|Trouver les meilleures méthodes]] pour les sources concrètes.

---

## Créer ton skill avec `create-skill`

Le chemin recommandé, c'est le skill **`create-skill`** déjà installé dans ton coffre. Il te pose les questions utiles pour transformer ta méthode en instructions.

**Dans OpenCode**, ouvre le Workspace utilisé lors de l'installation. Tape **`@create-skill`**, sélectionne le skill proposé, puis envoie ta demande.

**Le bon repère :** choisis le nom du skill accompagné de sa description. Un chemin qui finit par `SKILL.md` désigne le fichier ; sélectionne bien le skill.

**Dans Claude Code**, utilise le mode de lancement indiqué dans sa leçon dédiée.

Une fois chargé, `create-skill` te guide étape par étape :

1. **Scope** : nom du process, déclencheur, input, output, temps actuel, douleur principale
2. **Étapes détaillées** : pour chaque étape, l'agent te demande quoi tu fais, comment tu fais bien, quels outils, quel piège
3. **Exemples concrets** : 1 à 3 bons exemples + 1 à 2 mauvais, avec le pourquoi
4. **Références externes** (optionnel) : si tu cites une méthode publique, l'agent peut faire la recherche Firecrawl et embarquer les points clés
5. **Génération** : crée le fichier `Second Cerveau/4 TOOLS/skills/[nom]/SKILL.md` avec frontmatter valide
6. **Test immédiat** : l'agent te propose de lancer ton skill sur un cas réel

L'avantage : l'agent te pose les bonnes questions au bon moment. Tu ne passes pas 2h sur un template vide. Tu passes 30 minutes sur un dialogue qui produit un skill testé.

**Quelle version utiliser ?**

Cette procédure prend OpenCode 2.2.5 comme référence. Pour une première installation, télécharge la version courante depuis [la page officielle](https://opencode.ai/download), puis vérifie le numéro affiché par l'application que tu ouvres.

Si tu utilises encore OpenCode 1.x, tes skills peuvent se lancer avec `/nom`. Avant de passer à OpenCode 2, conserve une copie de ta configuration et vérifie les plugins et connexions que tu utilises avec le [guide de migration](https://opencode.ai/v2/docs/migrate-v1/). Le passage à OpenCode 2 ne t'oblige pas à réécrire le réglage `skills.paths` présenté plus haut.

**Pour vérifier ou approfondir**

OpenCode évolue : certains menus ou modes de lancement peuvent différer de ceux montrés dans le cours. Si tu souhaites confirmer le fonctionnement des skills, consulte la documentation officielle d’OpenCode 2, section “Loading” :
https://opencode.ai/v2/docs/skills/#loading

Vérifie d’abord le numéro de ta version : l’appellation “nouvelle interface” ne suffit pas à savoir quelles instructions s’appliquent. Si un écart reste difficile à comprendre, partage dans le support ta version, une capture et le lien consulté. Garde ta configuration actuelle pendant cette vérification.

---

## Tu es responsable de tes skills

`create-skill` rédige le fichier, mais le skill reste le tien. C'est ta méthode encapsulée, pas celle de l'IA. Si tu laisses l'agent remplir les étapes sans les relire, tu obtiens un skill générique qui produit du générique, et tu seras incapable de le corriger quand il déraille.

Le test : **peux-tu dire ce que fait l'étape 3 de ton skill, et pourquoi elle est là ?** Si oui, le skill t'appartient et tu sauras l'itérer. Si non, relis-le et réécris tout ce qui ne vient pas de toi. Tes skills sont ta valeur : c'est là que vit ton expertise, l'IA n'est que l'exécutant.

---

## Les 4 types de skills

Tous les skills ne se ressemblent pas. Voici les 4 patterns qui couvrent 95 % des cas.

  
    
      
        💬
        Interactif créatif
      
      Ping-pong humain ↔ IA à chaque étape
      Ex : youtube
    
    
      
        🎯
        Semi-automatique
      
      Scoping interactif puis exécution autonome
      Ex : newsletter
    
    
      
        🔀
        Agrégateur automatique
      
      Zéro interaction, croise des données et synthétise
      Ex : preparecoaching
    
    
      
        ⚡
        Traitement de données
      
      Parsing, catégorisation, transformation
      Ex : sync-compta
    
  

**Interactif créatif** : l'agent pose des questions, tu réponds, il avance. Validation à chaque étape. Pour les process où ton jugement est requis tout du long (création vidéo, post LinkedIn, brief client).

**Semi-automatique** : un dialogue court au début pour scoper, puis l'agent fait tout seul. Pour les process créatifs avec une phase de cadrage puis une phase d'exécution (newsletter, article).

**Agrégateur automatique** : zéro interaction. L'agent va chercher des données dans plusieurs sources, les croise, et produit une synthèse. Pour les process de croisement (préparation réunion, briefing, dashboard).

**Traitement de données** : parsing, catégorisation, transformation. Règles fixes appliquées à des données changeantes. Pour les process répétitifs avec règles claires (compta, import CSV, nettoyage de notes).

---

## Astuces pour de meilleurs skills

### Sois explicite sur le format

**Mauvais :** "Rédige un email"

**Bon :** "Rédige un email de 3 paragraphes max. Paragraphe 1 : contexte (2 phrases). Paragraphe 2 : proposition (3-4 phrases). Paragraphe 3 : next step avec une question."

### Utilise des checkpoints

Pour les skills interactifs, force l'agent à s'arrêter et attendre ta validation :

```markdown
**→ Attend la validation avant de continuer**
```

Ça évite que l'agent parte dans une direction que tu ne voulais pas.

### "Ce que tu ne fais PAS" est critique

L'IA a tendance à généraliser, à ajouter du blabla, à écrire des listes de tips. La section négative est souvent plus importante que les instructions positives.

### Donne des exemples concrets, verbatim

Copie tes vrais exemples dans le skill. Mot pour mot. Pas de reformulation. C'est ce qui encapsule ton goût et permet à l'IA d'apprendre ton style.

### Itère 3-4 fois

Ton premier skill ne sera pas parfait. C'est normal. Chaque mauvais output te donne une nouvelle règle à ajouter. Mes skills sont passés par 5-6 itérations avant d'être fiables.

---

## L'exercice pratique

### Étape 1 : Choisir ton premier process

Reprends ta cartographie. Choisis **un seul** process à transformer en skill. Idéalement :

- Un process que tu fais souvent (Daily ou Weekly)
- Que tu connais bien (tu peux décrire ta méthode)
- Avec un output mesurable (tu sauras si le skill marche ou pas)
- À l'échelle d'une session de travail (un livrable, pas une casquette entière)

Les bons candidats pour un premier skill : traitement d'emails, prise de notes de lecture, briefing client, synthèse de réunion.

### Étape 2 : Lancer `create-skill`

Reprends la procédure « Créer ton skill avec `create-skill` » ci-dessus, adaptée à ton outil. Vérifie que le skill a bien été chargé.

Laisse-toi guider. Réponds aux questions sans te censurer. Si tu hésites sur une méthode, dis-le : l'agent te proposera de chercher des références externes ou d'itérer plus tard.

### Étape 3 : Tester immédiatement

À la fin de `create-skill`, l'agent te propose de tester. Accepte. Lance le skill sur un cas réel. Observe :

- Est-ce que l'agent comprend le contexte ?
- Est-ce que le résultat correspond à ta méthode ?
- Qu'est-ce qui manque ?

### Étape 4 : Itérer

Note chaque mauvais output. Ajoute une règle. Reteste. Après 3-4 itérations, ton skill devient fiable.

---

## Output attendu

À la fin de cette leçon, tu dois avoir :

- **1 skill fonctionnel** dans `Second Cerveau/4 TOOLS/skills/[nom]/SKILL.md`
- **Le skill testé** au moins une fois sur un cas réel
- **Une liste d'améliorations** identifiées pour la prochaine itération

C'est tout. Un seul skill qui marche vaut mieux que dix fiches process qui prennent la poussière.

---

## Exemples concrets

Pour voir des systèmes réels et fonctionnels, avec leur méthode embarquée : les 5 workflows complets du Business OS offerts avec le bootcamp, dans les sous-leçons juste en dessous de celle-ci.

- [Workflow : Prospection outreach](https://audeon.fr/plateforme/ia-novembre-2026/semaine-2-workflow-prospection)
- [Workflow : Contenu LinkedIn](https://audeon.fr/plateforme/ia-novembre-2026/semaine-2-workflow-linkedin)
- [Workflow : Contenu YouTube](https://audeon.fr/plateforme/ia-novembre-2026/semaine-2-workflow-youtube)
- [Workflow : Bases marketing](https://audeon.fr/plateforme/ia-novembre-2026/semaine-2-workflow-bases-marketing)
- [Workflow : Construire et pricer son offre](https://audeon.fr/plateforme/ia-novembre-2026/semaine-2-workflow-offre)

---

## Checklist

## Partage ta méthode dans le Skill Hub

Tu as construit un skill utile ? Publie-le dans le [Skill Hub communautaire](https://audeon.fr/plateforme/skills), la bibliothèque commune aux membres du Bootcamp.

La relecture IA t’aide à préciser ta méthode et ses catégories. Utilise tes crédits pour débloquer les méthodes des autres, et gagne de nouveaux crédits avec tes contributions validées. Le téléchargement reste acquis, avec les mises à jour.

Ajoute ensuite une démonstration ou documente un cas d’usage : tu aides la communauté à voir ce qui fonctionne et tu gagnes des crédits supplémentaires. Le barème et ton solde sont visibles dans le Hub.