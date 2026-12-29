Dans ce tutoriel : ce qu'est Hermes Agent, si tu devrais l'installer, comment l'installer proprement chez toi, puis une démonstration de son utilisation. La vidéo n'a pas de script, mais tout est récapitulé ici, avec le prompt d'installation.

---

## C'est quoi Hermes Agent ?

Hermes Agent, c'est un agent **open source** : tout son code peut être retrouvé et audité sur GitHub. Il est créé par **Nous Research**, un collectif de développeurs qui veulent pousser l'IA agentique personnelle. Ils ont des valeurs fortes (va lire leur manifeste) : la souveraineté, chacun devrait posséder ses propres agents, et des agents qui apprennent de toi. Leur devise : *the agent that grows with you*.

C'est un projet communautaire extrêmement actif. J'ai fait mes mises à jour il y a très peu de temps, et j'avais déjà des milliers de commits de retard.

  
    Le bon côté
    
- Tu bénéficies de toutes les meilleures idées d'orchestration. Si quelqu'un crée une fonctionnalité quelque part, elle sera sur Hermes quelques jours plus tard (le kanban, le mode bot…).
- Énormément de plugins faits par la communauté.
- Tu possèdes ta boucle agentique et tes données.

  
  
    Le revers de la médaille
    
- C'est relativement instable : tu auras régulièrement des bugs, surtout sur les nouvelles fonctionnalités.
- C'est une surface d'attaque supplémentaire : tout le monde peut lire le code, donc tout le monde peut y trouver des failles, et viser les instances Hermes exposées sur Internet.

  

![Site officiel de Hermes Agent : la documentation de Nous Research (hermes-agent.nousresearch.com)](/images/ia-mars-2026/hermes-officiel.png)

> Le site et le dépôt officiels : [github.com/NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) et la doc [hermes-agent.nousresearch.com](https://hermes-agent.nousresearch.com/docs). Méfie-toi des sites tiers qui surfent sur le nom.

### Concrètement, ce que c'est

À la base, Hermes, c'est la même chose qu'OpenCode : une boucle agentique qui donne à un LLM accès à plein d'outils et lui permet de raisonner sur plusieurs tours. Par-dessus, ils ont construit tout un écosystème.

  
    Le socle, comme OpenCode
    Une boucle agentique
  
  +
  
    
      Des canaux de messagerie
      Telegram, Discord, WhatsApp… qui appellent tous la même boucle en arrière-plan
    
    
      Des capacités
      Skills, MCP, plugins, outils
    
    
      Des modes d'orchestration
      Profils, bots, kanban, tâches programmées
    
  

Si tu veux te simplifier la vie, pense que c'est exactement OpenCode en termes de design. La différence : OpenCode est un agent de code généraliste, avec très peu de partis pris. Hermes, lui, en a beaucoup : l'agent doit s'auto-améliorer, et on donne à l'utilisateur beaucoup d'interfaces et de canaux de messagerie.

---

## Faut-il l'installer ?

  
    Tu travailles devant ton ordinateur
    OpenCode sera nettement meilleur
    Pour parler à ton système quand tu es devant ton ordinateur, et pour toutes les tâches complexes : une boucle agentique simple, que tu contrôles, qui fonctionne parfaitement et qui ne change pas tous les deux jours.
  
  
    Tu veux un assistant joignable de partout
    Hermes prend son sens
    Un assistant personnel que tu contactes depuis Telegram, WhatsApp, Discord. C'est mon usage : un agent que j'ai avec moi en déplacement, pour les toutes petites tâches de calendrier, de mails, ou des questions sur mon planning pendant le trajet en bateau.
  

Et pour avoir ce bénéfice, il faut que le cœur de Hermes tourne sur une machine toujours allumée. C'est la notion clé de cette installation.

---

## Le runtime et les interfaces d'accès

Hermes a toujours deux parties.

  
    
      Le backend, le runtime
      Là où tourne la boucle agentique
      Là où l'IA est appelée et où les outils s'exécutent. Une machine toujours allumée : ton VPS, un NAS, un ordinateur qui reste branché chez toi.
    
    
      Les interfaces d'accès, qui contactent toujours le même runtime
      
        L'application desktop
        Telegram
        WhatsApp
        Discord
        L'interface web
        Mail, SMS, webhook…
      
    
  

Ma config : je ne fais pas tourner le runtime sur mon Mac. Il tourne sur mon NAS, un ordinateur toujours allumé chez moi. Je prends souvent le ferry pour aller en ville. Le matin, je travaille une heure chez moi, je lance des tâches dans Hermes, puis je pars. Je veux que la tâche continue de tourner et pouvoir la reprendre à distance, sans que tout s'arrête parce que mon ordinateur s'est mis en veille.

Si tu n'as pas d'ordinateur toujours allumé chez toi, tu as probablement un VPS à ce stade de la formation : mets le runtime dessus. Il reste allumé, tu peux le contacter en permanence, et tes tâches programmées se lancent même quand ton ordinateur est éteint.

### Les trois façons de l'installer

  
    Pour tester
    Tout en local
    Tu télécharges l'application desktop (Download, macOS) et tu suis les étapes d'installation. Tout est sur ta machine, il n'y a aucune connexion à faire. Mais Hermes s'arrête quand ton ordinateur dort.
  
  
    Recommandé
    Runtime distant + app desktop
    Le runtime sur ton VPS ou ton NAS, l'application desktop sur ton Mac connectée à ce runtime, le tout dans un réseau privé Tailscale. C'est ton agent principal qui fait toute la configuration avec le prompt plus bas.
  
  
    Sans rien gérer
    L'offre hébergée de Nous Research
    C'est comme ça que Nous Research gagne de l'argent : ils hébergent ton Hermes, joignable de partout, et tu leur achètes des crédits (ils prennent une marge sur les tokens). Moins bon pour la souveraineté de tes données, mais raisonnable si tu ne veux pas gérer plusieurs machines.
  

Tu peux aussi mélanger : certains profils qui tournent en local, d'autres sur le serveur. Quand tu crées un profil, tu choisis où il tourne.

---

## La sécurité : pas d'exposition sur Internet, un réseau privé Tailscale

Pour relier le runtime de ton serveur et ton ordinateur, tu pourrais exposer Hermes sur Internet, sur un nom de domaine ou par ton adresse IP, protégé par un mot de passe. Ça ouvre énormément de vulnérabilités : un mot de passe peut être forcé, et tu t'exposes à beaucoup plus de failles. Je ne te le recommande pas.

À la place, on crée un **VPN privé** avec un outil qui s'appelle **Tailscale**. Il ne contient que quelques appareils : les tiens.

  Ton réseau Tailscale
  
    
      Ton iPhone
      Ton Mac
      Ton NAS
      Ton VPS · runtime Hermes
    
  
  
    Chez toi : Tailscale voit que tes appareils sont sur le même réseau, tout passe directement en local, rien ne part sur d'autres serveurs.
    Dehors : il crée un réseau virtuel, comme si tes appareils étaient sur le même réseau.
    Les autres : quelqu'un qui n'est pas dans ton Tailscale n'a aucun moyen d'atteindre ton Hermes.
  

C'est la manière la plus sécurisée d'avoir un même runtime Hermes accessible depuis plusieurs appareils. Tailscale a d'autres avantages : accéder à des services auxquels tu n'aurais pas accès en temps normal, ou faire des sortes d'AirDrop entre tes appareils. Installe-le sur ton iPhone, ton Mac et la machine toujours allumée : le prompt plus bas s'en charge et te guide.

---

## Ce qu'il te faut avant de lancer le prompt

| # | Information | Où la trouver |
|---|---|---|
| 1 | **La machine toujours allumée** et son accès SSH | Ton VPS (`Infrastructure.md`) ou ton NAS |
| 2 | **Un compte Tailscale** | [tailscale.com](https://tailscale.com), gratuit pour un usage perso |
| 3 | **Ton provider de modèle** | Ton compte ChatGPT, ou une clé API (OpenRouter, Synthetic, etc.) |
| 4 | **(Optionnel) Un bot Telegram** | Token via @BotFather et ton User ID via @userinfobot, comme dans [[semaine-3-ia-opencode|Installer OpenCode sur ton serveur]] |

Ton second cerveau doit déjà être synchronisé sur la machine toujours allumée (sinon, la Phase 0 te le signale et le prompt d'OpenCode sur serveur t'explique comment faire).

---

## Installation (via ton IA)

Ouvre **OpenCode** (ou Claude Code) sur ton ordinateur, dans ton workspace, et colle ce prompt en remplaçant les valeurs entre crochets. C'est ton agent principal qui installe le runtime, relie l'application desktop et sécurise le tout : tu n'as pas 36 000 étapes à faire.

````
Tu vas installer Hermes Agent (Nous Research) pour moi : le runtime (backend)
sur une machine toujours allumée, l'application desktop sur mon ordinateur
connectée à ce runtime, le tout relié par un réseau privé Tailscale.
Hermes ne doit JAMAIS être exposé sur Internet (pas de nom de domaine, pas
de port ouvert sur l'IP publique, pas de reverse proxy public).

[Infos]
- Machine toujours allumée : [VPS ou NAS]
- Accès SSH : [ex : ssh -p 2222 root@TON_IP, ou l'alias de ma config SSH]
- Provider de modèle : [compte ChatGPT / clé OpenRouter / clé Synthetic / autre]
- (Optionnel) Token bot Telegram : [TOKEN_BOTFATHER]
- (Optionnel) Mon Telegram User ID : [TON_TELEGRAM_USER_ID]

============================================================
PHASE 0 : LIRE LA DOC ET INSPECTER (AVANT de toucher au serveur)
============================================================

1. Lis la documentation officielle à jour, ne te fie PAS à ta mémoire :
   - https://hermes-agent.nousresearch.com/docs (installation Linux, gateway,
     dashboard, application desktop et connexion à un runtime distant,
     profils, skills, mémoire)
   - https://tailscale.com/kb (installation Linux, macOS, iOS)
   Résume-moi la procédure actuelle avant de lancer quoi que ce soit.

2. Sur mon ordinateur, localise :
   - le dossier de skills de mon second cerveau (par défaut
     "Second Cerveau/4 TOOLS/skills", sinon lis le skills.paths de mon
     opencode.json) ;
   - mon AGENTS.md ;
   - les MCP configurés dans ma config OpenCode (sans afficher les secrets).

3. Sur la machine toujours allumée (en SSH) :
   - vérifie l'OS, l'espace disque, et si un utilisateur dédié "ia"
     existe (sinon propose de le créer, comme pour OpenCode sur serveur) ;
   - retrouve où mon second cerveau est synchronisé (ex : /opt/workspace/...).
     S'il n'y est pas, arrête-toi et dis-le-moi.

4. Présente-moi un récap (machine, chemin du coffre et des skills côté
   serveur, MCP trouvés) et demande-moi quels MCP je veux dans Hermes.
   Attends ma réponse.

============================================================
PHASE 1 : TAILSCALE (le réseau privé)
============================================================

5. Installe Tailscale sur la machine toujours allumée (procédure officielle),
   lance "tailscale up" et donne-moi le lien d'authentification à ouvrir.
   Active MagicDNS si ce n'est pas fait, et note le nom Tailscale de la
   machine (ex : mon-vps.tailXXXX.ts.net) et son IP 100.x.y.z.

6. Guide-moi pour installer Tailscale sur mon Mac (application officielle)
   et sur mon iPhone (App Store), connectés au même compte.
   Vérifie depuis mon Mac que la machine répond sur son adresse Tailscale.
   Attends ma confirmation à chaque appareil.

============================================================
PHASE 2 : INSTALLER LE RUNTIME HERMES (sur la machine toujours allumée)
============================================================

7. En tant qu'utilisateur ia, installe Hermes selon la procédure officielle
   lue en Phase 0. Vérifie : hermes --version

8. Les secrets vont dans ~/.hermes/.env (chmod 600), jamais en clair dans
   config.yaml ni dans le chat.

============================================================
PHASE 3 : MODÈLE, SKILLS, CONTEXTE, MCP
============================================================

9. Provider : configure celui que je t'ai donné (connexion à mon compte
   ChatGPT si c'est mon choix, sinon ma clé API). Demande-moi la clé au
   moment où tu en as besoin. Propose-moi un modèle principal (main model)
   et attends ma validation.

10. Skills : fais en sorte que Hermes voie MES skills, ceux de mon second
    cerveau synchronisé, en pointant sa config vers ce dossier (par ex.
    skills.external_dirs dans ~/.hermes/config.yaml, selon la doc à jour).
    Vérifie qu'il liste bien mes skills, dont /done et la weekly review.
    N'installe aucun skill de catalogue ou de bibliothèque.

11. Contexte : le SOUL.md du profil par défaut joue le rôle de mon AGENTS.md.
    Propose-moi un SOUL.md construit à partir de mon AGENTS.md (chemins
    adaptés au serveur) et attends ma validation avant de l'écrire.

12. MCP : ajoute les MCP que j'ai validés en Phase 0, avec leurs secrets
    dans ~/.hermes/.env. Pour ceux qui demandent une connexion OAuth,
    dis-moi quelle commande lancer.

============================================================
PHASE 4 : COUPER L'AUTO-APPRENTISSAGE (obligatoire)
============================================================

13. Désactive la création automatique de skills par Hermes : il ne doit
    JAMAIS écrire ses propres skills.

14. Désactive la mémoire persistante automatique (persistent memory :
    MEMORY.md et USER.md, profil utilisateur). N'installe aucun plugin
    de mémoire (Hindsight ou autre).

15. Mon contexte reste intentionnel : les seuls retours d'expérience passent
    par mes skills (/done, weekly review, inbox processor).
    Vérifie ces trois réglages dans la config et montre-les-moi.

============================================================
PHASE 5 : SERVICES (gateway + dashboard), ACCESSIBLES UNIQUEMENT VIA TAILSCALE
============================================================

16. Crée des services systemd (User=ia, Restart=always) pour le gateway
    (messagerie, tâches programmées, kanban) et pour le dashboard / l'API à
    laquelle l'application desktop se connecte, selon la doc.

17. Le dashboard doit écouter UNIQUEMENT sur l'adresse Tailscale de la
    machine (ou en local + Tailscale Serve), jamais sur 0.0.0.0 ni sur l'IP
    publique. Active la connexion par mot de passe (sign in) et demande-moi
    le mot de passe à ce moment-là.

18. Vérifie :
    - depuis mon Mac (dans Tailscale), l'URL du dashboard répond ;
    - depuis l'IP publique, le port ne répond PAS.
    Ne touche pas au firewall géré par Cloudron s'il y en a un.

============================================================
PHASE 6 : L'APPLICATION DESKTOP SUR MON ORDINATEUR
============================================================

19. Guide-moi pour télécharger l'application desktop officielle
    (Download, macOS) depuis le site de Hermes.

20. Guide-moi écran par écran :
    - Settings > Gateway : mode Remote Gateway, avec l'URL Tailscale de la
      machine (ex : http://mon-vps.tailXXXX.ts.net:PORT) ;
    - Sign in avec le mot de passe défini en Phase 5 ;
    - Providers et main model : vérifie qu'on retrouve ceux de la Phase 3.
    Envoie une question test et vérifie qu'elle tourne bien sur le runtime
    distant (et pas en local).

============================================================
PHASE 7 : (OPTIONNEL) TELEGRAM
============================================================

21. Si je t'ai donné un token : configure le canal Telegram du gateway,
    n'autorise QUE mon User ID. Envoie /new au bot, puis une question, et
    vérifie que la session apparaît aussi dans l'application desktop.

============================================================
PHASE 8 : RÉGLAGES DE CONFORT ET INFRASTRUCTURE.MD
============================================================

22. Demande-moi si je veux l'archivage automatique des sessions au bout de
    quelques jours (auto archive), et règle-le selon ma réponse.

23. Mets à jour "Second Cerveau/4 TOOLS/Infrastructure.md", section
    "Hermes Agent" : machine du runtime, utilisateur, version, nom et IP
    Tailscale, URL du dashboard (Tailscale uniquement), services systemd,
    provider et main model, dossier de skills, MCP, auto-création de
    skills OFF, mémoire persistante OFF, Telegram (bot, user ID autorisé),
    date d'installation. Mets à jour la ligne updated: du frontmatter.

24. Récap final dans le chat.

Règles :
- Étapes sur mes appareils ou dans une interface web : attends ma
  confirmation écran par écran. Le reste : fais-le en SSH sans me
  demander d'intervenir.
- Si une étape échoue, corrige avant de passer à la suite.
- Hermes évolue très vite : si la doc officielle diffère de ta mémoire
  ou de ce prompt, suis la doc et dis-moi ce qui a changé.
````

**Laisse l'IA travailler.** Elle te demande les MCP à garder, puis te guide pour Tailscale, l'application desktop et Telegram. Le reste tourne tout seul.

> **Tu veux juste tester en local ?** Télécharge l'application desktop et suis ses étapes d'installation. Pense quand même à couper l'auto-création de skills et la mémoire persistante (Phase 4).

---

## Une fois installé : les premiers réglages

Dans l'application desktop, va dans les **Settings** :

  
    Gateway
    Vérifie que tu es dans le bon mode : soit ça tourne sur ton ordinateur, soit c'est une Remote Gateway, de préférence sur une adresse Tailscale.
  
  
    Sign in
    Un mot de passe qui protège ton compte, même si quelqu'un arrivait à entrer dans ton réseau privé.
  
  
    Providers
    Tes comptes (ChatGPT…) ou tes clés API (Synthetic, OpenRouter…).
  
  
    Main model
    Le modèle par défaut avec lequel tu chattes. Essentiel. Tu verras qu'on peut aussi avoir un modèle principal pour l'orchestration et des profils plus économes pour l'exécution.
  

### Une première discussion

Tu poses une question, par exemple la performance de la bourse coréenne cette semaine. Hermes réfléchit, voit les outils dont il dispose, appelle Firecrawl, récupère l'information, vérifie, et te répond. Une boucle agentique classique, comme OpenCode : jusque-là, rien de surprenant.

**L'archivage des sessions.** J'utilise souvent Hermes pour de petites choses ponctuelles, et quand je finis une tâche, une note de récap est créée dans le projet, ou l'action est faite. Je n'ai pas besoin de garder le chat dans ma barre latérale. Dans *Sessions*, j'ai coché l'archivage automatique : au bout de trois jours, les chats s'archivent. Et si j'ai besoin d'en reprendre un, je demande à l'agent : « on a eu un chat récemment à ce sujet, retrouve-le dans les archives et reprends la discussion ». Il le retrouve.

---

## Telegram et les canaux de messagerie

Dans l'onglet **Messaging**, tu paramètres les canaux par lesquels tu parles à ton Hermes : Telegram, WhatsApp, une adresse email, des SMS, un webhook… Pour Telegram, il y a un *Quick setup*. Ou tu demandes simplement à ton Hermes de configurer Telegram : il a ses propres guides, et il te guidera. Comme toujours avec l'IA, pas besoin de tutoriel pas à pas : demande-lui.

C'est un des meilleurs bots du marché, nettement devant OpenClaw, parce qu'il a énormément d'options utiles directement dans la conversation :

| Dans Telegram | Ce que ça fait |
|---|---|
| `/new` | Commence une session propre |
| Changer de modèle | Pour la conversation en cours |
| Résumer une session | À partir de la liste des sessions précédentes |
| Redémarrer le gateway | Sans passer par le serveur |

Et toutes tes conversations, quel que soit le canal, sont visibles dans l'application desktop, triées par canal, avec le même runtime derrière. Tu peux reprendre sur ton Mac une discussion commencée sur Telegram.

---

## Les profils : la brique de base

Le concept central de Hermes, c'est le **profil**. Il sert à la fois à envoyer des questions à des agents configurés différemment, à déléguer à des sous-agents avec des modèles spécifiques, et au mode bot (un bot, c'est un profil).

  Ce qui compose un profil
  
    
      SOUL.md
      Sa personnalité, le comportement qu'il doit respecter. Pour le profil par défaut, c'est l'équivalent de ton AGENTS.md : lu au début de chaque discussion. « You are a researcher… »
    
    
      Son modèle
      Un provider et un modèle par profil, adaptés à son objectif en coût et en confidentialité. Un orchestrateur très intelligent, un exécutant beaucoup moins cher.
    
    
      Ses sessions
      Tu peux parler à chaque profil séparément et retrouver toutes les sessions eues avec lui.
    
  
  Tu gères les profils en bas de l'écran (les trois petits points, Manage profiles). L'interface change souvent, mais le concept reste.

  Un prompt système énorme
  Le SOUL.md s'ajoute à un prompt système de base de Hermes, injecté dans toutes les sessions, qui est monstrueux, avec des descriptions d'outils très lourdes. Ça mange beaucoup de contexte, et Hermes coûte assez cher en tokens.

---

## Les capacités

Hermes définit quatre types de capacités.

  
    Skills
    Tes méthodes, tes fiches process. Hermes propose un catalogue de skills : je suis contre. Un skill n'a de valeur que parce qu'il te fait sortir de la moyenne. Des skills de bibliothèque que tu n'as pas validés rendent tout générique. Garde les skills de base et pointe Hermes vers les tiens, dans `4 TOOLS/skills` (le prompt le fait) : ce sont les mêmes que dans OpenCode.
  
  
    Plugins
    Des paquets communautaires publiés sur GitHub (qui peuvent contenir des skills, des outils…). Regarde leur popularité pour juger s'ils sont sûrs. Le mieux : demande à ton agent de l'activer, il le teste et te l'explique.
  
  
    Connecteurs
    Tes MCP. Ils sont activés mais pas chargés au début de chaque discussion : ils sont appelables au besoin.
  
  
    Tools
    Les outils codés en dur dans la boucle : exécuter du code, gérer les skills… Tu peux les activer ou non, par exemple refuser l'exécution de code à un bot de recherche. C'est très granulaire.
  

### Coupe l'auto-création de skills

C'est la promesse de Hermes, « l'agent qui grandit avec toi » : un mécanisme fait qu'à la fin d'une tâche, il se dit « c'est une tâche dont j'aurai peut-être besoin plus tard », et il en fait un skill. Si tu laisses le réglage par défaut, à chaque session il crée de nouveaux skills. Petit à petit, ça fait un énorme brouillard de skills qui périment extrêmement vite, écrits par l'IA, qui ne te font pas sortir de la moyenne mais t'y ramènent, avec encore plus de bruit.

Laisser l'IA écrire son propre contexte, c'est déjà extrêmement mauvais. La laisser écrire ses propres skills, c'est encore pire : on perd tout l'intérêt du skill. Le prompt d'installation le désactive. Sinon, dis-le simplement à ton Hermes : « désactive ta capacité à créer tes propres skills, c'est très important ».

---

## Les autres onglets

  
    Artifacts
    Comme chez Claude : extraire des conversations les images, fichiers et liens trouvés par les agents pour en faire une base consultable. Pas très utile.
  
  
    Scheduled jobs
    Des tâches programmées. Je ne l'utilise pas, pour les raisons de la [[semaine-2-agents|leçon sur les agents]] : je garde la clarté de pensée pour moi, et ce que j'automatise passe par n8n avec de la validation. Si tu en as besoin, c'est là.
  
  
    Kanban
    Tu déposes une tâche avec un profil, il la décompose en sous-tâches avec des dépendances (blocked by), et chacune se lance quand la précédente est finie.
  

J'ai testé le kanban une fois, pour rédiger toutes mes pubs. Le problème, encore une fois, c'est le contexte : chaque sous-tâche est confiée à un nouvel agent qui part avec un tout petit brief, et les désalignements sont faciles. J'avais demandé d'utiliser absolument mes skills : le résultat final était l'inverse de ce que j'avais dit, il ne restait rien de mon skill. Je ne l'ai jamais réutilisé. Mieux vaut une session où ton agent principal délègue à des sous-agents, y compris sous d'autres profils : « recherche avec le researcher, puis planifie ma semaine avec le planner ». Il sait le faire, pas besoin du kanban.

---

## Le mode bot

C'est la manière la plus populaire en ce moment de parler à l'IA : un bot spécialisé par tâche, comme dans une vraie entreprise avec l'employé de la compta, celui du contenu, celui des pubs. (On a vu en semaine 2 [[semaine-2-agents|pourquoi on ne s'organise pas comme ça]].)

**Un bot, c'est un profil.** Quand tu crées un bot, tu crées un profil en même temps. Mes profils default, Researcher et Super Planner sont exactement mes bots.

  Créer un bot
  
    Un nom et une description
    Un SOUL.md (que tu peux cloner d'un autre profil)
    Un modèle
    Ses capacités : skills, plugins, connecteurs, tools autorisés
    Sa propre machine virtuelle
  

- **Les permissions.** Pour un bot très sécurisé, tu lui interdis par exemple l'exécution de code et l'automatisation du navigateur.
- **La machine virtuelle.** Chaque bot a par défaut sa propre VM Linux, qu'il contrôle pour faire des tâches, au lieu de ta vraie machine. Tu lui demandes d'ouvrir Chrome dedans, d'aller sur un site, de réserver un billet d'avion avec tes identifiants. Tu peux aussi reprendre la main sur la VM.
- **Une seule discussion.** Tu parles à ton bot dans une même discussion, il compacte et gère son contexte. Avec les options par défaut, il apprend dans sa propre mémoire et se crée des skills pour se spécialiser. Je te le déconseille vraiment.
- **L'orchestration.** Un bot peut envoyer un message à un autre (« envoie un message au researcher pour… »), attendre son résultat, puis passer au planner. Un bot orchestrateur peut piloter toute une petite équipe. Tu peux aussi créer un *group chat* avec plusieurs bots qui travaillent sur un même projet et se pinguent entre eux. L'avantage par rapport au kanban : ils partagent le contexte de la discussion.

Pour moi, ça fait beaucoup de bruit pour très peu d'intérêt, avec plus de complexité et plus de bugs. Je préfère une discussion très claire, dans un contexte parfait, avec des délégations à des sous-agents qui ont les mêmes capacités que l'agent principal. Mais si tu veux expérimenter, voilà comment ça marche.

---

## La mémoire automatique

Par défaut, la case **Persistent memory** est cochée. C'est la mémoire de base de Hermes : un fichier `MEMORY.md` et un fichier `USER.md`, dans lesquels il apprend des faits sur le monde, sur lui-même, sur toi et tes préférences. Tu lui donnes un budget mémoire et un budget profil, de l'ordre de 4 000 mots au total.

  
    Le coût
    Plusieurs milliers de tokens ajoutés au début de chaque conversation pour lui rafraîchir la mémoire. Ce n'est vraiment pas rien, comparé à notre système où, au départ, il y a l'AGENTS.md et les descriptions d'outils.
  
  
    La dérive
    Il ajoute des lignes et apprend des faits sur toi, à l'aveugle. « Comme ta préférence, c'est ça… » Qu'est-ce qu'il en sait ? Il l'a déduit d'un moment où on parlait d'un sujet qui n'a rien à voir avec ton travail, et il te le ressort. Petit à petit, il te ressort la bouillie moyenne.
  

Je te recommande vivement de **désactiver ces options** dès que tu utilises Hermes. Le prompt d'installation le fait.

### Et les plugins de mémoire ?

Pour aller plus loin, tu peux ajouter des plugins de mémoire. Le plus populaire, **Hindsight**, est un moteur de contexte qui permet aux agents d'apprendre : des faits sur toi, sur le monde, tes préférences, des observations, de l'expérience. Il relie tout ça dans un graphe de connaissances. Quand un agent a besoin de contexte, il interroge le moteur, qui répond avec une recherche vectorielle, une recherche sémantique et une recherche de liens dans le graphe. Son architecture tient en trois temps : *retain* (retenir), *recall* (retrouver) et *reflect* (consolider la nuit en modèles mentaux).

C'est intéressant techniquement, mais je ne crois pas à l'auto-apprentissage. L'IA fait des suppositions sur toi en grossissant les traits, elle n'a pas de vrai mécanisme d'oubli efficace, et surtout ce n'est pas intentionnel. C'est très impressionnant au début, puis après quelques mois tu as des rendements décroissants. Tous les chercheurs que j'ai interrogés qui construisent ce genre de système le disent : rien ne bat une ontologie intentionnelle avec des fichiers locaux.

Par contre, pour une entreprise ou un bot communautaire qui doit apprendre sur des gens qui ne vont pas créer et maintenir ce contexte avec discipline, ça peut être intéressant. Si tu construis des choses pour des boîtes, ça vaut le coup de connaître cet outil.

  La recommandation officielle du bootcamp
  Ne mets pas de mémoire automatique en place.
  La mémoire automatique de l'IA ne marche pas. Les seuls retours d'expérience, ce sont `/done`, la weekly review et l'inbox processor. Le reste est intentionnel : c'est toi qui mets en place ton contexte.

---

## Mon usage

J'utilise Hermes surtout pour avoir un agent avec moi en déplacement, depuis Telegram. Il marche bien pour ça : les toutes petites tâches de calendrier, d'emails. Pour toutes les tâches plus complexes, je préfère largement une boucle agentique sur mon ordinateur, que je contrôle, au fonctionnement simple : OpenCode, Claude Code, tout ce qu'on présente dans la formation.

---

## Si tu rencontres un problème

**L'application desktop ne se connecte pas au runtime :**
- Vérifie que Tailscale est actif sur ton Mac et sur la machine (`tailscale status`).
- Vérifie l'URL dans Settings > Gateway (nom Tailscale + port).
- Sur la machine : `systemctl status` des services Hermes.

**Le bot Telegram ne répond pas :**
- Vérifie le service du gateway et le User ID autorisé.
- Envoie `/new`, ou demande à ton Hermes de redémarrer le gateway.

**Hermes recommence à créer des skills ou à mémoriser :**
- Une mise à jour a pu réactiver un réglage. Demande-lui de vérifier sa config (auto-création de skills et persistent memory à OFF).

**Une fonctionnalité plante :**
- C'est un projet très actif et instable sur les nouveautés. Mets à jour, et en cas de doute, reste sur les fonctionnalités de base.

---

## Ce qu'il faut retenir

- Hermes Agent est un agent open source de Nous Research : la même boucle agentique qu'OpenCode, avec un écosystème de canaux de messagerie, de capacités et de modes d'orchestration. Très actif, donc à la pointe, mais instable et exposé.
- OpenCode reste meilleur devant ton ordinateur. Hermes prend son sens comme assistant personnel joignable de partout.
- Le runtime tourne sur une machine toujours allumée (VPS, NAS), les interfaces (application desktop, Telegram…) s'y connectent. Jamais d'exposition sur Internet : un réseau privé Tailscale.
- Le profil est la brique de base : un SOUL.md, un modèle, des sessions. Un bot, c'est un profil.
- Pointe Hermes vers tes skills, coupe l'auto-création de skills et la mémoire persistante. Pas de mémoire automatique : ton contexte reste intentionnel.
- Kanban, bots, orchestration : à expérimenter si tu veux, mais une session avec délégation à des sous-agents fait mieux.