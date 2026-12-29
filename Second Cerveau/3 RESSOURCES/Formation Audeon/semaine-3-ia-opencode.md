> **Leçon Track B (avec serveur).** Cette leçon suppose que ton serveur est installé. Tout le bootcamp fonctionne sans : si tu n'as pas encore tranché, commence par [[semaine-3-besoin-serveur|As-tu besoin d'un serveur ?]]

  Mise à jour de décembre 2026 : l'application mobile OpenCode
  La vidéo montre la version précédente. Depuis OpenCode 2, OpenCode a sa **propre application mobile** (iPhone et Android). C'est maintenant notre recommandation principale : tu appaires l'application **à ton serveur et à ton Mac**, et sur ton Mac tu peux aussi travailler sur le serveur. Tu passes de l'un à l'autre selon le moment. Le bot Telegram devient une option. **Tu avais déjà installé l'ancienne version (OpenCode 1, ancien pont Telegram) ?** Va directement à la section [Migrer une installation existante](#migrer).

## Cette leçon est pour les utilisateurs OpenCode

Si tu utilises **Claude Code**, va sur la leçon *Installer Claude Code sur ton serveur*, la procédure est différente.

**Prérequis :** Tu as complété la leçon précédente (installer et sécuriser ton serveur). Ton VPS Hetzner tourne avec Cloudron, n8n et NocoDB, et le SSH est durci (clé ed25519, port 2222, fail2ban).

---

## L'idée : répliquer ta config locale sur le serveur

Tu utilises déjà OpenCode en local sur ton Mac, avec ta config (providers, clés API, MCP, skills, opencode.json) et ton workspace (Second Cerveau + éventuellement d'autres coffres ou projets). L'objectif de cette leçon : **te retrouver dans exactement le même environnement** quand tu te connectes à ton serveur.

Le prompt qu'on va lancer suit cette logique :
1. **Inspecte ta config locale** (config OpenCode + workspace + méthodes de sync)
2. **Te présente un récap** et te demande ce qu'il faut répliquer sur le serveur
3. **Réplique tout** (config OpenCode, dossiers du workspace, sync continu) sur le serveur dans `/opt/workspace/`
4. **Lance le serveur OpenCode** (qui sert aussi l'interface web) et expose l'interface web `opencode.ton-domaine.com` avec auth
5. **Appaire l'application mobile OpenCode** à ce serveur, et **relie ton Mac** à ce même serveur
6. **(Optionnel) Installe le bot Telegram**, si tu veux aussi parler à ton IA depuis Telegram

### Deux machines, un téléphone

Le setup qu'on recommande, c'est celui que j'utilise :

- **Ton Mac** fait tourner OpenCode en local, comme depuis le début. Il peut aussi se brancher sur le **serveur** : tu travailles alors depuis ton Mac, mais sur la machine qui reste allumée.
- **Ton téléphone** a l'application OpenCode, appairée **aux deux** : au serveur et à ton Mac.
- Tu alternes selon le moment. Une tâche longue, ou que tu veux suivre en déplacement : sur le serveur. Un travail devant ton ordinateur, sur des fichiers qui ne sont que sur ton Mac : sur ton Mac.

Le serveur, c'est ce qui rend ton IA joignable quand ton Mac dort. L'application mobile, c'est ce qui te permet de la piloter de partout.

  Ce qu'on ajoute à ton serveur
  
    Ton VPS Hetzner (déjà configuré)
    Cloudron + n8n + NocoDB + SSH durci
  
  ↓
  
    
      OpenCode 2 (config clonée)
      Providers, MCP, opencode.json, skills
    
    
      /opt/workspace
      Tes dossiers synchronisés
    
    
      Application mobile OpenCode
      Appairée au serveur et à ton Mac
    
    
      Interface web avec auth
      opencode.ton-domaine.com
    
  

### Comment les pièces s'emboîtent

En OpenCode 2, **un seul serveur OpenCode** tourne sur ton VPS. Il sert à la fois l'API et l'interface web, et il est protégé par un mot de passe. Tout ce qui te sert à lui parler se branche dessus : l'application mobile, ton Mac, l'interface web, et le bot Telegram si tu l'installes. Aucun de ces accès ne lance OpenCode lui-même.

  
    Tes accès
    App mobile, ton Mac, interface web, (option) Telegram
  
  →
  
    Serveur OpenCode
    127.0.0.1:4096, mot de passe, démarré dans /opt/workspace
  
  →
  
    Ton coffre et ta config
    opencode.json, AGENTS.md, skills
  

> L'application mobile passe par une adresse distante chiffrée de bout en bout, qui demande le mot de passe du serveur. Ton Mac passe par un tunnel SSH, sans rien exposer. L'interface web passe par ton reverse proxy avec authentification.

---

## Préparer ton téléphone

Installe l'application **OpenCode** : [App Store (iPhone)](https://apps.apple.com/us/app/opencode/id6788226734) ou [Google Play (Android)](https://play.google.com/store/apps/details?id=ai.opencode.mobilecode). Elle est gratuite. Pas besoin de compte : l'appairage se fait avec un QR code (ou un lien) que ton IA affichera pendant l'installation. Ce QR code ne marche qu'une fois et expire au bout de 5 minutes.

> **Tu veux d'abord l'essayer sans serveur ?** Sur ton Mac, lance `opencode pair --remote` dans un terminal et scanne le QR code avec l'application. Tu pilotes alors OpenCode sur ton Mac depuis ton téléphone, tant que ton Mac reste allumé. Le serveur ajoute la même chose sur une machine qui ne dort jamais.

---

## (Optionnel) Préparer ton bot Telegram

L'application mobile suffit pour la plupart des usages. Le bot Telegram reste une option si tu veux parler à ton IA depuis Telegram (messages vocaux, fichiers, questions rapides). Si tu n'en veux pas, saute cette section et réponds « non » à la question Telegram du prompt.

1. Ouvre **Telegram** sur ton téléphone ou ton ordinateur
2. Cherche **@BotFather** dans la barre de recherche
3. Envoie-lui : `/newbot`
4. Il te demande un **nom** d'affichage (ex : `Mon IA Perso`)
5. Il te demande un **username** qui doit finir par `bot` (ex : `prenom_ia_bot`)
6. BotFather te répond avec un **token** au format `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`
7. **Copie ce token**, tu en auras besoin dans le prompt. Ne le colle jamais sur le Discord ni ailleurs : quiconque l'a peut piloter ton bot

### Trouver ton User ID Telegram

Tu as aussi besoin de ton **ID numérique** Telegram (pas ton username) :

1. Dans Telegram, cherche **@userinfobot**
2. Envoie-lui n'importe quel message
3. Il te répond avec ton **ID** (un nombre comme `940098352`)
4. Note-le, c'est ce qui permet au bot de n'accepter que tes messages

---

## Prérequis à rassembler

| # | Information | Où la trouver |
|---|---|---|
| 1 | **IP du serveur** | Dashboard Hetzner / `Infrastructure.md` |
| 2 | **Domaine** | Cloudflare / `Infrastructure.md` |
| 3 | **L'application OpenCode sur ton téléphone** | App Store ou Google Play (section juste au-dessus) |
| 4 | **(Optionnel, Telegram) Token du bot** | BotFather |
| 5 | **(Optionnel, Telegram) Ton User ID** | @userinfobot |
| 6 | **(Optionnel, Telegram) Une clé API de transcription** | Pour les messages vocaux : OpenAI (Whisper) ou Groq |

Pas besoin de pré-rassembler les clés API des providers ni les identifiants Obsidian Sync : l'IA va **inspecter ta config OpenCode locale** et te demander ce qu'elle ne peut pas lire (typiquement le mot de passe Obsidian Sync).

---

## Installation (via ton IA)

Ouvre **OpenCode** sur ton ordinateur dans ton workspace courant, puis copie ce prompt en remplaçant les valeurs entre crochets :

````
Tu vas reproduire ma config OpenCode locale sur mon serveur Hetzner pour
que je retrouve exactement le même environnement IA sur le serveur, avec
OpenCode 2, l'interface web et l'application mobile OpenCode appairée au
serveur et à mon Mac. Le bot Telegram est optionnel.

[Infos serveur]
- IP : [TON_IP]
- Port SSH : 2222
- Domaine : [TON_DOMAINE.COM]

[Seulement si je veux le bot Telegram, sinon laisse vide]
- Token bot Telegram : [TOKEN_BOTFATHER]
- Mon Telegram User ID : [TON_TELEGRAM_USER_ID]

Connexion SSH au serveur : `ssh -p 2222 root@[TON_IP]` (clé déjà installée,
pas de mot de passe). Cloudron gère le firewall, ne pas toucher iptables.

Docs à lire AVANT d'agir, et à suivre si elles diffèrent de ce prompt :
- OpenCode 2 : https://opencode.ai/v2/docs/ (installation, config,
  serveur et interface web : https://opencode.ai/v2/docs/cli/web/)
- Application mobile et appairage : https://opencode.ai/mobile
  (commande `opencode pair`, options --remote et --url)
- Bot Telegram (seulement si je le veux) : README de https://github.com/grinev/opencode-telegram-bot
  (section "Old and New OpenCode Versions") et son guide
  docs/LINUX_SYSTEMD_SETUP.md

============================================================
PHASE 0 : INSPECTION LOCALE (sur mon Mac, AVANT le serveur)
============================================================

Ne touche PAS au serveur tant que cette phase n'est pas validée.

1. Localise ma config OpenCode locale :
   - macOS : ~/Library/Application Support/opencode/ + ~/.config/opencode/
   - Linux : ~/.config/opencode/ (XDG_CONFIG_HOME)
   - Windows : %APPDATA%\opencode\ (ex : C:\Users\\AppData\Roaming\opencode\)
     Si je suis dans WSL, traite-moi comme Linux et lis depuis ~/.config/opencode/
   Lis tous les fichiers de config (auth.json, opencode.json global,
   mcp configs, etc.) sans afficher les secrets dans le chat.
   Note aussi ma version locale d'OpenCode (opencode --version).

2. Localise mon `opencode.json` à la racine de mon workspace courant
   (`pwd` pour savoir où tu es). Lis-le.

3. Identifie :
   - Tous les PROVIDERS configurés (Anthropic, OpenAI, Fireworks, etc.)
     et les clés API associées.
   - Tous les MCP configurés (firecrawl, playwright, etc.) + leurs
     paramètres et clés.
   - Le `model` par défaut.
   - Le `skills.paths` (ou équivalent) si défini.

4. Liste le contenu de mon workspace (le dossier qui contient
   l'opencode.json). Pour chaque sous-dossier de premier niveau,
   identifie sa nature : coffre Obsidian, repo Git, dossier de projet,
   autre.

5. Pour chaque dossier identifié, devine la méthode de synchronisation
   en local :
   - Coffre Obsidian avec `.obsidian/` et fichier `.obsidian/sync.json`
     → Obsidian Sync.
   - Dossier avec `.git/` → Git, regarde le `remote -v` pour l'URL.
   - Sinon → "à confirmer".

6. PRÉSENTE-MOI UN RÉCAP CLAIR :

   ```
   Config OpenCode locale (version X) :
   - Providers : [liste]
   - MCP : [liste]
   - Model par défaut : [...]
   - Skills paths : [...]

   Workspace local : [path]
   Dossiers détectés :
   1. [Nom] : type [coffre Obsidian / repo Git / autre], sync [Obsidian Sync / Git / inconnu]
   2. ...
   ```

7. Demande-moi :
   a) Quels providers + MCP veux-tu sur le serveur ? (par défaut : tous)
   b) Quels dossiers veux-tu répliquer sur le serveur ?
   c) Pour les dossiers où la méthode de sync est "inconnu", quelle
      méthode utiliser ? (Obsidian Sync, Git, ou pas de sync auto)
   d) Veux-tu aussi le bot Telegram (optionnel) ? Si oui, veux-tu lui
      envoyer des messages vocaux, et avec quelle clé de transcription
      (OpenAI ou Groq) ? Si non, tu sautes toute la Phase 7.

   Attends ma réponse avant de continuer.

============================================================
PHASE 1 : PRÉPARATION DU SERVEUR
============================================================

8. Connecte-toi en SSH : `ssh -p 2222 root@[IP]`.

9. Crée l'utilisateur dédié `ia` (s'il n'existe pas déjà) :
   - useradd -m -s /bin/bash ia
   - echo "ia ALL=(ALL:ALL) NOPASSWD:ALL" > /etc/sudoers.d/ia
   - chmod 440 /etc/sudoers.d/ia

10. Crée /opt/workspace avec les bonnes permissions :
    - mkdir -p /opt/workspace
    - chown -R ia:ia /opt/workspace
    - chmod 755 /opt/workspace

11. Installe OpenCode 2 pour l'utilisateur ia, avec la commande officielle
    de la doc V2 (aujourd'hui : curl -fsSL https://opencode.ai/v2/install | bash) :
    - su - ia -c 'curl -fsSL https://opencode.ai/v2/install | bash'
    - Ajoute le dossier du binaire au PATH dans /home/ia/.bashrc
      (vérifie où l'installeur l'a mis : `su - ia -c 'which opencode'`).
    - Vérifie : su - ia -c 'opencode --version' → doit afficher une 2.x.

============================================================
PHASE 2 : RÉPLIQUER LA CONFIG OPENCODE
============================================================

12. Recrée la config OpenCode globale pour l'utilisateur ia :
    - Reproduit ~/.config/opencode/ depuis ma config locale (auth.json
      avec les clés API des providers validés en Phase 0, configs MCP,
      etc.). Owner = ia:ia, mode 600 pour les fichiers contenant des
      secrets. Si la V2 range sa config autrement, suis la doc V2.
    - Pour les MCP qui ont besoin de credentials (Firecrawl, etc.),
      copie-les depuis la config locale.

13. Crée /opt/workspace/opencode.json :
    - Reprends EXACTEMENT mon opencode.json local.
    - Adapte les chemins de skills si nécessaire pour le serveur
      (les paths relatifs marchent tels quels, les paths absolus doivent
      être recalculés).
    - Owner = ia:ia.

14. Vérifie : `su - ia -c 'cd /opt/workspace && opencode providers list'`
    (ou la commande équivalente en V2).

============================================================
PHASE 3 : SYNCHRONISER LES DOSSIERS DU WORKSPACE
============================================================

15. Pour chaque dossier validé en Phase 0, choisis la méthode adaptée :

    A) Obsidian Sync (officiel, headless) :
       - Lis https://help.obsidian.md/sync/headless pour la procédure
         exacte (version actuelle).
       - Installe le binaire Obsidian CLI dans /usr/local/bin/ (lecture
         par tous).
       - Demande-moi le mot de passe Obsidian Sync (je le donne quand
         tu en as besoin, pas avant).
       - En tant que ia : `obsidian login` puis activation du vault
         spécifique avec target `/opt/workspace/[NOM_DU_DOSSIER]`.
       - Crée un service systemd `obsidian-sync-[NOM].service` (un par
         vault sync si plusieurs) qui lance le daemon en headless.
       - systemctl daemon-reload && systemctl enable --now le service.

    B) Git :
       - Demande-moi l'URL du repo et le PAT GitHub si privé.
       - `git clone` dans /opt/workspace/[NOM_DU_DOSSIER] en tant que ia.
       - Configure user.name/email pour les commits du serveur.
       - Crée un cron toutes les 2 minutes en tant que ia :
         cd /opt/workspace/[NOM] && git pull --rebase --autostash \
           && git add -A \
           && (git diff --cached --quiet || git commit -m "sync serveur" && git push)

    C) Pas de sync automatique :
       - Crée juste un dossier vide /opt/workspace/[NOM] avec les bonnes
         permissions. Je remplirai manuellement si besoin.

16. Vérifie que /opt/workspace contient bien tous les dossiers validés
    avec les bonnes permissions (ia:ia, 755).
    Vérifie que les fichiers AGENTS.md / CLAUDE.md des coffres sont
    bien synchronisés.

============================================================
PHASE 4 : ALIAS CCO
============================================================

17. Dans /home/ia/.bashrc :
    alias cco="cd /opt/workspace && opencode"
    Recharge.

============================================================
PHASE 5 : LE SERVEUR OPENCODE (API + INTERFACE WEB)
============================================================

18. En V2, un seul serveur sert l'API (utilisée par l'application mobile,
    mon Mac et le bot si je le veux) et l'interface web, protégé par un mot
    de passe. Sur un serveur, on le lance au
    premier plan sous systemd avec `opencode serve` (voir la section
    "Standalone" de https://opencode.ai/v2/docs/cli/web/).

19. Mot de passe du serveur : il doit être STABLE (l'application, mon Mac
    et le bot en ont besoin).
    - Génère-le : openssl rand -hex 24
    - Lis `su - ia -c 'opencode serve --help'` et la doc pour savoir
      comment le fixer (variable d'environnement ou option), et range-le
      dans /etc/opencode-server.env (root:ia, mode 640).
    - Ne l'affiche pas dans le chat ; dis-moi seulement où il est rangé.

20. Crée /etc/systemd/system/opencode-web.service :
    [Unit]
    Description=OpenCode Server (API + Web)
    After=network-online.target
    [Service]
    Type=simple
    User=ia
    WorkingDirectory=/opt/workspace
    Environment="PATH=:/usr/local/bin:/usr/bin:/bin"
    EnvironmentFile=/etc/opencode-server.env
    ExecStart= serve --hostname 127.0.0.1 --port 4096
    Restart=always
    RestartSec=10
    [Install]
    WantedBy=multi-user.target

    IMPORTANT : WorkingDirectory=/opt/workspace. Le serveur lit
    l'opencode.json du dossier où il démarre. S'il démarre ailleurs, aucun
    de mes accès ne verra ma config.

    systemctl daemon-reload && systemctl enable --now opencode-web.service

21. Vérifie :
    - `ss -tlnp | grep 4096` → un seul processus, lancé par ce service
      (s'il reste un ancien serveur OpenCode sur ce port, arrête-le).
    - curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:4096/
      → le serveur répond (200, ou 401 sans mot de passe : c'est normal).
    - Un test réel : `su - ia -c 'cd /opt/workspace && opencode run "Dis OK"'`.

============================================================
PHASE 6 : L'APPLICATION MOBILE OPENCODE, ET MON MAC SUR LE SERVEUR
============================================================

22. Lis https://opencode.ai/mobile et la section "Remote access" de
    https://opencode.ai/v2/docs/cli/web/. Le but : l'application OpenCode
    de mon téléphone se connecte au serveur de la Phase 5, depuis
    n'importe quel réseau, avec le mot de passe du serveur.
    - Méthode recommandée : `opencode pair --remote`, lancé sur le serveur
      en tant que ia. Il passe par une adresse OpenTunnel, chiffrée de bout
      en bout et protégée par le mot de passe du serveur. Sans terminal
      interactif, il faut `--yes` : explique-moi d'abord ce que ça expose
      et attends mon accord.
    - Vérifie dans la doc que l'appairage vise bien le serveur de la
      Phase 5 (opencode-web.service). Si `opencode pair` ne fonctionne
      qu'avec le service en arrière-plan (`opencode service`), adapte
      l'installation comme la doc l'indique (par exemple ce service,
      démarré au boot dans /opt/workspace, à la place de
      opencode-web.service), et dis-moi ce que tu as changé.

23. Lance la commande et donne-moi le lien d'appairage : je le colle dans
    l'application, ou je scanne le QR code. Il ne marche qu'une fois et
    expire au bout de 5 minutes. Attends que je confirme que je vois mes
    sessions du serveur sur mon téléphone. Si l'application permet de
    nommer la connexion, je l'appelle "Serveur".

24. Mon Mac sur le serveur. Sur mon Mac, crée un raccourci `oc-serveur`
    (petit script dans ~/.local/bin, ou fonction zsh) qui :
    - ouvre un tunnel SSH vers le serveur s'il n'est pas déjà ouvert
      (ssh -N -f -L 4096:127.0.0.1: -p 2222 root@[IP]) ;
      prends un autre port local si 4096 est déjà pris sur mon Mac ;
    - lance `opencode --server http://127.0.0.1:4096` avec le mot de passe
      du serveur dans la variable OPENCODE_PASSWORD, lue depuis le
      trousseau macOS (security find-generic-password), jamais écrite en
      clair dans mon .zshrc.
    Sans ce raccourci, `opencode` sur mon Mac reste en local : je choisis
    à chaque fois sur quelle machine je travaille. Teste : `oc-serveur`,
    puis « Dis OK ».

25. Mon téléphone sur mon Mac. Pour que l'application ait aussi une
    connexion "Mac" : explique-moi ce que fait `opencode pair --remote` sur
    mon Mac, attends mon accord, lance-le, et donne-moi le lien ou le QR
    code à scanner. Rappelle-moi que cette connexion ne marche que quand
    mon Mac est allumé et réveillé.

============================================================
PHASE 7 : (OPTIONNEL) BOT TELEGRAM (OpenCode Telegram Bot)
============================================================

Seulement si j'ai dit oui au bot Telegram en Phase 0. Sinon, passe
directement à la Phase 8.

26. Vérifie Node.js : il faut la version 22.14 ou plus (`node -v`).
    Sinon, installe Node 22 LTS depuis le dépôt officiel NodeSource.

27. Installe le bot (lis d'abord le README) :
    npm install -g @grinev/opencode-telegram-bot@latest

28. Configure-le SANS l'assistant interactif, avec le fichier
    /home/ia/.config/opencode-telegram-bot/.env (owner ia:ia, mode 600) :
    - TELEGRAM_BOT_TOKEN=[TOKEN_BOTFATHER]
    - TELEGRAM_ALLOWED_USER_ID=[TON_TELEGRAM_USER_ID]
    - OPENCODE_SERVER_VERSION=v2
    - OPENCODE_API_URL=http://127.0.0.1:4096
    - OPENCODE_SERVER_PASSWORD=
    - OPENCODE_MODEL_PROVIDER / OPENCODE_MODEL_ID = mon modèle par défaut
      (celui de mon opencode.json)
    - BOT_LOCALE=fr
    - OPEN_BROWSER_ROOTS=/opt/workspace
    - Si j'ai dit oui aux vocaux en Phase 0 : STT_API_URL, STT_API_KEY,
      STT_MODEL (OpenAI : https://api.openai.com/v1 + whisper-1 ;
      Groq : https://api.groq.com/openai/v1 + whisper-large-v3-turbo),
      STT_LANGUAGE=fr. Demande-moi la clé à ce moment-là.
    Vérifie les noms de variables dans le README : il fait foi.

29. Service systemd, en suivant docs/LINUX_SYSTEMD_SETUP.md du bot :
    /etc/systemd/system/opencode-telegram-bot.service
    - User=ia
    - WorkingDirectory=/opt/workspace
    - Environment=PATH=:/usr/local/bin:/usr/bin:/bin
    - ExecStart=  start
      (mode premier plan, JAMAIS --daemon sous systemd)
    - After=network-online.target opencode-web.service (ou le service
      qui l'a remplacé en Phase 6)
    - Restart=on-failure, RestartSec=5
    systemctl daemon-reload && systemctl enable --now opencode-telegram-bot

30. Teste dans Telegram (guide-moi) :
    - /status → le serveur OpenCode est joignable, version V2 ;
    - /projects (ou /open) → sélectionne /opt/workspace ;
    - un message « Dis OK » → il répond ;
    - si les vocaux sont configurés, un message vocal de test.
    En cas d'erreur : journalctl -u opencode-telegram-bot -n 50 --no-pager
    (un mauvais mot de passe ou une mauvaise version y apparaît en clair).

============================================================
PHASE 8 : INTERFACE WEB opencode.[DOMAINE] AVEC AUTH (obligatoire)
============================================================

31. Le serveur de la Phase 5 sert déjà l'interface web sur
    127.0.0.1:4096. On l'expose sur opencode.[DOMAINE] derrière un
    reverse proxy avec authentification. Demande-moi quelle méthode je choisis :

    Option A : Cloudron App Proxy (recommandé si j'ai Cloudron Pro)
      Coût : Cloudron Pro 15€/mois (l'App Proxy compte comme une app).
      Auth : login Cloudron intégré.
      Procédure : guide-moi écran par écran dans my.[DOMAINE] :
        a) Install → Add custom app → App Proxy
        b) Sous-domaine : opencode
        c) Upstream URI : http://127.0.0.1:4096
        d) Access Control : "Restrict to Cloudron users" ou un groupe
        Attends ma confirmation.

    Option B : Cloudflare Tunnel + Cloudflare Access (gratuit, recommandé sans Cloudron Pro)
      Coût : 0€ (Cloudflare Access est gratuit jusqu'à 50 users).
      Auth : magic link par email (configurable : Google SSO, OTP, etc.).
      Procédure (fais tout en SSH puis guide-moi dans Cloudflare web) :
        a) Installe cloudflared sur le serveur (binaire officiel).
        b) Crée un tunnel : `cloudflared tunnel create opencode`
        c) Configure /etc/cloudflared/config.yml pour router opencode.[DOMAINE]
           → http://127.0.0.1:4096
        d) Crée la route DNS : `cloudflared tunnel route dns opencode opencode.[DOMAINE]`
        e) Service systemd pour démarrer le tunnel au boot.
        f) Guide-moi dans le dashboard Cloudflare Zero Trust pour créer
           une Application sur opencode.[DOMAINE] avec une politique d'accès
           (email = mon adresse, par exemple).
        Attends ma confirmation à chaque étape Cloudflare web.

    Option C : Caddy + Basic Auth (gratuit, plus rustique)
      Coût : 0€.
      Auth : HTTP basic auth (user/mot de passe).
      Note : moins propre que A/B en UX. À éviter si A ou B sont possibles.
      Procédure : installe Caddy en standalone (pas via Cloudron, sur
      un port qui ne conflict pas), génère le hash bcrypt du mot de
      passe, configure Caddyfile, démarre via systemd. Demande-moi un
      mot de passe au moment de configurer.

    NE PROCÈDE PAS sans mon choix explicite.

32. Première connexion à l'interface web : en V2, elle est aussi protégée
    par le serveur OpenCode lui-même. Vérifie dans la doc comment s'y
    connecter (mot de passe du serveur ou lien `opencode pair`) et
    guide-moi pour la première connexion via https://opencode.[DOMAINE].

============================================================
PHASE 9 : VÉRIFICATIONS + INFRASTRUCTURE.MD
============================================================

33. Lance les vérifs finales :
    - su - ia -c 'opencode --version' → 2.x
    - su - ia -c 'cd /opt/workspace && opencode run "Dis OK"' → répond
    - systemctl status opencode-web → active (et opencode-telegram-bot
      si je l'ai installé)
    - L'application mobile voit mes sessions du serveur, et a aussi la
      connexion à mon Mac
    - Sur mon Mac, `oc-serveur` ouvre OpenCode sur le serveur
    - systemctl status obsidian-sync*.service → active (si applicable)
    - ls /opt/workspace → tous les dossiers prévus
    - (Si installé) Le bot Telegram répond, sur le projet /opt/workspace
    - https://opencode.[DOMAINE] est accessible avec auth fonctionnelle

34. Mets à jour `Second Cerveau/4 TOOLS/Infrastructure.md` :

    ## IA sur serveur (OpenCode)

    - **Utilisateur Linux** : ia
    - **Workspace serveur** : /opt/workspace
    - **Permissions** : owner ia:ia, mode 755
    - **OpenCode** : version [X.Y.Z] (V2)
    - **Providers répliqués** : [liste]
    - **MCP répliqués** : [liste]
    - **Model par défaut** : [provider/model-id]
    - **Alias terminal** : cco (su - ia puis cco)
    - **Date d'installation** : [YYYY-MM-DD]

    ## Serveur OpenCode (API + web)

    - **Service** : opencode-web.service (opencode serve, 127.0.0.1:4096,
      WorkingDirectory=/opt/workspace)
    - **Mot de passe** : dans /etc/opencode-server.env (jamais en clair ici)

    ## Application mobile et Mac

    - **Application OpenCode** : appairée au serveur (opencode pair
      --remote) et à mon Mac
    - **Mon Mac sur le serveur** : `oc-serveur` (tunnel SSH + opencode
      --server), mot de passe dans le trousseau macOS

    ## Synchronisation des dossiers (/opt/workspace)

    | Dossier | Méthode de sync | Service systemd / Cron |
    |---|---|---|
    | [Nom 1] | Obsidian Sync | obsidian-sync-[nom1].service |
    | [Nom 2] | Git | cron toutes les 2 min |
    | [Nom 3] | Manuel | aucun |

    ## Bot Telegram (si installé)

    - **Nom** : @[USERNAME_DU_BOT]
    - **Allowed user ID** : [TON_TELEGRAM_USER_ID]
    - **Bot** : @grinev/opencode-telegram-bot (V2)
    - **Config** : /home/ia/.config/opencode-telegram-bot/.env
    - **Service systemd** : opencode-telegram-bot.service
    - **Vocal** : activé ([OpenAI / Groq]) / non activé

    ## Interface web opencode.[DOMAINE]

    - **URL** : https://opencode.[DOMAINE]
    - **Backend** : opencode-web.service (127.0.0.1:4096)
    - **Reverse proxy / Auth** : [Cloudron App Proxy / Cloudflare Access / Caddy Basic Auth]

    Mets aussi à jour la ligne `updated:` du frontmatter à la date du jour.

35. Récap final dans le chat avec toutes les URLs et services.

Règles importantes :
- Pour les appairages (Phase 6), les étapes web (Phase 8 Option A ou B)
  et les tests Telegram, attends ma confirmation écran par écran.
- Pour le reste : fais tout en SSH sans me demander d'intervenir.
- Si une étape échoue, corrige avant de passer à la suite.
- Si la doc officielle d'un outil a évolué depuis ton entraînement ou
  diffère de ce prompt, fais confiance à la doc plutôt qu'à ta mémoire,
  et dis-moi ce qui a changé.
````

**Laisse l'IA travailler.** Elle te demande quatre choses : (1) ce que tu veux répliquer après la Phase 0 d'inspection, (2) de scanner les QR codes de l'application mobile (serveur, puis Mac), (3) le choix d'auth pour l'interface web en Phase 8, (4) si tu as pris l'option, les tests du bot dans Telegram. Le reste tourne tout seul.

> **Combien de temps ?** 20-30 minutes selon le nombre de dossiers à synchroniser et la taille de tes vaults Obsidian (sync initial).

---

## Migrer une installation existante (OpenCode 1, ancien pont Telegram)

Tu avais suivi la version précédente de cette leçon ? Ton bot s'est probablement tu le jour où tu es passé à OpenCode 2. Rien n'est perdu : ton coffre, ta config et ta synchro restent en place. Il faut faire passer le serveur en V2, appairer l'application mobile, et retirer l'ancien pont (ou le remplacer par le nouveau bot si tu tiens à Telegram).

Ouvre OpenCode sur ton ordinateur et colle ce prompt, **suivi du prompt d'installation complet ci-dessus** (avec tes valeurs entre crochets) :

````
Mon serveur a déjà été installé avec l'ancienne version de cette leçon :
OpenCode 1, le pont opencode-telegram-bridge (service opencode-telegram),
l'interface web (service opencode-web) et mon workspace dans
/opt/workspace. On migre vers OpenCode 2 et l'application mobile
OpenCode, en gardant tout le reste. Je te dis en Phase 0 si je garde
Telegram (avec le nouveau bot) ou non.

A. SAUVEGARDE D'ABORD
   - Propose-moi un snapshot Hetzner avant de toucher à quoi que ce soit,
     et attends ma confirmation.
   - Copie de sauvegarde : /home/ia/.config/opencode/,
     /opt/workspace/opencode.json, les unités systemd opencode-*, et
     Second Cerveau/4 TOOLS/Infrastructure.md.

B. RETIRER L'ANCIEN PONT
   - systemctl disable --now opencode-telegram.service
   - npm uninstall -g opencode-telegram-bridge
   - Supprime /etc/systemd/system/opencode-telegram.service, puis
     systemctl daemon-reload.

C. ENSUITE, SUIS LE PROMPT D'INSTALLATION CI-DESSOUS EN SAUTANT CE QUI
   EXISTE DÉJÀ :
   - Phase 0 : refais l'inspection locale (ma config a pu bouger) et
     montre-moi les écarts avec le serveur.
   - Phases 1 à 4 : ne recrée rien qui existe ; installe seulement
     OpenCode 2 (étape 11) et vérifie que ma config et ma synchro marchent
     toujours avec la V2.
   - Phases 5 à 9 : fais-les en entier. Le service opencode-web est
     réécrit (opencode serve + mot de passe), l'application mobile et mon
     Mac sont appairés, et si je garde Telegram, le nouveau bot remplace
     l'ancien pont. Le reverse proxy de la Phase 8 existe déjà : vérifie
     seulement qu'il pointe toujours vers 127.0.0.1:4096.
````

---

## Après l'installation

### Accéder à ton IA

Tu as maintenant plusieurs façons de parler à ton IA, sur deux machines :

| Depuis | Sur le serveur | Sur ton Mac |
|---|---|---|
| **Ton téléphone** | L'application OpenCode, connexion « Serveur » | L'application OpenCode, connexion « Mac » (Mac allumé) |
| **Ton Mac** | `oc-serveur` | `opencode`, comme d'habitude |
| **N'importe quel navigateur** | `https://opencode.ton-domaine.com` avec auth | |
| **Un terminal** | `ssh mon-serveur`, puis `su - ia` et `cco` | |
| **(Option) Telegram** | Ton bot | |

Le réflexe : une tâche longue, ou que tu veux suivre en déplacement, tu la lances sur le serveur. Un travail devant ton ordinateur, sur des fichiers qui ne sont que sur ton Mac, tu restes sur ton Mac. Dans l'application, tu passes de l'un à l'autre en changeant de connexion.

### Et si tu veux un agent personnel ?

Ton serveur peut aussi accueillir une boucle plus autonome, pensée comme un assistant personnel : [[semaine-3-nod|Nod, l'agent personnel de n8n]], ou [[semaine-3-hermes-agent|Hermes]]. C'est optionnel : pour travailler avec ton contexte et tes skills, OpenCode et son application suffisent.

### (Si tu l'as installé) Bien utiliser le bot Telegram

Le bot fait beaucoup plus que l'ancien pont. Les commandes utiles au quotidien :

| Dans Telegram | Ce que ça fait |
|---|---|
| `/new` | Nouvelle session propre |
| `/sessions` | Reprendre une session précédente |
| `/projects` | Choisir le projet (ton workspace `/opt/workspace`) |
| `/skills` | Parcourir tes skills et en lancer un |
| `/mcps` | Activer ou couper un MCP |
| `/abort` | Arrêter la tâche en cours |
| `/status` | Version, santé du serveur, projet, session et modèle |
| `/settings` | Tes préférences d'affichage |

- **Changer de modèle** directement dans la conversation (tes favoris OpenCode apparaissent en premier).
- **Vocaux et fichiers** : envoie un vocal (si tu as configuré la transcription), une image, un PDF.
- **Les questions et les permissions** de l'IA arrivent avec des boutons : réponds-y, sinon la tâche reste en attente.
- **Trop de messages à chaque étape ?** Dans `/settings`, active le **mode de sortie compact** : un seul message de progression par étape au lieu d'un message par outil appelé.

### Personnaliser le comportement

Le fichier `AGENTS.md` à la racine de ton vault contrôle le comportement de ton IA sur le serveur. Modifie-le depuis Obsidian sur ton Mac, Obsidian Sync propage les changements vers `/opt/workspace/` en quelques secondes.

Tu peux y ajouter :
- Comment traiter les brain dumps (vocal → note structurée)
- Tes commandes personnalisées
- Le ton et le style de réponse de ton IA

---

## Si tu rencontres un problème

**L'application mobile ne se connecte pas au serveur :**
- Le lien d'appairage ne marche qu'une fois et expire au bout de 5 minutes : relance `opencode pair --remote` sur le serveur (en tant que `ia`) et scanne le nouveau QR code
- Vérifie que le serveur tourne : `systemctl status opencode-web.service` (ou le service qui l'a remplacé)
- Tu as changé le mot de passe du serveur ? Ça déconnecte tous les appareils : refais l'appairage

**La connexion « Mac » de l'application ne répond pas :**
- Ton Mac est en veille ou éteint : c'est la limite de cette connexion. Pour une tâche qui doit tourner pendant que ton Mac dort, utilise la connexion « Serveur »

**`oc-serveur` ne se connecte pas depuis ton Mac :**
- Le tunnel SSH est peut-être tombé : ferme-le (`pkill -f "4096:127.0.0.1"`) et relance `oc-serveur`
- Vérifie que tu te connectes bien en SSH au serveur : `ssh -p 2222 root@[TON_IP]`

**Le bot Telegram ne répond pas (si tu l'as installé) :**
- `systemctl status opencode-telegram-bot` puis `journalctl -u opencode-telegram-bot -n 50 --no-pager`
- Vérifie le token BotFather et ton User ID dans `/home/ia/.config/opencode-telegram-bot/.env`
- « OpenCode server is not available » : le serveur ne tourne pas, `OPENCODE_SERVER_VERSION` ne correspond pas (V2), ou le mot de passe est faux. Les logs le disent en clair

**Le bot répond, mais pas avec ta config (mauvais modèle, erreur de provider) :**
- Un ancien serveur OpenCode occupe peut-être le port : `sudo ss -tlnp | grep 4096` doit montrer un seul processus, celui de `opencode-web.service`
- Vérifie que ce serveur a démarré dans `/opt/workspace` (`WorkingDirectory` du service) : c'est là qu'il lit ton `opencode.json`
- Dans Telegram, `/projects` doit pointer sur `/opt/workspace`, puis `/new` pour repartir d'une session propre

**L'interface web ne charge pas :**
- `systemctl status opencode-web.service`
- Vérifie le reverse proxy (Cloudron App Proxy / Cloudflare Tunnel / Caddy selon ton choix)
- Test direct sur le serveur : `curl http://127.0.0.1:4096/`

**Tout est tombé après une mise à jour du serveur (Node.js, reboot) :**
- Les modules compilés peuvent casser quand Node change de version : réinstalle le bot (`npm install -g @grinev/opencode-telegram-bot@latest`) et redémarre le service
- Pense aussi à vérifier `systemctl status obsidian-sync-*.service` : une synchro tombée en silence ne se voit pas tout de suite

**Un dossier ne se synchronise pas (Obsidian Sync) :**
- `systemctl status obsidian-sync-*.service`
- `journalctl -u obsidian-sync-[nom] -n 50` pour voir les logs
- Vérifie ta quota Obsidian Sync

**Un dossier ne se synchronise pas (Git) :**
- `crontab -u ia -l` pour voir le cron
- Test manuel : `su - ia -c "cd /opt/workspace/[nom] && git pull"`
- Vérifie que le PAT GitHub est encore valide

**Permissions cassées sur /opt/workspace :**
- `sudo chown -R ia:ia /opt/workspace`
- `sudo chmod -R 755 /opt/workspace`

**OpenCode ne trouve pas la clé d'un provider :**
- `cat /home/ia/.config/opencode/auth.json` (en tant que ia)
- Vérifie le format selon le provider dans la doc OpenCode (https://opencode.ai/v2/docs/providers)

---

## Checklist