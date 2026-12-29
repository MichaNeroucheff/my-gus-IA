Prérequis
  Avant de commencer cette installation, assure-toi d'avoir lu [[semaine-1-anatomie-systeme|Comprendre l'anatomie de ton système]]. Sans le cadre conceptuel, l'installation ressemble à une liste d'actions sans sens.

---

L'installation se fait en **deux parties**, dans cet ordre :

  
    Partie 1
    Mettre en place ton coffre
    Télécharger le template, l'ouvrir dans Obsidian, configurer la synchronisation pour que tes notes vivent sur ton ordinateur, ton téléphone, et dans le cloud.
  
  
    Partie 2
    Installer ton IA
    Installer OpenCode Desktop, choisir tes providers selon l'heuristique du bootcamp (abonnement ChatGPT, abonnement Synthetic AI pour les meilleurs modèles open source, OpenRouter au token), connecter et tester le tout dans OpenCode.
  

À la fin, tu seras prêt à lancer `initialisation` dans la prochaine leçon.

---

# Partie 1 : mettre en place ton coffre

## Étape 1 : Télécharger le coffre de formation

On t'a préparé un coffre Obsidian prêt à l'emploi. Tout est déjà configuré :

- La **structure IPCRA** (Inbox, Projets, Casquettes, Ressources, Archives) : les dossiers où vont tes notes
- Les **skills** (`initialisation`, `depannage`, `done`, `weekly-review`, `inbox-processor`...) : des méthodes IA prêtes à utiliser, rangées dans `4 TOOLS`. `initialisation` t'aide à poser progressivement ton contexte ; `depannage` te guide quand quelque chose bloque
- Les **templates** (daily note, weekly note, projet, casquette, phase de vie) : pour créer des notes structurées en un clic
- Le **fichier AGENTS.md** (et sa copie `CLAUDE.md`) : la première chose que l'IA lit à son chargement, envoyée automatiquement avec ton prompt. Qui elle est, comment ton coffre s'organise, et surtout la règle qui fait tout : **selon la tâche, elle lit d'abord la note de contexte du projet ou de la casquette concernée**. Tu lui parles d'un projet, elle va lire le contexte de ce projet avant d'agir. C'est l'arbre de triage du workspace, c'est ce qui rend l'IA pertinente. Il contient aussi une règle de comportement importante : **l'IA n'écrit rien dans ton coffre sans ta demande ou ta permission explicite**, et elle n'écrit ni n'améliore ton contexte d'elle-même. Par défaut, elle te répond dans la conversation, et c'est toi qui décides de ce qui entre dans ton contexte. Les règles d'interaction de base sont incluses, tu pourras les personnaliser
- Le **fichier opencode.json** : la config qui indique une seule chose à OpenCode, où chercher tes skills (`Second Cerveau/4 TOOLS/skills`)

Tu n'as qu'à le télécharger, l'ouvrir dans Obsidian, et tu auras déjà 90 % du travail fait.

1. **Télécharge** le fichier ZIP ci-dessus
2. **Décompresse-le**
3. Le dossier obtenu s'appelle `Vault Prisme One Template` : **renomme-le immédiatement**. `Workspace` marche très bien. Et si tu veux personnifier ton IA, c'est le moment : c'est le dossier dans lequel tu ouvriras toujours ton IA, donc si tu la nommes Jarvis ou Bernard, ça fait sens que le dossier porte ce nom. Choisis un nom sans accent et sans espace, c'est plus propre pour le terminal et la sync
4. **Place-le dans un dossier qui n'est PAS synchronisé.** Pas dans Dropbox, pas dans Google Drive. La recommandation : tes `Documents` (s'ils ne sont pas synchronisés par iCloud ou OneDrive), ou ton Bureau

> **Pourquoi un dossier non synchronisé ?** La synchronisation de base du bootcamp, c'est Obsidian Sync (étape 4). Si iCloud ou Drive synchronise le même dossier en parallèle, les deux synchros se marchent dessus : conflits et fichiers dupliqués, parce qu'elles ne synchronisent pas de la même manière. Une seule synchronisation par dossier.

> **Important :** ne renomme pas les dossiers à **l'intérieur** du Workspace. La structure est pensée pour fonctionner avec l'IA. Tu peux par contre librement renommer le dossier racine.

  Mises à jour du template
  Le template évolue. La page de téléchargement ci-dessus garde **l'historique des versions** avec les améliorations de chacune : tu peux y revenir à tout moment pour récupérer la dernière version, ou retélécharger une version précédente (par exemple pour repiocher un fichier que tu as cassé).

---

## Étape 2 : Installer Obsidian

![Page d'accueil d'Obsidian](/images/ia-mars-2026/obsidian-homepage.png)

1. Va sur [obsidian.md/download](https://obsidian.md/download)
2. Télécharge la version pour ton système (Mac, Windows ou Linux)
3. Installe et lance l'application

> **Obsidian, c'est quoi ?** Un éditeur de notes en Markdown qui fonctionne 100 % en local sur ton ordinateur. Tes données restent chez toi. C'est ce qui permet à l'IA d'y accéder directement.

> **Tu ne connais pas Obsidian ?** Va voir la leçon [[semaine-1-naviguer-obsidian|Naviguer dans Obsidian]] pour les bases (créer une note, naviguer, lier, organiser).

---

## Étape 3 : Ouvrir ton coffre dans Obsidian

Une fois Obsidian lancé, ouvre ton coffre. **Attention au choix du dossier** : ce n'est pas le `Workspace` que tu ouvres, mais le sous-dossier `Second Cerveau` qui se trouve dedans.

1. Dans Obsidian, clique sur **« Open folder as vault »** (Ouvrir un dossier comme coffre)
2. Sélectionne le sous-dossier `Second Cerveau` à l'intérieur de ton `Workspace`
3. Clique sur **Ouvrir**
4. Au premier écran, indique que tu **fais confiance à l'auteur** du template et **active les plugins**. Le template n'en active qu'un : un calendrier qui s'affiche à droite de l'écran pour naviguer dans tes notes quotidiennes

### Pourquoi `Second Cerveau` et pas `Workspace` ?

Le `Workspace` est le dossier parent qui peut héberger plusieurs projets : ton coffre de notes, mais aussi plus tard un projet de code, un second cerveau d'entreprise, un bilan annuel avec ses fichiers Excel. La règle : on ne mélange pas les gros fichiers (code, tableaux, vidéos) avec le second cerveau, qui reste l'essence intellectuelle, tes notes et tes réflexions, comme dans un logiciel de prise de notes classique.

Or tu veux synchroniser uniquement tes notes avec Obsidian Sync, et n'avoir que tes notes sur ton téléphone. C'est pour ça que le coffre Obsidian, c'est uniquement le sous-dossier `Second Cerveau`, pas tout le workspace.

### Vérification rapide

Une fois ouvert, tu dois voir dans l'explorateur à gauche :

- `0 INBOX/`
- `1 PROJETS/`
- `2 CASQUETTES/`
- `3 RESSOURCES/`
- `4 TOOLS/`
- `5 ARCHIVE/`
- `_Import/`

Si tu vois tout ça, c'est bon. Ton coffre est ouvert.

---

## Étape 4 : Synchroniser ton coffre

L'objectif : que tes notes soient **accessibles partout** (ordi, téléphone), **sauvegardées dans le cloud** (au cas où ton ordinateur plante), et **chiffrées**.

### Notre recommandation : Obsidian Sync

C'est ce qu'on recommande officiellement pour le bootcamp. **4 € par mois**, et tu obtiens :

- **Chiffrement de bout en bout** : tes notes sont chiffrées pendant le transfert et sur les serveurs d'Obsidian, déchiffrées uniquement en local sur tes appareils. Personne d'autre que toi ne peut les lire, même pas Obsidian. Une confidentialité de niveau gestionnaire de mots de passe
- **Application mobile** : tes notes sont synchronisées sur Obsidian Mobile (iOS et Android)
- **Historique des versions** : tu peux remonter à n'importe quel état antérieur d'une note
- **Synchronisation rapide et stable**

Pour 4 € par mois, c'est imbattable.

### Configurer Obsidian Sync

1. Dans Obsidian, ouvre les **Réglages** (icône engrenage en bas à gauche)
2. Va dans l'onglet **« Compte »** et **crée un compte Obsidian** (ou connecte-toi)
3. Souscris au **plan Sync (4 €/mois)** depuis ton compte
4. Reviens dans Obsidian, va dans **Réglages → Sync** et active le **Core plugin Sync**
5. Clique sur **« Choisir un coffre distant »** puis **« Créer un nouveau coffre »**
6. Donne-lui un nom (par exemple `Second Cerveau`), et choisis la région **Europe** si tu es en Europe
7. **Définis un mot de passe d'encryption**, **différent de ton mot de passe de compte Obsidian** : si quelqu'un trouve ton mot de passe de compte, il ne pourra toujours pas déchiffrer tes notes. **Note-le précieusement** dans un gestionnaire de mots de passe. Sans lui, il n'y a aucun moyen de déchiffrer tes notes : personne ne peut le récupérer pour toi.
8. Clique sur **Connect**, confirme la fusion du contenu local et distant (le coffre distant est vide, tu ne perds rien), entre ton mot de passe d'encryption, puis clique sur **« Start syncing »**

Plus tard, tu pourras aussi inviter d'autres personnes à partager ce coffre distant depuis ces mêmes réglages.

### Synchroniser sur ton téléphone

1. Télécharge **Obsidian** depuis l'[App Store](https://apps.apple.com/app/obsidian/id1557175442) (iOS) ou le [Play Store](https://play.google.com/store/apps/details?id=md.obsidian) (Android)
2. Crée un nouveau coffre dans l'app mobile, **sans contenu local**
3. Active le plugin **Sync**, connecte-toi avec ton compte Obsidian, sélectionne le coffre distant que tu as créé
4. Entre ton mot de passe d'encryption
5. Lance la sync : toutes tes notes apparaissent sur ton téléphone

Tu as maintenant ton coffre sur ton ordi, sur ton téléphone, et sauvegardé dans le cloud.

### Les alternatives à Obsidian Sync

Si tu ne veux pas payer ou si tu veux plus de flexibilité, deux options principales :

  
    Syncthing
    Sync peer-to-peer entre tes appareils, gratuit, open source. Pas d'app mobile aussi propre qu'Obsidian Sync, mais ça fonctionne.
    [syncthing.net](https://syncthing.net/)
  
  
    GitHub / GitLab / Gitea
    Synchronisation via un repo git. Idéal si tu travailles déjà avec git. Permet aussi de collaborer en équipe sur un même coffre. En semaine 4, on installe Gitea sur ton propre serveur pour une version auto-hébergée.
    [github.com](https://github.com/)
  

La recommandation officielle reste **Obsidian Sync**. C'est ce qui marche le mieux out of the box, surtout pour le mobile.

---

# Partie 2 : installer ton IA

Maintenant que ton coffre vit dans Obsidian et qu'il est synchronisé, on passe à la couche IA.

## Étape 5 : Installer OpenCode Desktop

OpenCode Desktop est l'application qui va te permettre de travailler avec l'IA dans ton coffre.

  
  OpenCode Desktop : l'app native multi-modèle qu'on utilise dans le bootcamp.

1. Va sur [opencode.ai/download](https://opencode.ai/download)
2. Télécharge la version pour ton système (macOS Apple Silicon, macOS Intel, ou Windows)
3. Installe et lance l'application

> **Pourquoi OpenCode Desktop ?** C'est la recommandation de base pour tout le monde : plusieurs modèles dans la même interface, et tu choisis le bon modèle pour la bonne tâche. OpenCode est né d'une communauté open source de développeurs, pionniers des environnements IA qui donnent beaucoup d'outils et de capacités aux modèles. La version desktop met une interface propre sur cette puissance : surpuissant en arrière-plan parce que pensé pour le développement, très fiable, et largement suffisant pour notre knowledge work. Tout le détail est dans [[semaine-1-anatomie-systeme|Comprendre l'anatomie de ton système]].

> **Tu préfères Claude Code ou Codex ?** Mets cette leçon en pause, va voir le tutoriel de spécialisation ([[semaine-1-claude-code-coffre|Configurer Claude Code]] ou [[semaine-1-codex-coffre|Configurer Codex]]), puis reviens ici pour la fin de l'installation.

> **Tu veux un workflow terminal ?** Va voir [[semaine-1-utiliser-ia-terminal|Utiliser l'IA dans un terminal]].

---

## Pour rappel : l'heuristique, très simple

OpenCode est une interface. Derrière, il faut un moteur : un modèle, servi par un provider. Avant de configurer OpenCode, il te faut donc un abonnement ou un compte chez un provider, sinon tu seras bloqué. Le choix se résume à une seule question : ta sensibilité sur la vie privée.

  
    Pas d'enjeu de confidentialité
    Un abonnement ChatGPT, ouvert dans OpenCode. Fais seulement l'étape 6.
  
  
    Entre les deux : surtout du public, quelques tâches sensibles
    L'abonnement ChatGPT pour le quotidien, plus OpenRouter au token pour router les tâches sensibles (journaling, données clients) vers un provider privé. Quelques euros par mois en plus. Fais les étapes 6 et 7A.
  
  
    Vie privée avant tout
    Tu ne veux pas de ChatGPT ni de Claude : un abonnement Synthetic, des modèles open source en zéro rétention (ZDR), tes requêtes effacées dès que la réponse est rendue. Va directement à l'étape 7B.
  

Ne surcomplexifie pas le choix : suis l'heuristique, fais un choix, tiens-t'y. Tu réarbitreras après un mois de bootcamp, en fonction de ton usage réel et de l'évolution de ta sensibilité sur tes données.

---

## Étape 6 : Prendre un abonnement ChatGPT

Pour les tâches sans enjeu de privacy (présentations, sites web, brainstorming, contenu public), un abonnement ChatGPT est le plus rentable. Il s'intègre directement dans OpenCode Desktop, sans coût marginal à l'usage.

1. Va sur [chatgpt.com](https://chatgpt.com) et crée un compte (ou connecte-toi)
2. Souscris au plan **ChatGPT Plus (20 €/mois)**

> **Tu as déjà un abonnement Claude ?** Tu peux l'utiliser dans OpenCode via **Claude Agent** : installe Claude Code **2.1.248 minimum**, connecte-toi avec `claude auth login`, puis choisis **Claude Agent** dans `/connect` et un modèle dans `/models`. Claude Code doit être sur la même machine que le serveur OpenCode ; les workspaces distants ne sont pas pris en charge. L'usage consomme les limites de ton forfait. Une clé API Anthropic utilise une facturation à l'usage distincte. Suis le [[semaine-1-opencode|tutoriel Claude Agent dans OpenCode]], ou utilise [[semaine-1-claude-code-coffre|Claude Code seul]] si tu préfères son interface.

**Attention à la version d'OpenCode :** la procédure Claude Agent est documentée pour [OpenCode V2](https://opencode.ai/v2/docs/claude-agent). Dans l'installation V1.18.33 contrôlée, **Anthropic** demande uniquement une clé API. Si Claude Agent n'est pas disponible dans ta version, garde Claude Code seul pour utiliser ton abonnement.

### Important : désactive l'entraînement sur tes données

Par défaut, OpenAI utilise tes conversations pour entraîner ses futurs modèles. Désactive-le.

1. Clique sur ta photo de profil en haut à droite, puis **Settings**
2. Va dans **Data Controls**
3. Désactive l'option **« Improve the model for everyone »** (ou « Améliorer le modèle pour tout le monde »)

Cela empêche OpenAI de stocker et réutiliser tes prompts pour l'entraînement.

---

## Étape 7 : Configurer tes providers zéro rétention (ZDR)

Pour les **tâches publiques** (présentations, sites web, brainstorming, contenu destiné à sortir), un modèle **puissant et peu cher** comme **ChatGPT** (étape 6) suffit largement.

Mais dès que tu manipules des **données qui te concernent personnellement** ou des **données clients**, il te faut des **modèles privés**, qui ne stockent ni ne réutilisent tes requêtes (ZDR, pour Zero Data Retention). C'est un réflexe à mettre en place **dès le début**, avant que tes données sensibles ne soient déjà passées ailleurs.

Choisis tes providers selon l'heuristique du bootcamp :

| Situation | Recommandation |
| --- | --- |
| Pas d'enjeu de confidentialité | Abonnement ChatGPT (GPT 5.6), connexion OAuth dans OpenCode (étape 6) |
| Données sensibles occasionnelles | Abonnement ChatGPT + OpenRouter (clé API, ZDR activé) pour les cas sensibles : option 7A |
| Données sensibles au quotidien | Abonnement Synthetic AI (GLM ou DeepSeek, ZDR) : option 7B |
| Option puissance max | Opus 5, selon les modèles accessibles à ton compte, via Claude Agent dans OpenCode ou Claude Code seul |

Tu peux prendre une seule option, ou les combiner selon ton usage :

  
    Option 7A
    OpenRouter (au token)
    Tous les modèles open source avec une seule clé, ZDR activable. Tu paies à la consommation : le bon choix si tes cas sensibles sont occasionnels.
  
  
    Option 7B
    Synthetic AI (abonnement)
    GLM 5.3 Flash en ZDR, à prix fixe, sans compter les tokens. Plus rentable que le paiement au token si tes données sensibles sont quotidiennes.
  
  
    Option 7C
    Aller plus loin
    Comparer d'autres providers : acteur 100 % européen, plan illimité pour usage agent intensif.
  

La logique entre les deux : au token (7A), c'est moins cher qu'un abonnement tant que ton usage privé reste ponctuel. Si tu consommes beaucoup de tokens ZDR, l'abonnement (7B) devient plus avantageux, avec des limites plus généreuses pour un montant fixe par mois.

### Option 7A : OpenRouter (au token, cas sensibles occasionnels et tests)

OpenRouter n'a aucun serveur en propre : la plateforme est connectée à quasiment tous les hébergeurs de la planète (Fireworks, DeepInfra, Novita, SiliconFlow...). Pour un modèle donné, elle route automatiquement ta demande vers le meilleur hébergeur à l'instant T, le moins cher et le plus rapide, au lieu que tu aies un compte chez chacun. Et elle respecte tes exigences : avec le ZDR activé, elle exclut d'office les hébergeurs qui n'ont pas signé l'engagement zéro rétention.

C'est ta porte d'entrée au token, avec une seule clé API et une seule facture : pour les **cas sensibles occasionnels** (avec le ZDR forcé), pour **tester** de nouveaux modèles à la demande, et pour **GLM 5.3 Flash au token** (ultra bon marché : environ 0,20 $ le million de tokens en entrée, 0,50 $ en sortie). Important : **force le ZDR** (Zero Data Retention) pour que tes requêtes ne soient ni stockées ni réutilisées.

#### Créer ton compte

1. Va sur [openrouter.ai](https://openrouter.ai) et crée un compte (ou connecte-toi avec Google/GitHub)

#### Activer le ZDR

C'est l'étape qui rend ton usage **privé**, à faire avant de générer ta clé :

1. Dans OpenRouter, clique sur ta photo de profil en haut à droite puis **Settings**
2. Va dans **Privacy** (ou **Data Controls**)
3. Dans la section **Zero Data Retention**, coche toutes les cases : quel que soit le modèle, tu veux du ZDR. Laisse le reste désactivé juste en dessous
4. OpenRouter ne routera désormais ta requête **que vers des providers qui ont signé un engagement ZDR**. Tes prompts sont effacés dès que la réponse est rendue, ni stockés ni utilisés pour l'entraînement.

#### Mettre du crédit

1. Va dans **Credits** (ou **Billing**)
2. Ajoute **20 €** de crédit pour commencer, et observe ta consommation le premier mois. Si tu routes seulement tes cas sensibles vers OpenRouter et que le reste passe par ton abonnement ChatGPT, ces 20 € durent plusieurs mois. Si tu n'utilises que ça, compte environ un mois.
3. Optionnel : active **l'auto-top-up** pour recharger automatiquement quand tu descends sous un seuil
4. Optionnel : configure des **spending limits** (limites de dépense par jour/mois) pour éviter les surprises

#### Générer ta clé API

1. Va dans **Keys**
2. Crée une nouvelle clé API, donne-lui un nom (par exemple `OpenCode Desktop`)
3. **Copie la clé** et garde-la précieusement dans ton gestionnaire de mots de passe : elle ne te sera plus jamais réaffichée. Garde la fenêtre ouverte, tu la colleras dans OpenCode à l'étape 9

### Option 7B : Synthetic AI (abonnement, données sensibles au quotidien)

Si tu manipules des **données clients ou sensibles au quotidien**, on te recommande **Synthetic AI**. Contrairement à OpenRouter, Synthetic possède ses propres serveurs : c'est une boîte d'inférence qui optimise des machines et fait tourner les modèles open source dessus. Leur abonnement te donne **GLM ou DeepSeek en ZDR** (zéro rétention), à prix fixe, sans compter les tokens.

Pourquoi eux : leurs datacenters sont mille fois plus petits que ceux d'OpenAI, mais l'interface est impeccable, le service fiable, les meilleurs modèles open source toujours disponibles, et c'est quasiment le seul acteur du marché à combiner une vraie politique ZDR avec un modèle d'abonnement qui ne fait pas exploser le budget.

#### Créer ton compte et t'abonner

1. Va sur [synthetic.new](https://synthetic.new/?referral=jhBi88o8juvemeR) et crée un compte (ce lien de parrainage t'offre des crédits pour tester)
2. Souscris à un **pack d'abonnement (dès 9 $/mois)** : des requêtes régulées comme chez OpenAI ou Anthropic par une limite hebdomadaire et une limite sur 5 heures. Besoin de plus : tu ajoutes des packs
3. Récupère ta **clé API Synthetic** dans **API → Overview** et garde-la dans ton gestionnaire de mots de passe
4. Tu la connecteras dans OpenCode à l'étape 9, puis tu sélectionneras **GLM** ou **DeepSeek** comme modèle privé

  La logique de la stack
  ChatGPT pour tout ce qui n'a pas d'enjeu de confidentialité, Synthetic AI **en abonnement** pour ton usage sensible quotidien sur les meilleurs modèles open source (GLM, DeepSeek), OpenRouter **au token** pour les cas sensibles occasionnels et les tests.

### Option 7C : Aller plus loin sur les providers

OpenRouter et Synthetic couvrent déjà l'essentiel. Si tu veux comparer d'autres providers ou avoir un plan B (acteur européen, plan illimité pour usage agent intensif), va voir la leçon [[semaine-1-choisir-modele-ia|Choisir son modèle IA]] qui détaille les providers que je recommande.

  Note
  
    Pour démarrer, [OpenRouter](https://openrouter.ai) en mode ZDR couvre 95 % des cas. Si tu veux ensuite aller plus loin (acteur 100 % européen, alternative pour usage agent intensif, plan illimité), va voir la [[semaine-1-choisir-modele-ia|leçon dédiée]] qui compare les providers que je recommande.
  

---

## Étape 8 : Ouvrir ton Workspace dans OpenCode Desktop

Maintenant on connecte tout dans OpenCode.

1. Lance **OpenCode Desktop**
2. Clique sur le bouton **+** (**« Add project »** / **« Ajouter un projet »**, ou **« Open workspace »** selon ta version)
3. Sélectionne le dossier **`Workspace`** (le parent, pas `Second Cerveau`). C'est l'inverse d'Obsidian, et c'est voulu : l'IA s'ouvre toujours à l'échelle du workspace pour voir tous tes projets, y compris ceux que tu ajouteras plus tard.
4. OpenCode lit automatiquement le fichier `AGENTS.md` à la racine et charge le contexte

---

## Étape 9 : Connecter tes providers

Dans OpenCode Desktop, tu vas maintenant connecter ChatGPT et les providers que tu as choisis selon l'heuristique (Synthetic AI et/ou OpenRouter).

  ChatGPT : connexion par abonnement, pas par clé API
  Quand tu connectes ChatGPT, connecte-toi **via ton abonnement (login ChatGPT Plus)**, **surtout pas avec une clé API**. Avec le login, ton abonnement est déjà payé : aucun coût marginal. Une clé API, elle, facture **au token** et la note grimpe très vite.

  Tu utilises ChatGPT Business ?
  Les étapes ci-dessous valent aussi avec ChatGPT Business, à condition que ton organisation autorise l'usage du plan dans OpenCode.
  
1. OpenCode est autorisé dans l'accès externe de l'organisation.
2. Le plan peut être partagé avec les services tiers dans les limites d'utilisation du workspace Business.

  Ces deux réglages sont dans l'[Admin Console OpenAI](https://admin.openai.com). Si tout est autorisé et que la connexion échoue encore, consulte la [documentation OpenAI](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites), puis contacte leur support avec le message d'erreur exact.
  Ne contourne pas ce blocage avec une clé API sans décision consciente : elle est facturée à l'usage et ne réutilise pas ton abonnement ChatGPT.

1. Ouvre les **Settings** d'OpenCode (icône engrenage ou raccourci selon ta version)
2. Va dans la section **Providers** (**Fournisseurs**)
3. **Connecte ChatGPT** :
   - Clique sur **Connect OpenAI**, puis sélectionne l'option de connexion à ton compte ChatGPT par navigateur, y compris avec ChatGPT Business. Le libellé peut varier selon ta version ; ne choisis pas l'option qui demande une clé API, facturée au token
   - Une fenêtre s'ouvre dans ton navigateur : choisis ton compte ChatGPT puis, si OpenAI le demande, ton workspace Business et l'usage du plan. Autorise la connexion : les modèles OpenAI apparaissent dans OpenCode
4. **Connecte OpenRouter** (si tu as pris l'option 7A) :
   - Clique sur **« Voir plus de fournisseurs »** et cherche **OpenRouter**
   - Colle la clé API que tu as générée à l'option 7A
5. **Connecte Synthetic AI** (si tu as pris l'option 7B) :
   - Clique sur **« Voir plus de fournisseurs »** et cherche **Synthetic**
   - Colle la clé API récupérée à l'option 7B, puis coche **GLM** ou **DeepSeek** (le meilleur du moment) : c'est ton modèle privé
6. Vérifie que tu peux sélectionner des modèles dans le sélecteur (tu devrais voir GLM 5.3 Flash, GPT 5.6, etc.)

### Fais le ménage dans les modèles

Toujours dans les Settings, va dans **Models** : pour chaque fournisseur connecté, des modèles sont cochés ou décochés. **Décoche tout ce que tu n'utiliseras pas**, pour ne pas sélectionner le mauvais modèle par erreur ensuite.

En particulier, OpenCode propose par défaut ses propres modèles hébergés : on ne te les recommande pas, leur politique de confidentialité n'est pas au niveau. Désactive-les, ainsi que les fournisseurs que tu n'utilises pas (le fournisseur API Anthropic si tu utilises seulement ton abonnement via Claude Agent) et la grande majorité des modèles OpenRouter : garde ceux de la stack.

  Les modèles à utiliser par défaut (liste actualisée)
  
- Via ton abonnement ChatGPT : GPT 5.6
- Le modèle privé, sur Synthetic ou OpenRouter ZDR : GLM ou DeepSeek
- L'option puissance max : Opus 5, selon ton compte, via Claude Agent dans OpenCode ou Claude Code seul

  Cette liste est mise à jour en fonction de la date à laquelle tu lis ce tutoriel. La référence toujours à jour : la leçon [[semaine-1-choisir-modele-ia|Choisir son modèle IA]].

### Teste chaque provider

1. Clique sur ton projet, puis sur **« Nouvelle session »**
2. Choisis un modèle d'un de tes providers dans le sélecteur
3. Envoie une question, par exemple « Qui suis-je ? ». L'IA répondra à partir du contexte du template, encore vide puisque tu n'as pas lancé l'initialisation : c'est normal. L'important, c'est qu'**une réponse arrive** : la connexion fonctionne
4. Refais ce test pour **chaque provider connecté** avant de lancer `initialisation`

Tu es prêt.

  Deux skills pour prendre en main ton second cerveau
  
    Les skills `initialisation` et `depannage`, conçus par Sven, sont inclus dans le nouveau template.
    **`initialisation` : commence par le socle.** Tu choisis comment l'IA t'appelle, le nom que tu lui donnes et sa façon de te répondre. Elle t'aide ensuite à décrire qui tu es, tes casquettes et les projets que tu choisis. Tu avances par blocs, avec une pause proposée à la fin de chacun et une fiche pour reprendre. Ton parcours, ta vision, ta phase de vie et l'enrichissement de tes notes sont ensuite des approfondissements facultatifs. On le lance dans la [[semaine-1-vault-perso|leçon d'initialisation]].
    **`depannage` : comprendre avant de modifier.** Si quelque chose bloque ou si une consigne te paraît obscure, ce skill t'aide à comprendre le problème et les pistes possibles. Il explique les choix ; avant une correction, il doit montrer le changement, demander ton accord et sauvegarder le fichier. S'il faut passer le relais, il prépare un message pour le support à relire avant envoi.
    Pour l'utiliser dans OpenCode V2, tape `@depannage`, sélectionne le skill accompagné de sa description, puis décris ce que tu observes et ce que tu attendais. Si OpenCode ne démarre pas, contacte directement le [support](https://audeon.fr/plateforme/ia-novembre-2026/support).
  

---

## Si tu rencontres un problème

**Obsidian ne voit pas mes dossiers IPCRA**
Tu as probablement ouvert le mauvais dossier. Tu dois ouvrir `Second Cerveau` (le sous-dossier), pas `Workspace` (le parent). Refais l'étape 3.

**Obsidian Sync ne synchronise pas**
- Vérifie que ton abonnement Sync est bien actif dans ton compte Obsidian
- Vérifie que le plugin Sync est activé (Réglages → Plugins core → Sync)
- Vérifie que tu utilises le bon coffre distant et le bon mot de passe d'encryption

**J'ai perdu le mot de passe d'encryption Obsidian Sync**
Personne ne peut le récupérer pour toi. C'est le prix du chiffrement de bout en bout. Si tu l'as perdu, la seule solution est de supprimer le coffre distant et d'en créer un nouveau (tu réuploades alors ton coffre local).

**OpenCode Desktop ne trouve pas les skills**
Vérifie que tu as bien ouvert `Workspace` (et pas `Second Cerveau` ni le `Default Project`) dans OpenCode. Le `Default Project` est un dossier vide qu'OpenCode Desktop crée dans tes Documents au premier lancement : un point de départ générique, pas ton projet. Le fichier `opencode.json` à la racine de ton `Workspace` indique où chercher les skills (`./Second Cerveau/4 TOOLS/skills`). Si OpenCode reste sur le `Default Project`, ou ouvre directement `Second Cerveau`, il ne trouve pas ce fichier. Le nom du projet actif s'affiche en haut à gauche : ce doit être ton `Workspace`.

**Le compte ChatGPT ne se connecte pas dans OpenCode**
Si tu utilises ChatGPT Business, vérifie d'abord les deux réglages de ton organisation dans l'encadré ci-dessus. En dernier recours seulement, tu peux créer une clé API sur [platform.openai.com/api-keys](https://platform.openai.com/api-keys) et la coller dans OpenCode. Attention : la clé API facture **au token**, ce qui chiffre vite. Privilégie toujours le **login ChatGPT** : ton abonnement est déjà payé, aucun coût marginal.

**ZDR pas trouvable dans OpenRouter**
L'option peut être dans **Settings → Privacy**, **Settings → Data Controls**, ou **Account → Preferences** selon la version. Cherche « Zero Data Retention » dans les réglages.

**Le provider refuse ou ne répond pas (`User not found`, crédits, rate limit...)**
Ces messages viennent du provider (le service qui fait tourner ton modèle, comme OpenRouter), pas de ton coffre ni de ton installation. La méthode :
- lis le message : il nomme ce qui bloque (la clé, les crédits ou le quota) ; vérifie ce point sur le site du provider (ta clé dans **Keys**, tes crédits dans **Credits**) ;
- dans la même session, sélectionne un modèle chez un autre fournisseur et renvoie la même demande : s'il répond, ton installation est saine, corrige ce que le message nommait ;
- si la même erreur revient sur tous les fournisseurs, le souci est dans la liaison d'OpenCode : lance le skill [@depannage](https://audeon.fr/api/templates/second-cerveau-fr/depannage/download), qui diagnostique avec toi et prépare le message pour le support si besoin. Le [guide de dépannage d'OpenCode](https://opencode.ai/docs/troubleshooting/) couvre aussi ces cas.

---

## Checklist

> **Output attendu :** ton coffre vit dans Obsidian et est synchronisé. OpenCode Desktop est ouvert sur ton workspace avec tes providers connectés (choisis selon l'heuristique) et testés chacun avec un « Qui suis-je ? ». Tu es prêt à lancer `initialisation` dans la prochaine leçon.

---

## La suite

La prochaine étape : **lancer `initialisation`** dans OpenCode Desktop. Tu commences par le socle, puis tu choisis les approfondissements utiles, en une ou plusieurs sessions. Ensuite, tu connecteras tes outils avec le skill `connect-tool` : c'est l'objet de la leçon [[semaine-1-installer-outils-ia|Connecter ses outils IA]].

Le réflexe à retenir dès maintenant : les tâches confidentielles partent vers ton modèle privé (GLM ou DeepSeek, via Synthetic ou OpenRouter), les tâches publiques vers ton abonnement ChatGPT, généreux sur des modèles puissants.

Si tout n'est pas encore parfaitement clair, c'est normal : on est allé au plus vite vers un système qui fonctionne. Les leçons suivantes ajoutent les étages de compréhension, dans l'ordre : OpenCode en détail, la structure du second cerveau, l'initialisation, les modèles. Suis les tutoriels dans l'ordre, et à la fin de la semaine, les zones de flou seront couvertes.

> Va à la leçon suivante : [[semaine-1-vault-perso|Initialiser son vault avec `initialisation`]].