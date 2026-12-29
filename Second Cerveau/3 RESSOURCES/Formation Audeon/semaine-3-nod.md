Dans cette leçon : ce qu'est Nod, l'agent personnel de n8n, si tu devrais l'installer, le prompt pour l'installer sur la machine de ton choix, puis comment lui connecter ton second cerveau et tes skills.

La vidéo démarre au moment où je montre l'interface. Si tu veux la suite : l'[installation](https://www.youtube.com/watch?v=Hu5_Z6yEhKE&t=80s) est à 1:20, l'[architecture](https://www.youtube.com/watch?v=Hu5_Z6yEhKE&t=446s) à 7:26 et la [sécurité](https://www.youtube.com/watch?v=Hu5_Z6yEhKE&t=769s) à 12:49.

---

## C'est quoi Nod ?

Nod est un agent personnel **gratuit et open source**, sorti par n8n le 10 novembre 2026. Il tourne chez toi, sur ton ordinateur ou sur ton serveur, avec le modèle que tu choisis. C'est une application à part : tu n'as pas besoin d'avoir n8n pour l'utiliser.

  
    Une seule conversation
    Toutes tes demandes au même endroit. Les petites, il les traite tout de suite. Les grosses, il les confie à des tâches qui avancent en parallèle, et tu suis leur progression.
  
  
    200 applications à connecter
    Gmail, agenda, Slack, Notion… Tu te connectes en un clic, sans donner de clé ni de mot de passe à l'IA. C'est là que l'expérience de n8n se voit.
  
  
    Joignable de partout
    L'application sur ton ordinateur, Telegram ou WhatsApp en déplacement. C'est toujours la même conversation.
  
  
    Un contrôleur séparé
    Avant d'envoyer, payer ou supprimer, un second modèle vérifie que tu l'as demandé. Il doit citer ta phrase, et le serveur vérifie qu'elle existe. Sinon, Nod te pose la question.
  

Sous le capot, la boucle agentique est **Pi**, la même base minimaliste qu'OpenClaw à l'origine.

---

## Faut-il l'installer ?

| | OpenCode (ou Claude Code) | Nod | Hermes |
|---|---|---|---|
| **Son intérêt** | Ton second cerveau et tes skills, sur des tâches de fond | Tes applications connectées proprement, en déplacement | Le plus complet : profils, bots, kanban |
| **Sa limite** | Il attend ton message | Une version de recherche, qui change très vite | Instable, à sécuriser toi-même |
| **Mon usage** | Travailler | L'agenda, les mails, les petites tâches quand je bouge | Presque plus : je passais plus de temps à le maintenir qu'à l'utiliser |

Ma recommandation : OpenCode ou Claude Code restent ton outil de travail, et n8n reste l'endroit des automatisations de production. Nod est la meilleure option que je connaisse aujourd'hui pour un assistant personnel toujours allumé. Comme il est encore en **research preview**, tu peux aussi attendre quelques semaines sans rien rater du bootcamp.

---

## Où le faire tourner

Comme pour Hermes, il y a deux parties : le **serveur Nod**, là où l'agent travaille, et les **interfaces** qui s'y connectent.

  
    Pour tester
    Tout sur ton ordinateur
    Tu installes l'application et c'est prêt, sans terminal. Nod s'arrête quand ton ordinateur dort.
  
  
    Recommandé
    Une machine toujours allumée + l'application
    Le serveur Nod sur la machine, l'application de ton ordinateur connectée dessus par Tailscale. Tes tâches continuent quand tu fermes ton ordinateur.
  

**Chez moi, c'est mon NAS.** Toi, tu prends ce que tu as :

| Machine | À savoir |
|---|---|
| **Un NAS** qui fait tourner Docker | Ma configuration. Vérifie qu'il a assez de mémoire |
| **Un Mac mini ou un vieux PC** qui reste branché | Sur Mac, il faut Docker Desktop et une session ouverte |
| **Un VPS dédié à Nod** | Le plus simple à installer, autour de 9 € par mois (le CX33 de Hetzner a 8 Go de mémoire et 80 Go de disque) |
| **Ton VPS Cloudron du bootcamp** | Je ne te le conseille pas : Cloudron gère lui-même Docker et le pare-feu de ta machine, et Nod demande beaucoup de mémoire. Prends un second VPS |

Dans tous les cas, Nod recommande au départ **2 cœurs, 8 Go de mémoire et 50 Go de disque**, avec Docker.

Et comme pour Hermes, **rien n'est exposé sur Internet**. Le jeton d'accès de Nod donne un accès complet à ton assistant et à tes comptes connectés : on passe par un réseau privé [Tailscale](https://tailscale.com), qui ne contient que tes appareils. Le principe est expliqué dans la [[semaine-3-hermes-agent|leçon Hermes]].

---

## Pour tester : l'application seule

1. Télécharge Nod sur [nod.n8n.io](https://nod.n8n.io) (Mac avec macOS 14 ou plus, Windows 11, Linux en préversion).
2. Ouvre l'application et choisis **Get started**.
3. Connecte ton modèle (voir [plus bas](#modele)) et attends la fin du téléchargement, environ 2 Go.

Ensuite, va directement à [Connecter ton second cerveau à l'application seule](#cerveau-local).

---

## Ce qu'il te faut avant de lancer le prompt

| # | Information | Où la trouver |
|---|---|---|
| 1 | **La machine toujours allumée** et son accès SSH | Ton NAS, ton Mac mini, ton VPS (`Infrastructure.md`) |
| 2 | **Un compte Tailscale** | [tailscale.com](https://tailscale.com), gratuit pour un usage perso |
| 3 | **Ton fournisseur de modèle** | Ton compte ChatGPT, ou une clé API |
| 4 | **(Optionnel) Un bot Telegram** | Token via @BotFather, comme dans [[semaine-3-ia-opencode|Installer OpenCode sur ton serveur]] |

Ton second cerveau doit déjà être synchronisé sur cette machine (Obsidian Sync ou Git). Si ce n'est pas le cas, la phase 0 du prompt te le signale, et la phase 3 du prompt d'[[semaine-3-ia-opencode|OpenCode sur serveur]] montre comment faire.

---

## Installation (via ton IA)

Ouvre **OpenCode** (ou Claude Code) sur ton ordinateur, dans ton workspace, et colle ce prompt en remplaçant les valeurs entre crochets. Ton IA installe le serveur Nod, le relie à ton ordinateur par Tailscale, et lui branche ton second cerveau et tes skills.

````
Tu vas installer Nod (l'agent personnel open source de n8n) pour moi :
le serveur sur une machine toujours allumée, l'application sur mon
ordinateur connectée à ce serveur, le tout relié par Tailscale, avec mon
second cerveau et mes skills branchés dessus.
Nod ne doit JAMAIS être exposé sur Internet (pas de nom de domaine public,
pas de port ouvert, pas de Tailscale Funnel, pas du profil "https" de Nod).

[Infos]
- Machine toujours allumée : [NAS, Mac mini, PC ou VPS]
- Accès SSH : [ex : ssh moi@mon-nas, ou l'alias de ma config SSH]
- Fournisseur de modèle : [compte ChatGPT / clé OpenRouter / clé Synthetic / autre]

============================================================
PHASE 0 : LIRE LA DOC ET INSPECTER (AVANT de toucher à la machine)
============================================================

1. Lis la documentation officielle à jour, ne te fie PAS à ta mémoire :
   - https://nod.n8n.io/docs/deploy/self-host/
   - https://nod.n8n.io/docs/deploy/configuration/
   - https://nod.n8n.io/docs/deploy/server-operations/
   - https://nod.n8n.io/docs/how-it-works/skills/
   - https://nod.n8n.io/docs/trust/security-model/
   - https://tailscale.com/kb (installation, HTTPS, Tailscale Serve)
   Résume-moi la procédure actuelle avant de lancer quoi que ce soit.

2. Sur mon ordinateur, localise mon second cerveau, mon AGENTS.md et mon
   dossier de skills (par défaut "Second Cerveau/4 TOOLS/skills", sinon lis
   le skills.paths de mon opencode.json).

3. Sur la machine (en SSH), vérifie :
   - l'OS, l'architecture, la mémoire et le disque libres
     (Nod recommande 2 coeurs, 8 Go de mémoire, 50 Go de disque) ;
   - Docker 25 ou plus avec Compose v2, git et openssl (installe ce qui
     manque selon la doc officielle de l'OS, après mon accord) ;
   - si CLOUDRON est installé : arrête-toi, explique-moi que Cloudron gère
     lui-même Docker et le pare-feu, et propose-moi une autre machine ;
   - si la machine peut joindre mon fournisseur de modèle ;
   - où mon second cerveau est synchronisé, comment (Obsidian Sync, Git,
     autre) et dans quel sens. S'il n'y est pas, arrête-toi et dis-le-moi.

4. Cherche dans mon second cerveau les notes qui semblent contenir des
   secrets (mots de passe, clés API, jetons). Donne-moi seulement la liste
   des fichiers, JAMAIS leur contenu. Explique-moi le risque : les commandes
   que Nod lance dans son espace de travail ont accès à Internet et ne
   passent pas par son contrôleur. Demande-moi quoi faire pour chacun :
   sortir le secret du coffre, ou l'accepter.

5. Présente-moi un récap (machine, chemins côté machine, taille du coffre,
   nombre de skills) et demande-moi :
   a) quels dossiers Nod doit voir (par défaut : tout mon second cerveau) ;
   b) s'il peut y écrire (par défaut : oui, en lecture-écriture) ou s'il doit
      seulement lire.
   Attends ma réponse.

============================================================
PHASE 1 : TAILSCALE (le réseau privé)
============================================================

6. Installe Tailscale sur la machine s'il n'y est pas, et donne-moi le lien
   d'authentification à ouvrir. Guide-moi pour l'installer sur mon
   ordinateur et mon téléphone, avec le même compte.

7. Guide-moi dans la console Tailscale pour activer MagicDNS et les
   certificats HTTPS. Note le nom de la machine
   (ex : ma-machine.tailXXXX.ts.net).

============================================================
PHASE 2 : INSTALLER LE SERVEUR NOD
============================================================

8. Choisis un dossier dédié, sur le disque le plus rapide de la machine :
   git clone https://github.com/n8n-io/nod.git
   cd nod/deployment/self-host
   sh setup.sh
   setup.sh crée un fichier .env avec le jeton d'accès, la clé du coffre et
   le mot de passe de la base. Vérifie qu'il est en chmod 600.
   Ne l'affiche JAMAIS dans le chat.

9. Dans .env, règle :
   - NOD_PUBLIC_URL=https://ma-machine.tailXXXX.ts.net:4310
     (exactement l'adresse que j'ouvrirai, sans chemin à la fin)
   - NOD_ANALYTICS_ENABLED=false
   Laisse NOD_BIND_ADDRESS sur 127.0.0.1.

10. Construis et démarre : docker compose up -d --build --wait
    La première fois, compte 10 à 20 minutes. Si Docker demande sudo, lance
    la commande dans un terminal où je tape moi-même mon mot de passe.

11. Expose Nod sur mon réseau privé uniquement :
    tailscale serve --bg --https=4310 http://127.0.0.1:4310

12. Vérifie :
    - tous les conteneurs sont en bonne santé (docker compose ps) ;
    - depuis mon ordinateur, l'adresse Tailscale répond ;
    - depuis l'IP publique ou locale de la machine, le port 4310 ne répond
      PAS.

============================================================
PHASE 3 : CONNECTER MON SECOND CERVEAU
============================================================

La fonction "fichiers locaux" de Nod n'existe pas sur un serveur : c'est un
montage Docker qui lui donne l'accès.

13. Crée compose.override.yaml à côté de compose.yaml (ne modifie pas
    compose.yaml). Dans le service "workspace", monte les dossiers validés
    en Phase 0, au MÊME chemin que sur la machine, pour que les chemins de
    mon AGENTS.md restent valables. Exemple :

    services:
      workspace:
        volumes:
          - type: bind
            source: /opt/workspace/Second Cerveau
            target: /opt/workspace/Second Cerveau

    Ajoute read_only: true si j'ai choisi la lecture seule, ou sur les
    dossiers synchronisés dans un seul sens.
    Ne monte jamais .ssh, le dossier personnel entier, ni le socket Docker.

14. Droits : l'espace de travail de Nod tourne avec l'utilisateur 1000.
    S'il ne peut pas lire ou écrire mes dossiers, utilise des ACL (setfacl,
    avec l'héritage pour les nouveaux fichiers). Ne change pas le
    propriétaire des fichiers : ça casserait ma synchronisation.

15. Relance avec docker compose up -d --wait, SANS l'option -f (sinon
    l'override n'est pas chargé). Puis vérifie depuis le conteneur :
    - docker compose exec -T workspace : il lit mon AGENTS.md ;
    - si l'écriture est autorisée : crée un fichier test dans mon inbox,
      vérifie qu'il arrive sur la machine, puis supprime-le.

16. Si mon AGENTS.md contient des chemins de mon ordinateur, propose-moi une
    version adaptée aux chemins de la machine, à placer à la racine du
    workspace de la machine. Attends ma validation avant de l'écrire.

============================================================
PHASE 4 : CONNECTER MES SKILLS
============================================================

Nod ne lit ses skills que dans son propre dossier, et il REFUSE DE DÉMARRER
si un seul skill est invalide. On lui prépare donc une bibliothèque vérifiée.

17. Lis src/providers/pi/skills.ts dans le code de Nod : c'est le validateur.

18. Écris un script de synchronisation qui :
    - part d'une copie des skills de Nod (src/runtime/skills) ;
    - y ajoute chacun de mes skills, en COPIE (les liens symboliques sont
      ignorés), avec seulement les fichiers .md ;
    - ajoute sous l'en-tête de chaque SKILL.md une ligne qui indique le
      chemin du dossier d'origine, où se trouvent les scripts et modèles ;
    - écarte les skills dont le nom n'est pas en minuscules avec tirets, ou
      qui existe déjà chez Nod (src/runtime/skills ET src/apps/*/skills) ;
    - valide chaque skill, puis l'ensemble, avec la même fonction loadSkills
      et la même version du paquet que Nod ;
    - ne remplace la bibliothèque que si tout passe, et écrit un journal
      avec les skills ajoutés et écartés.

19. Monte cette bibliothèque dans compose.override.yaml, en lecture seule,
    sur le dossier de skills du service "server" (aujourd'hui :
    /app/src/runtime/skills, vérifie dans le Dockerfile).

20. Programme le script toutes les 15 minutes (timer systemd, cron, launchd
    ou planificateur du NAS selon la machine). Relance Nod et vérifie qu'il
    démarre bien. Si un skill le bloque, retire-le et relance.

============================================================
PHASE 5 : L'APPLICATION SUR MON ORDINATEUR
============================================================

21. Dis-moi comment lire moi-même NOD_AUTH_TOKEN dans le .env, depuis mon
    terminal. Ne l'affiche pas dans le chat.

22. Guide-moi écran par écran :
    - ouvrir l'adresse Tailscale dans le navigateur, coller le jeton,
      connecter mon modèle, et désactiver le partage des données d'usage et
      des traces de conversation ;
    - installer l'application depuis https://nod.n8n.io, choisir "Connect to
      a server", puis donner l'adresse Tailscale et le jeton.
    Envoie-moi ensuite le message exact à coller dans Nod pour qu'il retienne
    où est mon second cerveau, avec mes vrais chemins (sa mémoire n'apprend
    que de mes propres messages).

============================================================
PHASE 6 : MISES À JOUR, SAUVEGARDE ET INFRASTRUCTURE.MD
============================================================

23. Prépare une procédure de mise à jour, sans l'automatiser :
    sauvegarde avec backup.sh, git pull, synchronisation des skills (pour
    reprendre les nouveaux skills de Nod), puis
    docker compose up -d --build --wait (sans -f).
    Rappelle-moi que sans la clé NOD_VAULT_KEY, une sauvegarde ne permet pas
    de retrouver les identifiants enregistrés.

24. Mets à jour "Second Cerveau/4 TOOLS/Infrastructure.md", section "Nod" :
    machine, dossier d'installation, version, adresse Tailscale, dossiers
    montés et droits, script et fréquence de synchronisation des skills,
    commande de mise à jour, date d'installation. Aucun secret : indique
    seulement où ils sont rangés.

25. Récap final dans le chat.

Règles :
- Étapes sur mes appareils ou dans une interface web : attends ma
  confirmation écran par écran. Le reste : fais-le en SSH.
- Je tape moi-même mes mots de passe. Ne me les demande jamais dans le chat.
- Ne désactive jamais le pare-feu de l'espace de travail de Nod (service
  workspace-network).
- Si une étape échoue, corrige avant de passer à la suite.
- Nod change très vite : si la doc officielle diffère de ce prompt, suis la
  doc et dis-moi ce qui a changé.
````

**Laisse l'IA travailler.** Elle te demande quels dossiers montrer à Nod, puis te guide pour Tailscale et l'application. Le reste tourne tout seul.

---

## Choisir ton modèle

Tout se passe dans **Settings → Models**.

| Ce que tu as | Comment le connecter |
|---|---|
| **ChatGPT Plus ou Pro** | Fournisseur *OpenAI*, puis *Sign in with ChatGPT* : inclus dans ton abonnement |
| **Synthetic** (GLM ou DeepSeek, privé) | *OpenAI-compatible*, avec l'adresse et la clé données par Synthetic. C'est ce que j'utilise |
| **OpenRouter, Mistral, Gemini…** | Le fournisseur du même nom, avec ta clé API |
| **Claude** | Clé API uniquement, ton abonnement Claude n'est pas accepté |
| **Un modèle local** | *OpenAI-compatible*. Il doit savoir utiliser des outils et accepter au moins 64 000 tokens de contexte |

> Évite les tout petits modèles pour économiser. Par défaut, c'est aussi ton modèle qui contrôle les actions de Nod : s'il est faible, le contrôle l'est aussi. Si tu paies à l'usage, règle ta limite mensuelle dans **Usage**.

---

## Connecter ton second cerveau

Nod n'a pas d'`AGENTS.md`. Ce qui en tient lieu, c'est sa **mémoire**, et elle n'apprend que de **tes propres messages**, jamais des pages ou des mails qu'il lit. On lui donne donc l'accès aux fichiers, puis on lui dit où chercher.

  
    1. L'accès
    Tes fichiers
    Ton second cerveau est monté dans l'espace de travail de Nod, au même chemin que sur la machine.
  
  
    2. Les méthodes
    Tes skills
    Copiés dans sa bibliothèque, vérifiés et synchronisés. Il les choisit seul quand une tâche correspond.
  
  
    3. La consigne
    Un message à retenir
    Où est ton contexte, quoi lire avant d'agir, où il peut écrire.
  

**Chez moi**, tout mon workspace est monté en lecture-écriture : mon second cerveau perso, qui se synchronise dans les deux sens avec Obsidian Sync, et le cerveau d'entreprise, qui est une copie du Drive de l'équipe mise à jour toutes les 15 minutes dans un seul sens. Mes skills perso et ceux de l'entreprise sont dans sa bibliothèque. Adapte à ce que tu as.

### Si tu as installé le serveur

Les phases 3 et 4 du prompt ont déjà fait les points 1 et 2. Il reste à envoyer ce message à Nod, avec tes chemins :

```
Retiens ceci pour toutes nos conversations : tout mon contexte est dans
/opt/workspace, accessible depuis ton espace de travail. Avant toute tâche
qui me concerne, lis /opt/workspace/AGENTS.md, puis ma note de contexte
personnel, puis les notes du projet ou de la casquette concernés. Tu peux
écrire dans Second Cerveau/0 INBOX. Ailleurs, demande-moi avant de créer ou
de modifier une note.
```

Si un de tes dossiers est une copie dans un seul sens (un Drive d'équipe par exemple), ajoute : « N'écris pas dans ce dossier, tout y est écrasé à la prochaine synchronisation. »

Puis vérifie, avec deux questions :

- « Liste mes projets en cours. » Il doit aller lire ton dossier de projets.
- « Quels skills à moi as-tu dans ta bibliothèque ? » Il doit citer les tiens.

> **À savoir pour les skills.** Une modification d'un skill existant arrive à la synchronisation suivante. Un **nouveau** skill apparaît seulement après un redémarrage de Nod, parce qu'il charge sa liste au démarrage.

### Si tu utilises l'application seule

Dans l'application, Nod sait lire les fichiers de ton ordinateur, après ton accord. Envoie-lui ce message, avec ton chemin :

```
Active l'accès à mes fichiers locaux. Retiens ceci pour toutes nos
conversations : mon second cerveau est dans ~/Documents/Second Cerveau.
Avant toute tâche qui me concerne, lis AGENTS.md dans ce dossier, puis les
notes du projet concerné. Mes skills sont dans 4 TOOLS/skills : quand une
tâche correspond à l'un d'eux, lis son SKILL.md et suis-le. Tu peux écrire
dans 0 INBOX. Ailleurs, demande-moi avant.
```

Les limites à connaître :

- Il ne voit que ton dossier personnel et tes disques externes. Les dossiers cachés et le dossier `Library` du Mac sont refusés : un coffre stocké dans **iCloud Drive** ou **Google Drive** n'est donc pas accessible.
- Il lit 256 Ko maximum par fichier texte, et les commandes qu'il lance ne voient pas tes fichiers.
- Tes skills ne sont pas dans sa bibliothèque : il lit les fichiers quand tu le lui dis, et les scripts d'un skill ne tournent pas sur ton ordinateur.
- Tu peux lui interdire un dossier : « Ne touche jamais à mon dossier Administratif. »

---

## Les premiers réglages

  
    Apps
    Commence par ton agenda et ta boîte mail. Ajoute les autres quand tu en as besoin. Tu peux aussi connecter ton n8n : Nod sait construire et tester des workflows.
  
  
    Channels
    Telegram : crée ton bot avec @BotFather, colle le token, puis relie ton compte. Seul ce compte peut parler à Nod. La connexion WhatsApp par QR code passe par un client non officiel.
  
  
    Settings → Memory
    Tu vois tout ce qu'il a retenu, et d'où ça vient. Relis cette page de temps en temps et supprime ce qui est faux. Ce qui compte vraiment reste dans ton second cerveau.
  
  
    Skills
    Nod s'écrit aussi ses propres procédures après une tâche. Regarde-les : une bonne méthode mérite de devenir un vrai skill, écrit par toi, dans ton second cerveau.
  

Trois demandes pour démarrer :

- « Regarde mon agenda de demain et prépare mes rendez-vous avec les notes de mon second cerveau. »
- « Retrouve ma dernière facture d'électricité dans ma boîte mail. »
- « Chaque matin à 7 h 30, envoie-moi sur Telegram mes rendez-vous du jour et mes tâches de la semaine. »

---

## La sécurité : ce que le contrôleur ne couvre pas

Le contrôleur de Nod vérifie les actions dans tes applications et sur les sites. Il a deux limites à connaître.

  
    Les commandes de son espace de travail
    Elles ne passent pas par le contrôleur, et elles ont accès à Internet. Si ton second cerveau est monté, un mail piégé pourrait en théorie l'amener à lire une note et à l'envoyer ailleurs.
  
  
    Le contrôleur reste un modèle
    Il peut se tromper. C'est pour ça qu'on choisit un bon modèle et qu'on lit ce qu'il demande avant de valider.
  

Les bons réflexes :

- **Aucun secret dans tes notes.** Mots de passe et clés vont dans ton gestionnaire de mots de passe, ou dans le **Vault** de Nod, où le modèle ne les voit jamais.
- **Une sauvegarde de ton second cerveau** si Nod peut y écrire : l'historique d'Obsidian Sync ou Git.
- **Lecture seule** sur ce qui est partagé avec ton équipe, si tu hésites.
- **Des skills que tu as écrits ou relus.** Nod fait confiance à sa bibliothèque.

---

## Si ça bloque

**Nod ne redémarre plus après l'ajout d'un skill :**
- Un skill invalide bloque tout le démarrage. Demande à ton IA de lire les journaux du serveur, de retirer le skill en cause et de relancer.

**« This host is not permitted » dans le navigateur :**
- L'adresse ouverte n'est pas exactement celle de `NOD_PUBLIC_URL`. Corrige le `.env` et relance `docker compose up -d --wait`.

**Nod ne voit plus mon second cerveau après une mise à jour :**
- La commande a été lancée avec l'option `-f`, qui ignore `compose.override.yaml`. Relance sans.

**Nod ne retrouve pas la consigne :**
- Ouvre **Settings → Memory** et vérifie qu'elle est là. Sinon, renvoie le message en commençant par « Retiens ».

**Une application connectée ne répond plus :**
- Les connexions passent par un service hébergé par n8n, qui peut être indisponible même si ton serveur tourne. Reconnecte l'application depuis **Apps**, ou réessaie plus tard.

---

## Ce qu'il faut retenir

- Nod est l'agent personnel open source de n8n : une conversation, tes applications connectées, et un contrôleur séparé qui vérifie chaque action.
- Tu le fais tourner où tu veux. Pour qu'il soit toujours là, il lui faut une machine toujours allumée, jointe par Tailscale.
- Ton second cerveau se branche en trois temps : l'accès aux fichiers, tes skills, et un message que Nod retient.
- Les commandes de son espace de travail échappent au contrôleur : aucun secret dans les dossiers que tu lui montres.
- OpenCode ou Claude Code pour travailler, Nod en déplacement, n8n pour la production.