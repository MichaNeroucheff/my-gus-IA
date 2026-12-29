Leçon Track B (avec serveur)
  Cette leçon est optionnelle : tout le bootcamp fonctionne sans serveur. Avant de te lancer, vérifie l'arbitrage dans [[semaine-3-besoin-serveur|As-tu besoin d'un serveur ?]]. Coût : ~8 à 10 €/mois de VPS. Prérequis : être à l'aise avec le terminal. Temps : 1 à 2 h. Et si tu bloques plus de 30 minutes sur une étape, arrête-toi et passe en track A : ce n'est pas un échec, c'est le bon arbitrage.

## Pourquoi un serveur ?

Cette étape est **facultative**, y compris pour le hackathon : tu n'en as pas nécessairement besoin. Mais si tu veux aller plus loin, c'est un game changer.

**Ce que ça te permet :**
- Héberger des services open source (**n8n**, **NocoDB**, etc.) gratuitement
- Automatiser des tâches **24/7**, même quand ton ordi est éteint
- Ton IA accessible **depuis ton téléphone** avec l'application mobile OpenCode, ou l'interface web `opencode.ton-domaine.com` ([[semaine-3-ia-opencode|Installer OpenCode sur ton serveur]])

**Exemple concret :** Chez Perspectives, on héberge tous nos services sur notre propre serveur. On économise plus de 1000EUR/mois :
- NocoDB : 12-15EUR/utilisateur x 10 = ~150EUR/mois → **gratuit**
- n8n hébergé : 20EUR/mois → **gratuit**
- Et ainsi de suite...

---

## Ce qu'on va installer

1. **Cloudron** : panneau de contrôle qui gère tout (SSL, domaines, mises à jour, backups)
2. **n8n** : logiciel d'automatisation (on l'utilisera en détail plus tard)
3. **NocoDB** : base de données collaborative open source

À la fin, tu auras un **serveur prêt à accueillir ton IA** et tes services.

  Architecture de ton serveur
  
    Ton VPS (Hetzner ou Hostinger)
    Ubuntu 24.04, ~8 à 10€/mois
  
  ↓
  
    Cloudron
    Panneau de contrôle : SSL, backups, mises à jour auto
  
  ↓
  
    
      n8n
      Automatisations
    
    
      NocoDB
      Base de données
    
  

---

## Vue d'ensemble

Le processus se décompose en **3 grandes étapes** :

**Étape 1 : Prérequis** (~15 min)
- Générer (ou récupérer) ta clé SSH publique avec ton IA
- Commander un VPS (Hetzner ou Hostinger) en y collant directement ta clé SSH
- Avoir un nom de domaine géré par Cloudflare
- Récupérer ta Global API Key Cloudflare

**Étape 2 : Installation** (un prompt, l'IA fait le reste)
- Tu colles un prompt dans ton IA, elle se connecte au serveur en clé SSH (pas de mot de passe)
- Elle installe **tout** : Cloudron, n8n, NocoDB

**Étape 3 : Durcissement** (un mini prompt)
- Comme la clé SSH est déjà active (tu l'as mise à la création), il reste juste à changer le port SSH, désactiver le mot de passe et activer fail2ban

**Tu ne touches à rien côté technique.** L'IA gère.

---

## Étape 1 : Les prérequis

### 1.1 Générer (ou afficher) ta clé SSH avec ton IA

On va coller ta **clé SSH publique** directement dans le formulaire Hetzner au moment de créer le serveur. Comme ça, dès la première connexion, c'est la clé qui authentifie ton ordi : pas de mot de passe root à gérer, et le serveur est déjà à moitié sécurisé.

Ouvre ton IA (Claude Code ou OpenCode) dans ton terminal et colle ce prompt :

```
J'ai besoin de ma clé SSH publique au format OpenSSH, pour la coller dans
le formulaire de création de serveur Hetzner.

1. Vérifie si une clé existe déjà à ~/.ssh/id_ed25519.pub
   (ou ~/.ssh/id_rsa.pub en fallback).
   - Si oui : affiche son contenu tel quel.
2. Sinon, génère une clé ed25519 :
   ssh-keygen -t ed25519 -C "$(whoami)@$(hostname)" -f ~/.ssh/id_ed25519 -N ""
   Puis affiche le contenu de ~/.ssh/id_ed25519.pub
3. Dans tous les cas, affiche-moi la clé publique dans le format OpenSSH
   (une seule ligne qui commence par "ssh-ed25519" ou "ssh-rsa"),
   prête à être copiée-collée.
4. Rappelle-moi que la clé PRIVÉE (id_ed25519 sans .pub) doit rester sur
   ma machine et ne JAMAIS être partagée. Je peux la sauvegarder dans mon
   password manager pour pouvoir la restaurer en cas de perte de mon ordi.
```

L'IA t'affiche une ligne du genre :

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI... toi@ton-mac
```

**Copie cette ligne en entier**, tu vas la coller à l'étape suivante.

> **C'est quoi une paire de clés SSH ?** Tu as deux fichiers : une clé **publique** (que tu donnes au serveur) et une clé **privée** (qui reste sur ton ordi). Quand tu te connectes, ton ordi prouve qu'il a la privée correspondante. Impossible à deviner, contrairement à un mot de passe.

---

### 1.2 Commander un VPS (Hetzner ou Hostinger)

Tu as besoin d'un VPS sous **Ubuntu 24.04**. Deux hébergeurs font parfaitement le job, choisis selon ta situation.

> **Crée ton serveur TÔT dans la semaine.** Chez Hetzner, la vérification d'identité (KYC) à l'ouverture du compte peut prendre **plusieurs jours**, et le support est parfois lent à répondre. À la dernière promo, des élèves sont restés bloqués plusieurs jours à cause de ça. Prends de l'avance. Et souviens-toi : le serveur reste **facultatif**, y compris pour le hackathon. Si Hetzner traîne, bascule sur Hostinger (Option B) ou continue sans serveur.

#### Option A : Hetzner Cloud

Interface minimaliste, datacenters en Allemagne/Finlande, facturation à l'heure (pas d'engagement), excellent rapport qualité/prix. C'est ce qu'on utilise chez Perspectives. **Seul bémol :** l'ouverture de compte passe par une vérification d'identité (KYC) qui peut prendre plusieurs jours. Crée ton compte dès le début de la semaine pour ne pas être bloqué.

![Page d'accueil Hetzner Cloud : serveurs VPS à partir de quelques euros par mois](/images/ia-mars-2026/hetzner-cloud.png)

**Quel plan choisir ?**

**Ce dont tu as besoin au minimum :** 2 vCPU, 4 Go de RAM, 80 Go de stockage. C'est suffisant pour Cloudron + 2 apps + ton IA.

> **Prix hors TVA, vérifiés le 29/09/2026.** Les hébergeurs ajustent leurs tarifs en cours d'année (Hetzner a augmenté ses prix en juin 2026) : confirme toujours le prix affiché dans la console au moment de ta commande.

| Plan | vCPU | RAM | Stockage | Prix/mois |
|---|---|---|---|---|
| **CX33** (recommandé, gamme Cost-Optimized) | 4 | 8 Go | 80 Go | ~9€ |
| CPX22 (gamme Regular, l'ancien plan de cette leçon) | 2 | 4 Go | 80 Go | ~20€ |
| CPX32 (gamme Regular, confortable) | 4 | 8 Go | 160 Go | ~36€ |

Le CPX22, recommandé ici jusqu'à mi-2026 (~5 à 6€/mois), a plus que doublé en juin : on ne le recommande plus. Le CX33 reprend son rôle au même ordre de prix, avec plus de RAM au passage. Si le CX33 n'est pas disponible à la création (sa disponibilité dépend du hardware en stock chez Hetzner), bascule sur l'**Option B Hostinger** ci-dessous : specs équivalentes, même ordre de prix.

> Hetzner propose des **backups automatiques** en option (~20% du prix). Recommandé pour pouvoir restaurer en 1 clic.

**Comment commander (Hetzner)**

1. Va sur [console.hetzner.com](https://console.hetzner.com/) et crée un compte
2. Crée un **nouveau projet** (ex : *Mon serveur IA*)
3. Clique sur **Servers** → **Add Server**
4. Configure :
   - **Location** : Nuremberg ou Helsinki (le CX33 n'est pas proposé à Falkenstein)
   - **Image** : **Ubuntu 24.04**
   - **Type** : Shared vCPU → gamme **Cost-Optimized** → plan **CX33**
   - **Networking** : laisse coché *Public IPv4* et *Public IPv6*
   - **SSH Keys** : clique sur **Add SSH key**, donne-lui un nom (ex : `ordi-perso`) et **colle la clé publique que tu as obtenue à l'étape 1.1**
   - **Backups** : **activé** (recommandé)
   - **Name** : ce que tu veux (ex : `serveur-ia`)
5. Clique sur **Create & Buy Now**

**Le serveur est créé en 30 secondes.** Note l'adresse IP, c'est la seule chose dont tu auras besoin pour la suite.

> **Plus de mot de passe root par email :** comme tu as collé ta clé SSH au moment de la création, Hetzner ne t'envoie pas de mot de passe. Tu te connecteras au serveur uniquement par clé (`ssh root@TON_IP`), et c'est déjà beaucoup plus sécurisé que la méthode mot de passe classique.

#### Option B : Hostinger (si Hetzner bloque)

L'ouverture de compte est plus simple et plus rapide que chez Hetzner. C'est la bonne alternative si ton compte Hetzner reste coincé en vérification d'identité et que tu ne veux pas attendre.

1. Va sur Hostinger et prends un **VPS KVM 2** sous **Ubuntu 24.04** (2 vCPU, 8 Go de RAM, 100 Go NVMe, environ 8€/mois en promo, renouvellement ~15€/mois). Plus de RAM et de stockage que le minimum requis, au même ordre de prix que le CX33 Hetzner.
2. Au moment de commander, colle ta **clé SSH publique** (celle de l'étape 1.1) dans l'option "SSH keys" (ou ajoute-la ensuite depuis le panneau du VPS). Même logique que chez Hetzner : la clé authentifie ton ordi dès la première connexion, pas de mot de passe à gérer.
3. Récupère l'**IP du serveur**. C'est tout ce dont tu as besoin pour la suite.

> **Attention au prix de renouvellement.** Les tarifs affichés par Hostinger sont des **promos sur engagement long** (12, 24 ou 48 mois). Le **renouvellement** se fait à un prix **environ 2x plus élevé** que le prix d'appel. Regarde le prix "à terme" avant de valider, pas seulement le prix barré.

Une fois ton VPS Hostinger prêt (Ubuntu + IP + clé SSH), **la suite est identique** : c'est juste un serveur Ubuntu. Le prompt d'installation de l'étape 2 marche pareil, remplace simplement "Hetzner" par ton serveur.

---

### 1.3 Avoir un nom de domaine avec Cloudflare

Tu as besoin d'un nom de domaine (ex : `prenom-nom.com`) pour accéder à tes services avec des URLs propres.

**Pourquoi Cloudflare ?** Cloudron (qu'on installe après) se connecte directement à l'API Cloudflare pour gérer automatiquement tous les sous-domaines et certificats SSL. Zéro configuration manuelle.

**Si tu n'as pas encore de domaine :**
1. Va sur [dash.cloudflare.com/sign-up](https://dash.cloudflare.com/sign-up) et crée un compte Cloudflare
2. Dans Cloudflare, clique sur **Register Domains** (menu de gauche)
3. Cherche un domaine disponible et achète-le (~10€/an pour un `.com`)

**Si tu as déjà un domaine ailleurs (OVH, Namecheap, etc.) :**
1. Crée un compte Cloudflare
2. Clique sur **Add a site** et entre ton domaine
3. Cloudflare te donne **2 serveurs DNS** (ex : `vera.ns.cloudflare.com`)
4. Va chez ton registrar actuel et **remplace les serveurs DNS** par ceux de Cloudflare
5. Attends la propagation (quelques minutes à quelques heures)

> **Important :** Les DNS de ton domaine **doivent** être gérés par Cloudflare. C'est ce qui permet à Cloudron de tout configurer automatiquement.

---

### 1.4 Récupérer ta Global API Key Cloudflare

On va utiliser la **Global API Key** de Cloudflare. C'est une clé unique qui donne un accès complet à ton compte, Cloudron en a besoin pour gérer les DNS et créer les sous-domaines automatiquement.

1. Va sur [dash.cloudflare.com/profile/api-tokens](https://dash.cloudflare.com/profile/api-tokens)
2. Dans la section **API Keys** (pas *API Tokens*), trouve **Global API Key**
3. Clique sur **View**
4. Confirme ton mot de passe Cloudflare
5. **Copie la clé** et garde-la précieusement

Tu auras aussi besoin de ton **email Cloudflare** (celui avec lequel tu t'es inscrit). Note-le.

---

### 1.5 Rassembler toutes les informations

Avant l'installation, vérifie que tu as **tout** :

| # | Information | Où la trouver | Exemple |
|---|---|---|---|
| 1 | **IP du serveur** | Dashboard Hetzner | `123.45.67.89` |
| 2 | **Ton domaine** | Cloudflare | `prenom-nom.com` |
| 3 | **Email Cloudflare** | Ton compte Cloudflare | `prenom@email.com` |
| 4 | **Global API Key Cloudflare** | Récupérée en 1.4 | `a1b2c3d4e5f6...` |

> Plus besoin du mot de passe root (la clé SSH s'en occupe). Si tu as ces 4 infos, tu es prêt.

---

## Étape 2 : Installation (via ton IA)

**C'est ici que la magie opère.** Tu vas copier un seul prompt dans ton IA (Claude Code ou OpenCode), et elle va se connecter à ton serveur par clé SSH pour tout installer :

- **Cloudron** (panneau de contrôle avec mises à jour auto, backups, SSL)
- **n8n** (automatisations)
- **NocoDB** (base de données gratuite)

> **Tu as pris Hostinger ?** Rien ne change. C'est un serveur Ubuntu comme un autre : le prompt ci-dessous fonctionne à l'identique, l'IA se connecte en SSH avec ta clé de la même façon. Remplace juste "Hetzner" par ton serveur dans le prompt.

### C'est quoi Cloudron ?

![Cloudron : panneau de contrôle pour self-hosting avec plus de 130 applications](/images/ia-mars-2026/cloudron-homepage.png)

Un panneau de contrôle pour ton serveur. Tu cliques, ça s'installe. L'équivalent d'un *App Store* avec plus de 130 apps disponibles. Il gère automatiquement :
- Les **mises à jour** de toutes tes applications
- Les **backups** quotidiens de chaque service (restauration en 1 clic)
- Les **certificats SSL** (HTTPS)
- Les **noms de domaine** (sous-domaines créés automatiquement via Cloudflare)
- Le **firewall** et la sécurité

**Tarif :** Cloudron est **gratuit jusqu'à 2 applications**. C'est exactement ce qu'on va installer (n8n + NocoDB). Si tu veux ajouter d'autres apps plus tard (Ghost, Nextcloud, Gitea, l'interface web OpenCode...), tu passes au plan Pro à **15€/mois** pour un nombre illimité d'apps.

### Lancer l'installation

1. Ouvre **ton IA** (Claude Code ou OpenCode) sur ton ordinateur
2. **Copie-colle le prompt ci-dessous** en remplaçant les valeurs entre crochets `[...]` par tes informations :

````
Tu vas configurer mon serveur Hetzner de A à Z. Voici les informations :

- IP du serveur : [TON_IP]
- Mon domaine : [TON_DOMAINE.COM]
- Email Cloudflare : [TON_EMAIL_CLOUDFLARE]
- Global API Key Cloudflare : [TA_GLOBAL_API_KEY]

Authentification SSH : par clé. Ma clé publique est déjà installée sur le
serveur (collée au moment de la création chez Hetzner). Tu te connecteras
avec : ssh root@[TON_IP]  (pas de mot de passe demandé).

Fais les étapes suivantes dans l'ordre.

PARTIE 1 : INSTALLER CLOUDRON (technique, via SSH)

1. INSTALLER CLOUDRON SUR LE SERVEUR
   - ssh root@[IP] puis :
   - wget https://cloudron.io/cloudron-setup && chmod +x cloudron-setup && ./cloudron-setup
   - Quand c'est terminé, tape Y pour redémarrer
   - Attends 1-2 minutes que le serveur redémarre
   - Vérifie que Cloudron répond : curl -sk https://localhost | head -5

PARTIE 2 : CONFIGURER CLOUDRON + APPS (tu me guides, je fais manuellement)

Guide-moi pas à pas dans mon navigateur. Dis-moi exactement quoi faire à
chaque écran. Attends que je confirme avant de passer à l'étape suivante.

2. CONFIGURER CLOUDRON
   Dis-moi d'ouvrir https://[IP] dans mon navigateur (accepter le
   certificat auto-signé). Puis guide-moi dans l'assistant :
   a) Écran 1 (Domaine) : entrer mon domaine [DOMAINE]
   b) Sélectionner Cloudflare comme provider DNS
   c) Token Type : choisir "Global API Key"
   d) Email Cloudflare : [EMAIL_CLOUDFLARE]
   e) Global API Key : [GLOBAL_API_KEY]
   f) "Enable proxying for new DNS records" → Oui
   g) Écran 2 (Admin) : créer mon compte admin (nom, email, username, mot de passe)
   h) Vérifier que https://my.[DOMAINE] est accessible avec un cadenas vert

3. CRÉER UN COMPTE CLOUDRON.IO
   Dis-moi d'aller sur https://cloudron.io et de créer un compte gratuit.
   Puis de retourner dans mon Cloudron, aller dans App Store, et me
   connecter avec ce compte cloudron.io. Attends ma confirmation.

4. INSTALLER N8N
   Guide-moi dans l'App Store de Cloudron :
   - Chercher "n8n" → Install
   - Sous-domaine : automate (→ automate.[DOMAINE])
   - Contrôle d'accès : "Leave user management to the app"
   - Attendre 2-3 minutes
   - M'envoyer sur https://automate.[DOMAINE] pour créer mon compte admin
   Attends ma confirmation.

5. INSTALLER NOCODB
   Même chose :
   - App Store → "NocoDB" → Install
   - Sous-domaine : sheets (→ sheets.[DOMAINE])
   - Contrôle d'accès : "Leave user management to the app"
   - Attendre 2-3 minutes
   - M'envoyer sur https://sheets.[DOMAINE]
   Attends ma confirmation.

Règles importantes :
- Pour les parties manuelles (2, 3, 4, 5) : guide-moi écran par écran, et
  attends que je confirme avant de continuer.
- Pour la partie technique (1) : fais tout en SSH sans me demander
  d'intervenir.
- Si une étape échoue, corrige avant de passer à la suite.

À LA FIN, créer le fichier Infrastructure.md

1. Récap conversationnel : liste ce qui est installé et fonctionnel avec
   les URLs.
2. Localise mon coffre (Second Cerveau) en demandant si tu ne le sais pas.
3. Crée le fichier `Second Cerveau/4 TOOLS/Infrastructure.md` avec
   exactement ce template (remplace les valeurs entre crochets) :

   ```markdown
   ---
   type: infrastructure
   created: [YYYY-MM-DD]
   updated: [YYYY-MM-DD]
   ---

   # Infrastructure

   ## Serveur

   - **Hébergeur** : Hetzner Cloud
   - **Plan** : [CX33 / autre]
   - **Datacenter** : [Nuremberg / Helsinki]
   - **IP** : [TON_IP]
   - **OS** : Ubuntu 24.04
   - **Date de création** : [YYYY-MM-DD]
   - **Backups Hetzner** : activés / désactivés

   ## Accès SSH

   - **Auth** : clé ed25519 (clé publique collée à la création Hetzner)
   - **Port** : 22 (durcissement à venir)
   - **Emplacement clé privée** : ~/.ssh/id_ed25519
   - **Alias local** : à créer après durcissement

   ## DNS

   - **Domaine** : [DOMAINE]
   - **Registrar / DNS** : Cloudflare
   - **Email Cloudflare** : [EMAIL]

   ## Cloudron

   - **URL** : https://my.[DOMAINE]
   - **Plan** : Free (2 apps max)
   - **Auth Cloudflare DNS** : Global API Key

   ## Apps installées

   | App | URL | Date d'install |
   |---|---|---|
   | n8n | https://automate.[DOMAINE] | [YYYY-MM-DD] |
   | NocoDB | https://sheets.[DOMAINE] | [YYYY-MM-DD] |

   ## Sécurité

   _À compléter après le durcissement SSH._

   ## Notes
   ```

4. Confirme-moi que le fichier est créé et lisible.
````

3. **Laisse l'IA travailler.** Elle alterne entre deux modes :
   - **Mode technique** : elle se connecte en SSH par clé et installe Cloudron automatiquement
   - **Mode guide** : elle te dit quoi faire dans ton navigateur, étape par étape

> **Combien de temps ?** 15-20 minutes au total. L'installation de Cloudron prend 10-15 minutes à elle seule.

---

## Étape 3 : Durcir l'accès SSH

Ta clé SSH est déjà active (tu l'as collée à la création Hetzner). **Cloudron gère déjà le firewall** : il a son propre système au-dessus d'`iptables` qui ne laisse passer que ce qui est nécessaire (80, 443, le SSH, plus les ports des apps installées). Tu n'as **pas à toucher à `ufw`** ni à `iptables` à la main, ça casserait Cloudron.

Il reste 3 choses à faire pour boucler la sécurité :

- **Changer le port SSH** (de 22 → 2222) pour passer sous le radar des scanners automatiques. On le déclare dans la whitelist Cloudron (`ports.json`) pour que son firewall l'ouvre proprement.
- **Désactiver l'authentification par mot de passe** (la clé suffit, ceinture + bretelles).
- **Installer fail2ban** comme gardien : 3 essais ratés = IP bannie 1h.
- **Créer un alias SSH local** pour ne plus retaper l'IP à chaque fois.

  
    Maintenant
    
      
        🚪
        
          Port 22 visible
          Scanné en permanence par les bots
        
      
      
        🔑
        
          Clé SSH active
          Mot de passe pas encore désactivé
        
      
    
  
  
    Après cette étape
    
      
        🔒
        
          Port 2222 (caché)
          Hors radar des scanners
        
      
      
        🔑
        
          Clé SSH uniquement
          Mot de passe désactivé
        
      
      
        👮
        
          fail2ban actif
          3 essais ratés → IP bannie 1h
        
      
    
  

Copie ce prompt dans ton IA :

```
Durcis l'accès SSH de mon serveur Hetzner. Voici les infos :

- IP : [TON_IP]
- Auth actuelle : clé SSH (déjà installée à la création Hetzner)
- Cloudron est installé (gère son propre firewall iptables, ne pas
  installer ufw ni toucher iptables à la main)

Fais les étapes suivantes dans l'ordre, sans me demander d'intervenir.

1. CHANGER LE PORT SSH (sur le serveur)
   - Crée /etc/ssh/sshd_config.d/00-security.conf avec :
     Port 2222
     PubkeyAuthentication yes
     PasswordAuthentication no
     PermitEmptyPasswords no
     PermitRootLogin prohibit-password
     MaxAuthTries 3
     LoginGraceTime 30
     X11Forwarding no
   - Commente "PasswordAuthentication yes" dans /etc/ssh/sshd_config s'il y est
   - Commente "PermitRootLogin yes" dans /etc/ssh/sshd_config s'il y est
   - Valide : sshd -t
   - Si systemd socket activation (ssh.socket) :
     Crée /etc/systemd/system/ssh.socket.d/override.conf avec :
     [Socket]
     ListenStream=
     ListenStream=0.0.0.0:2222
     ListenStream=[::]:2222

2. AUTORISER LE PORT 2222 DANS LE FIREWALL CLOUDRON
   - Ajoute 2222 dans /home/yellowtent/platformdata/firewall/ports.json
     (sous "tcp"). Si le fichier n'existe pas, crée-le au bon format.
   - Recharge le firewall Cloudron : /home/yellowtent/box/src/scripts/reload-firewall.sh
     (ou redémarre le service box si le script n'existe pas dans cette version)
   - Recharge SSH : systemctl daemon-reload && systemctl restart ssh.socket ssh
   - Vérifie que le port 2222 écoute : ss -tlnp | grep 2222
   - Pas d'ufw, pas d'iptables manuels : Cloudron gère le reste tout seul.

3. INSTALLER FAIL2BAN
   - apt-get install -y fail2ban
   - Crée /etc/fail2ban/jail.local :
     [DEFAULT]
     bantime = 3600
     findtime = 600
     maxretry = 3
     ignoreip = 127.0.0.1/8 ::1
     [sshd]
     enabled = true
     port = 2222
     filter = sshd
     logpath = /var/log/auth.log
     maxretry = 3
   - systemctl enable fail2ban && systemctl restart fail2ban

4. ALIAS SSH LOCAL (sur mon ordinateur)
   - Ajoute dans ~/.ssh/config :
     Host mon-serveur
       HostName [IP]
       Port 2222
       User root
       IdentityFile ~/.ssh/id_ed25519

5. VÉRIFIER
   - ssh mon-serveur "echo OK"
   - Vérifie que le port 22 ne répond plus de l'extérieur
   - fail2ban-client status sshd
   - Récap complet à la fin

Important : ne ferme pas la connexion SSH actuelle (port 22) tant que tu
n'as pas vérifié que le port 2222 fonctionne.

6. METTRE À JOUR INFRASTRUCTURE.MD
   Dans `Second Cerveau/4 TOOLS/Infrastructure.md` :
   - Mets à jour la section "Accès SSH" :
     - Port : 22 → 2222
     - Alias local : ssh mon-serveur
   - Remplace la section "Sécurité" par :

     ## Sécurité

     - **Firewall** : géré par Cloudron (iptables), ports ouverts : 80,
       443, 2222 (SSH) + ports des apps installées. Ne pas modifier à la
       main avec ufw/iptables.
     - **Auth SSH** : clé ed25519 uniquement, mot de passe désactivé.
     - **fail2ban** : actif, 3 essais ratés → ban 1h sur le port 2222.
     - **Date de durcissement** : [YYYY-MM-DD]
   - Mets à jour la ligne `updated:` du frontmatter à la date du jour.
```

**L'IA fait tout en 2-3 minutes.** À la fin, tu te connectes avec `ssh mon-serveur` : sans mot de passe, sur un port que les bots ne scannent pas, avec un gardien automatique. Cloudron continue à gérer le firewall pour toi.

> **Pense à sauvegarder ta clé privée** dans ton gestionnaire de mots de passe (Bitwarden, 1Password). Si tu perds ton ordi, tu pourras la restaurer. En dernier recours, la **console Hetzner** dans le dashboard web donne un accès direct qui ne passe pas par SSH.

---

## Récap

Tu as maintenant :

| Service | URL | Description |
|---|---|---|
| **Cloudron** | `my.ton-domaine.com` | Panneau de contrôle (mises à jour auto, backups) |
| **n8n** | `automate.ton-domaine.com` | Automatisations |
| **NocoDB** | `sheets.ton-domaine.com` | Ta base de données gratuite |

**Sécurité :**
- Auth SSH par clé ed25519 (mot de passe désactivé)
- Port SSH changé (2222)
- fail2ban actif (3 essais → ban 1h)

**Coût total : ~8 à 10€/mois** pour le VPS (Hetzner ou Hostinger). Cloudron gratuit avec 2 apps.

---

## Synchroniser ton coffre avec le serveur (Obsidian Sync Headless)

Ton IA sur le serveur (prochaine leçon) doit travailler sur **le même coffre Obsidian que celui de ton ordi**. La question qui bloque presque tout le monde : comment garder le coffre du serveur synchro avec le tien ?

> **La bonne méthode = Obsidian Sync en mode Headless. Surtout pas Git.** Si tu demandes à ton IA comment synchroniser, elle va souvent te proposer **Git** : plus compliqué, source d'erreurs, et ce n'est PAS ce qu'on utilise ici. Ignore cette piste et impose-lui Obsidian Sync headless.

**Obsidian Sync Headless, c'est quoi ?** C'est exactement le **même Obsidian Sync** que celui qui synchronise déjà ton coffre entre tes appareils, mais dans une version **sans interface graphique** (headless) qui tourne sur le serveur. Résultat : le serveur reste synchro avec ton coffre local en continu, sans que tu aies à copier quoi que ce soit à la main. Tu écris une note sur ton ordi, elle apparaît sur le serveur. L'IA du serveur modifie une note, tu la retrouves sur ton ordi.

**Prérequis :** un abonnement **Obsidian Sync** actif (le même compte que sur ton ordi).

> **⚠️ Avant de coller le prompt ci-dessous, deux vérifications :**
>
> 1. **Modèle recommandé** : utilise un modèle adapté aux tâches complexes, comme **GLM 5.3 Flash** ou **GPT 5.6**, pour cette installation.
> 2. **Sécurité des identifiants** : la consigne est intégrée au prompt ci-dessous (étape 2). L'IA ne doit jamais te faire taper un mot de passe Obsidian Sync en clair dans le terminal : elle doit passer par une voie sécurisée (fichier temporaire protégé, variable d'environnement, ou prompt interactif sans log).

Colle ce prompt dans ton IA :

```
Installe Obsidian Sync en mode HEADLESS sur mon serveur, pour que le coffre
du serveur reste synchronisé en continu avec mon coffre Obsidian local (via
Obsidian Sync, PAS via Git).

- Serveur : ssh mon-serveur (ou ssh root@[TON_IP] si l'alias n'existe pas)
- Objectif : le serveur rejoint le même Obsidian Sync que mon ordi et se
  synchronise sur le même coffre distant (remote vault).

Étapes :
1. Installe Obsidian en mode headless sur le serveur (sans interface
   graphique, via le mécanisme adapté à un serveur Ubuntu sans écran).
2. Connecte-le à mon compte Obsidian (demande-moi mes identifiants Obsidian
   au moment voulu, ne les affiche jamais en clair, crée le plan
   d'installation en ne me demandant pas directement mes données sensibles
   pour me connecter à Obsidian Sync, fais-le via une voie sécurisée dans
   le terminal).
3. Sélectionne le MÊME remote vault que celui de mon ordi, puis lance la
   synchronisation.
4. Configure la synchro pour qu'elle tourne en continu et redémarre avec le
   serveur. Vérifie qu'un fichier créé sur mon ordi apparaît bien sur le
   serveur.
5. Note le chemin du coffre synchronisé sur le serveur, on en aura besoin
   pour brancher l'IA dessus à la prochaine leçon.

Ne me propose PAS de solution Git : je veux Obsidian Sync headless, rien
d'autre.
```

À la fin, ton serveur héberge une copie **vivante** de ton coffre : tout ce que tu changes d'un côté se retrouve de l'autre. C'est cette copie que ton IA serveur utilisera à la prochaine leçon.

---

## Si tu rencontres un problème

**L'IA n'arrive pas à se connecter en SSH :**
- Vérifie l'IP du serveur dans la console Hetzner
- Attends que le serveur ait fini de démarrer (1 min après la création)
- Vérifie que `~/.ssh/id_ed25519` existe sur ta machine et correspond à la clé publique collée chez Hetzner
- Si ça bloque : `ssh -v root@TON_IP` te montre quelle clé est essayée et pourquoi ça échoue

**Cloudron ne se connecte pas à Cloudflare :**
- Vérifie que tu as bien choisi *Global API Key* comme Token Type (pas *API Token*)
- Vérifie que l'email correspond bien à ton compte Cloudflare
- Vérifie qu'aucun espace n'a été collé dans la clé

**Le méga-prompt échoue en cours de route :**
- Relance ton IA et demande-lui de reprendre là où elle s'est arrêtée
- Donne-lui le contexte : *« Tu étais en train de configurer mon serveur [IP], tu en étais à l'étape X »*

**Après le durcissement, l'IA ne se connecte plus :**
- Le port a changé. Utilise `ssh -p 2222 root@TON_IP` ou simplement `ssh mon-serveur` (l'alias)

**Ton compte Hetzner est bloqué en vérification d'identité (KYC) :**
- C'est fréquent et ça peut durer plusieurs jours. Le support Hetzner est parfois long à répondre.
- Ne perds pas de temps : ouvre un compte **Hostinger** (Option B, section 1.2) et prends un VPS KVM Ubuntu. La suite du guide est identique.
- Rappel : le serveur est **facultatif** (même pour le hackathon), tu peux aussi continuer sans.

**Le coffre du serveur ne se synchronise pas avec ton ordi :**
- Ne passe pas par Git. La méthode = **Obsidian Sync en mode headless** sur le serveur (section dédiée plus haut).
- Vérifie que ton abonnement **Obsidian Sync** est actif et que le serveur pointe sur le **même remote vault** que ton ordi.
- Si l'IA insiste pour utiliser Git, redis-lui explicitement : *« Obsidian Sync headless, pas Git. »*

---

## Checklist

---

## Prochaines étapes

Ton serveur est prêt et sécurisé. Dans [[semaine-3-ia-opencode|la prochaine leçon]], on installe ton IA sur ce serveur pour pouvoir lui parler depuis Telegram ou depuis l'interface web `opencode.ton-domaine.com`.