⚠ Mise à jour importante : juin 2026
  Cette solution n'est plus recommandée par défaut
  
    **Notre recommandation aujourd'hui :** OpenCode sur ton serveur, avec l'application mobile
    OpenCode appairée à ton serveur et à ton Mac. Tout est dans{" "}
    [[semaine-3-ia-opencode|Installer OpenCode sur ton serveur]].
  
  
    Depuis le **15 juin 2026**, Anthropic a changé sa politique de facturation
    pour Claude Code utilisé en mode *headless* (commande `claude -p`,
    Agent SDK, GitHub Actions, bots tiers comme notre bot Telegram).
    Ces usages basculent dans une **enveloppe « Agent SDK » séparée** :
    20 $/mois pour Pro, 100 $/mois pour Max 5x, 200 $/mois pour Max 20x. Une fois
    cette enveloppe consommée, tout passe au **tarif API plein**.
  
  
    Concrètement, faire tourner un bot Telegram qui appelle Claude Code sur ton serveur
    devient très vite cher : une seule analyse complexe peut coûter 10–15 € en crédits.
    Pour la plupart des participants, ce n'est plus rentable. Cette leçon reste documentée
    pour ceux qui ont un usage très ponctuel ou qui veulent rester sur Claude Code
    coûte que coûte, mais regarde la vidéo et les alternatives avant de te lancer.
  
  
    **Source officielle :**{" "}
    [
      Use the Claude Agent SDK with your Claude plan (Anthropic Help Center)
    ](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan)
  

### Les alternatives recommandées (TL;DR de la vidéo)

  
    Recommandé #1 si tu restes sur Claude
    Mac mini à la maison + /remote-control
    
      Un vieux Mac (ou un Mac mini neuf, ~600 €) toujours allumé chez toi. Tu y lances
      Claude Code, et depuis ton téléphone tu fais `/remote-control` pour piloter
      ta session à distance. Pas de coût marginal, tu restes dans ton forfait Claude Pro/Max.
    
  

  
    Recommandé #2 si tu veux un VPS
    OpenCode sur ton serveur + OpenRouter
    
      Plutôt que Claude Code sur le serveur, installe **OpenCode** branché sur
      OpenRouter (GLM 5.3 Flash, etc.). Tu paies à la consommation : 3-4 centimes
      par requête au lieu de plusieurs euros. Tu pilotes ensuite ton serveur avec l'application
      mobile OpenCode, appairée au serveur et à ton Mac. Voir la leçon [[semaine-3-ia-opencode|Installer OpenCode sur ton serveur]].
    
  

  
    Bonus
    Claude Channels (Claude Desktop)
    
      Si tu utilises Claude Desktop, les **Channels** permettent d'envoyer des messages
      depuis Telegram qui arrivent dans ton Claude ouvert sur ton ordi. Pas une vraie alternative
      autonome, mais utile en complément.
    
  

  
    Stack idéale
    Mix Claude + OpenCode
    
      Claude Code sur ton ordi (avec `/remote-control` pour le mobile), OpenCode sur ton
      serveur avec OpenRouter et l'application mobile OpenCode pour les tâches automatisées
      récurrentes et la capture vocale. Tu profites du meilleur des deux mondes sans exploser ta facture.
    
  

---

## Cette leçon est pour les utilisateurs Claude Code

Si tu utilises **OpenCode**, va sur la leçon *Installer OpenCode sur ton serveur*, la procédure est différente.

**Prérequis :** Tu as complété la leçon précédente (installer et sécuriser ton serveur). Ton VPS Hetzner tourne avec Cloudron, n8n et NocoDB, et le SSH est durci (clé ed25519, port 2222, fail2ban).

---

## L'idée : répliquer ta config locale sur le serveur

Tu utilises déjà Claude Code en local sur ton Mac, avec ta config (`~/.claude/` : skills, agents, commands ; `~/.claude.json` : MCP user-scope, OAuth) et ton workspace (Second Cerveau + éventuellement d'autres coffres ou projets). L'objectif de cette leçon : **te retrouver dans exactement le même environnement** quand tu te connectes à ton serveur.

Le prompt qu'on va lancer suit cette logique :
1. **Inspecte ta config locale** (config Claude Code + workspace + méthodes de sync)
2. **Te présente un récap** et te demande ce qu'il faut répliquer sur le serveur
3. **Réplique tout** (MCP, skills, CLAUDE.md, dossiers du workspace, sync continu) sur le serveur dans `/opt/workspace/`
4. **Installe le bot Telegram** comme channel principal mobile (texte, vocal, photo, doc)
5. **Authentifie Claude Code** sur le serveur avec ton compte Claude (Max / Pro)

  Ce qu'on ajoute à ton serveur
  
    Ton VPS Hetzner (déjà configuré)
    Cloudron + n8n + NocoDB + SSH durci
  
  ↓
  
    
      Claude Code (config clonée)
      MCP, skills, agents, commands, CLAUDE.md
    
    
      /opt/workspace
      Tes dossiers synchronisés
    
    
      claude-telegram-bot
      Texte, vocal, photo, doc
    
    
      Auth Claude OAuth
      Via /login dans le bot Telegram
    
  

> **Pas de clé API à fournir.** Claude Code utilise ton abonnement Claude (Max ou Pro) via OAuth. Tu fais `/login` une fois depuis Telegram, c'est tout.

---

## Préparer ton bot Telegram

Tu vas créer ton propre bot Telegram pour pouvoir parler à ton IA depuis n'importe où.

1. Ouvre **Telegram** sur ton téléphone ou ton ordinateur
2. Cherche **@BotFather** dans la barre de recherche
3. Envoie-lui : `/newbot`
4. Il te demande un **nom** d'affichage (ex : `Mon IA Perso`)
5. Il te demande un **username** qui doit finir par `bot` (ex : `prenom_ia_bot`)
6. BotFather te répond avec un **token** au format `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`
7. **Copie ce token**, tu en auras besoin dans le prompt

### Trouver ton User ID Telegram

Tu as aussi besoin de ton **ID numérique** Telegram (pas ton username) :

1. Dans Telegram, cherche **@userinfobot**
2. Envoie-lui n'importe quel message
3. Il te répond avec ton **ID** (un nombre comme `940098352`)
4. Note-le, c'est ce qui permet au bot de n'accepter que tes messages

---

## Prérequis à rassembler

Côté infos serveur et Telegram :

| # | Information | Où la trouver |
|---|---|---|
| 1 | **IP du serveur** | Dashboard Hetzner / `Infrastructure.md` |
| 2 | **Domaine** | Cloudflare / `Infrastructure.md` |
| 3 | **Token bot Telegram** | BotFather (étape juste au-dessus) |
| 4 | **Ton User ID Telegram** | @userinfobot |
| 5 | **Clé API OpenAI** (pour transcription vocale Whisper) | platform.openai.com/api-keys |

Pas besoin de pré-rassembler la config Claude (MCP, skills, etc.) : l'IA va **inspecter ta config Claude Code locale** et te demander ce qu'elle ne peut pas lire (typiquement les identifiants Obsidian Sync si tu en as).

> **Pourquoi une clé OpenAI ?** Le bot Telegram utilise **Whisper** pour transcrire tes vocaux en texte avant de les envoyer à Claude. Ça coûte quelques centimes par mois. Le modèle principal (Claude) reste géré par ton abonnement.

---

## Installation (via Claude Code)

Ouvre **Claude Code** sur ton ordinateur dans ton workspace courant, puis copie ce prompt en remplaçant les valeurs entre crochets :

````
Tu vas reproduire ma config Claude Code locale sur mon serveur Hetzner pour
que je retrouve exactement le même environnement quand je `ssh` dessus.

[Infos serveur et Telegram]
- IP : [TON_IP]
- Port SSH : 2222
- Domaine : [TON_DOMAINE.COM]
- Token bot Telegram : [TOKEN_BOTFATHER]
- Mon Telegram User ID : [TON_TELEGRAM_USER_ID]
- Clé API OpenAI (Whisper) : [TA_CLE_OPENAI]

Connexion SSH au serveur : `ssh -p 2222 root@[TON_IP]` (clé déjà installée,
pas de mot de passe). Cloudron gère le firewall, ne pas toucher iptables.

============================================================
PHASE 0 : INSPECTION LOCALE (sur mon Mac, AVANT le serveur)
============================================================

Ne touche PAS au serveur tant que cette phase n'est pas validée.

1. Localise ma config Claude Code locale :
   - macOS / Linux : ~/.claude/ + ~/.claude.json
   - Windows : %USERPROFILE%\.claude\ + %USERPROFILE%\.claude.json
     Si je suis dans WSL, traite-moi comme Linux.
   Lis tous les fichiers de config sans afficher les secrets dans le chat.

2. Identifie :
   - Tous les MCP au scope USER configurés dans ~/.claude.json + leurs
     paramètres et clés API (firecrawl, playwright, etc.)
   - Tous les SKILLS dans ~/.claude/skills/ (liste les dossiers)
   - Tous les AGENTS dans ~/.claude/agents/
   - Toutes les COMMANDS dans ~/.claude/commands/
   - Un CLAUDE.md global s'il existe à la racine de ~/.claude/

3. Localise mon workspace courant (le dossier où je lance Claude Code,
   `pwd`). Liste son contenu de premier niveau et identifie pour chaque
   sous-dossier :
   - Sa nature : coffre Obsidian (présence de .obsidian/), repo Git
     (présence de .git/), dossier de projet, autre.
   - Pour les coffres Obsidian : sync Obsidian Sync (présence de
     .obsidian/sync.json) ou non.
   - Pour les repos Git : remote URL (git remote -v).

4. PRÉSENTE-MOI UN RÉCAP CLAIR :

   ```
   Config Claude Code locale :
   - MCP user-scope : [liste]
   - Skills (~/.claude/skills/) : [liste]
   - Agents (~/.claude/agents/) : [liste]
   - Commands (~/.claude/commands/) : [liste]
   - CLAUDE.md global : oui / non

   Workspace local : [path]
   Dossiers détectés :
   1. [Nom] : type [coffre Obsidian / repo Git / autre], sync [Obsidian Sync / Git / inconnu]
   2. ...
   ```

5. Demande-moi :
   a) Quels MCP / skills / agents / commands je veux sur le serveur ?
      (par défaut : tous)
   b) Quels dossiers du workspace je veux répliquer sur le serveur ?
   c) Pour les dossiers où la méthode de sync est "inconnu", quelle
      méthode utiliser ? (un coffre Obsidian => toujours Obsidian Sync
      headless ; un repo de code => Git ; sinon pas de sync auto)

   Attends ma réponse avant de continuer.

============================================================
PHASE 1 : PRÉPARATION DU SERVEUR
============================================================

6. Connecte-toi en SSH : `ssh -p 2222 root@[IP]`.

7. Crée l'utilisateur dédié `ia` :
   - useradd -m -s /bin/bash ia
   - echo "ia ALL=(ALL:ALL) NOPASSWD:ALL" > /etc/sudoers.d/ia
   - chmod 440 /etc/sudoers.d/ia

8. Crée /opt/workspace avec les bonnes permissions :
   - mkdir -p /opt/workspace
   - chown -R ia:ia /opt/workspace
   - chmod 755 /opt/workspace

9. Installe Claude Code via la méthode officielle Anthropic :
   - Va lire https://docs.claude.com/en/docs/claude-code/setup pour la
     méthode d'installation native recommandée sur Ubuntu (apt ou binaire).
     PAS npm (déprécié).
   - Installe en system-wide pour que l'utilisateur ia puisse l'utiliser.
   - Vérifie : su - ia -c 'claude --version'

============================================================
PHASE 2 : RÉPLIQUER LA CONFIG CLAUDE CODE
============================================================

10. Recrée ~/.claude/ pour l'utilisateur ia :
    - mkdir -p /home/ia/.claude
    - Copie ~/.claude/skills/ depuis mon Mac vers /home/ia/.claude/skills/
      (seulement les skills validés en Phase 0).
    - Copie ~/.claude/agents/ → /home/ia/.claude/agents/
    - Copie ~/.claude/commands/ → /home/ia/.claude/commands/
    - Copie CLAUDE.md global si présent → /home/ia/.claude/CLAUDE.md
    - chown -R ia:ia /home/ia/.claude

11. Recrée les MCP user-scope :
    - Pour chaque MCP validé en Phase 0 :
      su - ia -c 'claude mcp add --scope user [nom] [commande] [args]'
      avec les variables d'environnement (clés API) nécessaires.
    - Vérifie : su - ia -c 'claude mcp list'

============================================================
PHASE 3 : SYNCHRONISER LES DOSSIERS DU WORKSPACE
============================================================

12. Pour chaque dossier validé en Phase 0, choisis la méthode adaptée
    (un coffre Obsidian se synchronise TOUJOURS via Obsidian Sync headless,
    jamais via Git ; Git est réservé aux repos de CODE) :

    A) Obsidian Sync (officiel, headless), pour tous les coffres Obsidian :
       - Lis https://help.obsidian.md/sync/headless pour la procédure
         exacte (version actuelle).
       - Installe le binaire Obsidian CLI dans /usr/local/bin/ (lecture
         par tous).
       - Demande-moi le mot de passe Obsidian Sync (je le donne quand
         tu en as besoin, pas avant).
       - En tant que ia : `obsidian login` puis activation du vault
         avec target `/opt/workspace/[NOM_DU_DOSSIER]`.
       - Crée un service systemd `obsidian-sync-[NOM].service` (un par
         vault si plusieurs) qui lance le daemon en headless.
       - systemctl daemon-reload && systemctl enable --now le service.

    B) Git, uniquement pour des repos de CODE (jamais pour un coffre) :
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

13. Vérifie que /opt/workspace contient bien tous les dossiers validés
    avec les bonnes permissions (ia:ia, 755).
    Vérifie que les fichiers CLAUDE.md / AGENTS.md des coffres sont bien
    synchronisés.

============================================================
PHASE 4 : SYMLINK SKILLS DU COFFRE + ALIAS CC
============================================================

14. Si un de mes coffres synchronisés contient un dossier de skills
    (typiquement `Second Cerveau/4 TOOLS/skills/`), crée un symlink
    .claude/skills à la racine du workspace pour que Claude Code les voie :
    - En tant que ia :
      mkdir -p /opt/workspace/.claude
      ln -s "/opt/workspace/[NOM_DU_COFFRE]/Second Cerveau/4 TOOLS/skills" /opt/workspace/.claude/skills
    - Vérifie : ls -la /opt/workspace/.claude/skills/ doit lister les
      skills du coffre.

15. Alias `cc` dans /home/ia/.bashrc :
    alias cc="cd /opt/workspace && claude"
    Recharge.

============================================================
PHASE 5 : BOT TELEGRAM
============================================================

16. Vérifie Node.js et installe Bun (le bot tourne en Bun).
    Lis le README de https://github.com/linuz90/claude-telegram-bot
    pour la config exacte.

17. Clone le bot dans /opt/workspace/telegram-bot/ :
    - git clone https://github.com/linuz90/claude-telegram-bot /opt/workspace/telegram-bot
    - chown -R ia:ia /opt/workspace/telegram-bot
    - su - ia -c 'cd /opt/workspace/telegram-bot && bun install'

18. Crée /opt/workspace/telegram-bot/.env (owner ia:ia, mode 600) :
    TELEGRAM_BOT_TOKEN=[TOKEN_BOTFATHER]
    TELEGRAM_ALLOWED_USERS=[TON_TELEGRAM_USER_ID]
    CLAUDE_WORKING_DIR=/opt/workspace
    OPENAI_API_KEY=[CLE_OPENAI]

19. Crée /etc/systemd/system/claude-telegram.service :
    [Unit]
    Description=Claude Code Telegram Bot
    After=network-online.target
    [Service]
    Type=simple
    User=ia
    WorkingDirectory=/opt/workspace/telegram-bot
    Environment="PATH=/home/ia/.bun/bin:/usr/local/bin:/usr/bin:/bin"
    ExecStart=
    Restart=always
    RestartSec=10
    [Install]
    WantedBy=multi-user.target

    systemctl daemon-reload && systemctl enable --now claude-telegram.service

============================================================
PHASE 6 : AUTH CLAUDE CODE (étape interactive)
============================================================

20. Sur Telegram, envoie /login au bot. Le bot affiche une URL
    d'authentification. Suis cette URL dans ton navigateur, connecte-toi
    avec ton compte Claude Max / Pro. Le bot confirmera la connexion.

    Guide-moi pas à pas. Attends ma confirmation que le login est OK
    avant de continuer.

21. Vérifie : envoie un message texte au bot ("Liste-moi 3 dossiers
    de mon vault"). Le bot doit répondre avec le contexte de mon
    workspace.

============================================================
PHASE 7 : VÉRIFICATIONS + INFRASTRUCTURE.MD
============================================================

22. Lance les vérifs finales :
    - claude --version (en tant que ia) → OK
    - claude mcp list (en tant que ia) → liste les MCP répliqués
    - ls -la /opt/workspace/.claude/skills → skills du coffre visibles
    - systemctl status obsidian-sync*.service (si applicable) → active
    - ls /opt/workspace → tous les dossiers prévus
    - Bot Telegram : test message texte + vocal + photo

23. Mets à jour `Second Cerveau/4 TOOLS/Infrastructure.md` :

    ## IA sur serveur (Claude Code)

    - **Utilisateur Linux** : ia
    - **Workspace serveur** : /opt/workspace
    - **Permissions** : owner ia:ia, mode 755
    - **Claude Code** : version [X.Y.Z]
    - **Auth** : OAuth via abonnement Claude (login fait via Telegram /login)
    - **MCP répliqués** : [liste]
    - **Skills répliqués** : depuis ~/.claude/skills/ local + symlink vers /opt/workspace/.claude/skills/
    - **Alias terminal** : cc (su - ia puis cc)
    - **Date d'installation** : [YYYY-MM-DD]

    ## Synchronisation des dossiers (/opt/workspace)

    | Dossier | Méthode de sync | Service systemd / Cron |
    |---|---|---|
    | [Nom 1] | Obsidian Sync | obsidian-sync-[nom1].service |
    | [Nom 2] | Git | cron toutes les 2 min |
    | [Nom 3] | Manuel | aucun |

    ## Bot Telegram (claude-telegram-bot)

    - **Nom** : @[USERNAME_DU_BOT]
    - **Allowed user ID** : [TON_TELEGRAM_USER_ID]
    - **Repo** : linuz90/claude-telegram-bot
    - **Service systemd** : claude-telegram.service
    - **Vocal (Whisper)** : activé via OPENAI_API_KEY

    Mets aussi à jour la ligne `updated:` du frontmatter à la date du jour.

24. Récap final dans le chat avec toutes les URLs et services.

Règles importantes :
- Pour la Phase 6 (auth interactive via /login), attends ma confirmation.
- Pour le reste : fais tout en SSH sans me demander d'intervenir.
- Si une étape échoue, corrige avant de passer à la suite.
- Si la doc officielle d'un outil a évolué depuis ton entraînement,
  fais confiance à la doc plutôt qu'à ta mémoire.
````

**Laisse Claude Code travailler.** Il te demande deux choses : (1) ce que tu veux répliquer après la Phase 0 d'inspection, (2) confirmer le `/login` en Phase 6. Le reste tourne tout seul.

> **Combien de temps ?** 15-25 minutes selon le nombre de dossiers à synchroniser et la taille de tes vaults Obsidian (sync initial).

---

## Après l'installation

### Accéder à ton IA

Tu as **3 façons** de parler à ton IA :

1. **Telegram** : envoie texte, vocal, photo ou document à ton bot. Il répond avec tout le contexte de `/opt/workspace`.
2. **Terminal** : `ssh mon-serveur` (alias créé dans la leçon serveur), puis `su - ia` et `cc`
3. **Remote Control natif (sur ta session locale Mac, pas le serveur)** : si tu lances une session `claude` sur ton Mac et que tu fais `/remote-control`, tu peux la piloter depuis l'app Claude mobile. Ça reste sur ta machine. Pour piloter le serveur, utilise Telegram ou SSH.

### Personnaliser le comportement

Le fichier `CLAUDE.md` à la racine de chaque coffre / projet contrôle le comportement de Claude Code dans ce dossier. Tu modifies depuis Obsidian sur ton Mac, Obsidian Sync propage les changements vers `/opt/workspace/` en quelques secondes.

Tu peux y ajouter :
- Comment traiter les brain dumps (vocal → note structurée)
- Tes commandes personnalisées
- Le ton et le style de réponse

### Commandes utiles via Telegram

- `/login` : (ré)authentifier Claude Code sur le serveur
- `/clear` : effacer l'historique de la conversation Telegram
- Texte / vocal / photo / doc : Claude répond avec le contexte de ton workspace

---

## Si tu rencontres un problème

**Le bot répond *« Not logged in »* :**
- Envoie `/login` au bot et suis l'URL d'authentification
- Connecte-toi avec ton compte Claude (Max / Pro)

**`Claude Code process exited with code 1` :**
- L'utilisateur `ia` n'est pas authentifié
- `ssh -p 2222 root@TON_IP` puis `su - ia -c 'claude --version'`
- Renvoie `/login` au bot

**Le bot ne répond pas du tout :**
- `systemctl status claude-telegram.service`
- `journalctl -u claude-telegram -n 50`
- Vérifie ton User ID dans `/opt/workspace/telegram-bot/.env`

**Un dossier ne se synchronise pas (Obsidian Sync) :**
- `systemctl status obsidian-sync-*.service`
- `journalctl -u obsidian-sync-[nom] -n 50`
- Vérifie ta quota Obsidian Sync

**Un dossier ne se synchronise pas (Git) :**
- `crontab -u ia -l` pour voir le cron
- Test manuel : `su - ia -c "cd /opt/workspace/[nom] && git pull"`
- Vérifie que le PAT GitHub est encore valide

**Les skills du coffre ne sont pas visibles :**
- Vérifie le symlink : `ls -la /opt/workspace/.claude/skills`
- Si cassé, recrée : `ln -s "/opt/workspace/[COFFRE]/Second Cerveau/4 TOOLS/skills" /opt/workspace/.claude/skills`

**Les notes vocales ne sont pas transcrites :**
- Vérifie `OPENAI_API_KEY` dans `/opt/workspace/telegram-bot/.env`
- La clé doit commencer par `sk-` et avoir du crédit sur OpenAI

**Permissions cassées sur /opt/workspace :**
- `sudo chown -R ia:ia /opt/workspace`
- `sudo chmod -R 755 /opt/workspace`

---

## Checklist