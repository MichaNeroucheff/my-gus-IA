> **Leçon Track B (avec serveur).** Cette leçon suppose que tu as choisi la track serveur. Si tu n'as pas encore tranché, commence par [[semaine-3-besoin-serveur|As-tu besoin d'un serveur ?]]

## Alternative plus technique : Dokploy

Cette leçon est **facultative**. Elle s'adresse à ceux qui veulent une solution **100% gratuite et open source** pour gérer leur serveur, et qui n'ont pas peur de la technique.

Si Cloudron te convient, tu n'as pas besoin de lire cette leçon. Continue avec les automatisations.

---

## C'est quoi Dokploy ?

**Dokploy** est une plateforme de déploiement open source et auto-hébergée. Comme Cloudron, c'est un panneau de contrôle pour ton serveur — mais avec une philosophie différente.

![Dokploy — panneau de contrôle open source pour déployer des applications](/images/ia-mars-2026/dokploy-dashboard.png)

En une ligne de commande, tu l'installes sur ton VPS :

```bash
curl -sSL https://dokploy.com/install.sh | sh
```

Et tu obtiens un dashboard web pour gérer tes applications, bases de données, et domaines.

---

## Cloudron vs Dokploy

  
    Cloudron
    
      
        +
        App Store avec 130+ apps préconfigurées
      
      
        +
        Mises à jour automatiques de toutes les apps
      
      
        +
        Backups automatiques intégrés
      
      
        +
        SSL automatique via Cloudflare
      
      
        +
        Très simple — install en 1 clic
      
      
        -
        Gratuit limité à 2 apps, puis 15€/mois
      
      
        -
        Moins flexible pour les apps custom
      
      
        -
        Code source propriétaire
      
    
  

  
    Dokploy
    
      
        +
        100% gratuit et open source (32k+ stars GitHub)
      
      
        +
        Pas de limite sur le nombre d'apps
      
      
        +
        Docker Compose natif — déploie n'importe quoi
      
      
        +
        Templates pour Supabase, Cal.com, PocketBase, etc.
      
      
        +
        Multi-serveur et Docker Swarm
      
      
        -
        Plus technique à configurer
      
      
        -
        Mises à jour des apps à gérer soi-même
      
      
        -
        SSL à configurer via Traefik (pas automatique)
      
    
  

### En résumé

| Critère | Cloudron | Dokploy |
|---------|----------|---------|
| **Prix** | Gratuit (2 apps) puis 15€/mois | Gratuit, illimité |
| **Facilité** | Très simple | Plus technique |
| **Mises à jour** | Automatiques | Manuelles |
| **Flexibilité** | App Store limité | Docker Compose natif |
| **Open source** | Non | Oui |
| **Multi-serveur** | Non | Oui |
| **Idéal pour** | Débutants, non-techniques | Développeurs, utilisateurs avancés |

---

## Installer Dokploy à la place de Cloudron

Si tu veux utiliser Dokploy au lieu de Cloudron, voici la procédure. **Attention :** les deux ne doivent **pas** cohabiter sur le même serveur. C'est l'un ou l'autre.

### Prérequis

Les mêmes que pour Cloudron :
- Un VPS Ubuntu 24.04 (Hetzner ou Hostinger)
- Un nom de domaine

### Installation

Copie ce prompt dans ton IA (Claude Code ou OpenCode) :

```
Tu vas installer Dokploy sur mon serveur distant. Voici les informations :

- IP du serveur : [TON_IP]
- Port SSH : 2222 (si tu as déjà sécurisé le SSH, sinon port 22)
- Mon domaine : [TON_DOMAINE.COM]

Connecte-toi au serveur en SSH et fais les étapes suivantes :

1. INSTALLER DOKPLOY
   - curl -sSL https://dokploy.com/install.sh | sh
   - Attends que l'installation se termine (2-3 minutes)
   - Note le port du dashboard (par défaut : 3000)

2. CONFIGURER LE DOMAINE
   - Créer un enregistrement DNS A pour mon domaine pointant vers l'IP du serveur
   - Configurer Traefik dans Dokploy pour utiliser mon domaine
   - Activer le SSL (Let's Encrypt) via le dashboard Dokploy

3. INSTALLER N8N
   - Dans le dashboard Dokploy, créer un nouveau projet
   - Utiliser le template Docker Compose pour n8n, ou créer un service avec l'image n8n
   - Configurer le domaine : automate.[DOMAINE]
   - Activer le SSL

4. INSTALLER NOCODB
   - Même chose avec l'image NocoDB
   - Domaine : sheets.[DOMAINE]
   - SSL activé

5. VÉRIFIER
   - Le dashboard Dokploy est accessible
   - n8n fonctionne sur automate.[DOMAINE]
   - NocoDB fonctionne sur sheets.[DOMAINE]
   - Tous les sites ont un certificat SSL valide

Règles :
- Pour la configuration DNS, guide-moi si besoin
- Pour le reste, fais tout en SSH
- À la fin, fais-moi un récap
```

---

## Après l'installation

Le fonctionnement est le même qu'avec Cloudron pour la suite du programme. Les leçons sur OpenCode, Claude Code, le bot Telegram, les automatisations — tout reste identique. Seul le panneau de contrôle change.

**Les leçons suivantes fonctionnent avec Dokploy :**
- Installer OpenCode ou Claude Code sur ton serveur
- Tâches automatiques (crons)
- Configurer le MCP n8n
- Créer tes automatisations
- Accès mobile

**Ce qui change :**
- L'étape "reverse proxy Cloudron" pour l'interface web OpenCode → utilise Traefik à la place (Dokploy le gère)
- La gestion des domaines se fait dans Dokploy au lieu de Cloudron
- Les mises à jour de n8n et NocoDB sont à faire manuellement (changer la version de l'image Docker)

---

## Ressources

- **Site officiel :** [dokploy.com](https://dokploy.com)
- **Documentation :** [docs.dokploy.com](https://docs.dokploy.com)
- **GitHub :** [github.com/dokploy/dokploy](https://github.com/dokploy/dokploy) (32k+ stars)
- **Discord communautaire :** [discord.gg/2tBnJ3jDJc](https://discord.gg/2tBnJ3jDJc)

---

## Checklist