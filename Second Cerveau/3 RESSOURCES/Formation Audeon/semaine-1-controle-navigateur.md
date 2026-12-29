## Contrôler un navigateur avec ton IA

  Nouveau · novembre 2026
  Ton interface a déjà un navigateur
  Codex, Claude Code et OpenCode ont maintenant leur **navigateur intégré** : ton IA peut naviguer, cliquer, remplir des formulaires et faire des captures, sans rien installer. Pour la plupart des usages, tu n'as donc plus besoin de Playwright : commence par le navigateur de ton interface.
  La suite de cette leçon reste utile si ton interface n'a pas de navigateur intégré, ou pour des automatisations plus poussées : sessions longues, scripts, pages avec login pilotées en ligne de commande.

Playwright donne à ton IA un **vrai navigateur web**. Contrairement à Firecrawl qui lit le HTML d'une page, Playwright peut naviguer, cliquer, remplir des formulaires, se connecter avec ton login, prendre des screenshots — exactement comme toi devant ton écran.

La **CLI officielle Playwright** est le **standard de fait** pour le contrôle navigateur par les agents de code en 2026 : maintenue par Microsoft (qui maintient aussi Playwright depuis des années), locale, sécurisée, et elle « voit » les pages via l'arbre d'accessibilité plutôt que via screenshots — ce qui est beaucoup plus économe en tokens (3 à 4x moins cher qu'une approche screenshot-only).

---

## Pourquoi en plus de Firecrawl ?

Firecrawl est excellent pour **lire** des pages publiques. Mais certains usages nécessitent un vrai navigateur :

- **Pages avec login** — Firecrawl ne peut pas se connecter à ton compte
- **Applications web dynamiques** — Certaines apps chargent tout en JavaScript après login
- **Workflows multi-étapes** — Cliquer, remplir, valider, télécharger
- **Screenshots** — Capturer visuellement une page (utile pour de la veille concurrentielle)
- **Tester un site qu'on est en train de développer** — Naviguer dedans, signaler des bugs

**En pratique :** installe les deux. L'IA choisit automatiquement le bon outil selon ta demande.

  
    Firecrawl
    
      ✓ Lire le contenu d'une page
      ✓ Rechercher sur le web
      ✓ Extraire des données structurées
      ✓ Crawler un site entier
    
    Rapide, orienté lecture/extraction
  
  
    Playwright (CLI)
    
      ✓ Naviguer comme un humain
      ✓ Se connecter avec login
      ✓ Cliquer, remplir des formulaires
      ✓ Screenshots + accessibility tree
    
    Interactif, orienté actions
  

---

## Installation (CLI officielle Playwright)

Le plus simple : deux commandes dans ton terminal.

```bash
npm install -g @playwright/cli@latest
playwright-cli install --skills
```

La première installe la CLI officielle de Playwright (`@playwright/cli`, Microsoft). La seconde installe dans ton workspace les fiches qui apprennent à ton IA à s'en servir. C'est tout : pas de configuration, pas de clé API, et surtout pas de schémas d'outils chargés dans le contexte à chaque session. Ton IA lit `playwright-cli --help` quand elle en a besoin, comme elle lirait `gog -h`.

Microsoft publie aussi un MCP Playwright (`@playwright/mcp`). Il garde un intérêt pour les automatisations exploratoires très longues où l'IA a besoin d'un état de navigateur riche en continu. Pour tout le reste, la CLI suit la même logique que gog ou gh : à capacités égales, elle coûte moins de contexte et répond plus vite. C'est la doctrine de la leçon [[semaine-1-installer-outils-ia|Connecter ses outils IA]] : à capacités égales, préfère la CLI au MCP.

**Si tu as déjà installé le MCP Playwright avec `/connect-tool`**, rien ne casse : les deux peuvent coexister. Lance `/connect-tool playwright` et le skill détecte désormais la CLI et te recommandera la bascule.

**Coût :** Gratuit. Open-source, tourne 100 % en local sur ta machine.

---

## Tester

Demande à ton IA :

```
Ouvre le site https://example.com dans le navigateur,
prends un screenshot, et décris-moi ce que tu vois.
```

Tu peux aussi tester des interactions plus avancées :

```
Va sur https://news.ycombinator.com, lis les 5 premiers titres,
et résume-les.
```

Sur ton tout premier lancement, Playwright va télécharger les binaires du navigateur (~150 Mo) en arrière-plan. C'est normal et ça ne se reproduira plus.

---

## Cas d'usage concrets

### Extraire des données d'une app avec login

```
Connecte-toi à mon compte [service] avec l'email xxx et le mot de passe xxx
(que tu peux récupérer via `bw get password "service"`).
Va dans la section "Rapports".
Télécharge le rapport du mois dernier et range-le dans 0 INBOX/.
```

> **Astuce sécurité :** plutôt que de coller tes credentials, branche le CLI Bitwarden (cf. la leçon [[semaine-1-securite|Zoom sur la sécurité]]). L'IA récupère le mot de passe à la volée, sans qu'il transite dans ton prompt.

### Documenter un process visuel

```
Ouvre [url de mon app].
Prends un screenshot de chaque étape du process d'inscription.
Crée une note dans mon vault avec les screenshots et un descriptif.
```

### Veille visuelle / concurrentielle

```
Ouvre la page d'accueil de [concurrent].
Prends un screenshot et range-le dans 3 RESSOURCES/Veille/.
Compare avec le dernier screenshot que tu as de ce site.
Dis-moi ce qui a changé.
```

### Tester un site qu'on développe

```
Le site que je suis en train de coder tourne sur http://localhost:3000.
Va dessus, navigue dans le menu principal, signale-moi tout ce qui
semble cassé ou bizarre visuellement.
```

---

## Alternatives à connaître

La CLI Playwright couvre 95 % des cas. Si tu as un besoin spécifique :

  
    Browserbase MCP
    Cloud hosted (pas besoin d'install locale), stealth mode, proxies, session persistante. Payant. Utile si tu veux exécuter du scraping depuis ton serveur sans installer Chromium dessus.
  
  
    Chrome DevTools MCP
    Pour debug / performance audits / inspection réseau d'un site existant. Pas du tout pour piloter un navigateur — c'est l'inverse, ça inspecte l'état.
  
  
    Stagehand
    Surcouche au-dessus de Playwright avec des instructions en langage naturel. Intéressant pour des automations longues et stables où tu veux mixer scripting et IA.
  
  
    mcp-chrome
    Se connecte à TON Chrome déjà ouvert (avec tes sessions et cookies). Pratique pour bosser sur des apps SSO/2FA où relogin à chaque session est lourd.
  

> **Migré depuis l'ancien Browser MCP ?** L'ancien projet `browser-mcp` (basé sur Puppeteer) est moins maintenu et plus coûteux en tokens. Bascule sur `@playwright/cli` — l'installation prend 30 secondes : `npm install -g @playwright/cli@latest`.

---

## Sécurité

Playwright tourne **en local sur ta machine**. Tes identifiants ne sont pas envoyés à un serveur tiers. Par défaut, la session est headless (sans fenêtre visible) et vit en mémoire : ajoute `--headed` à `playwright-cli open` pour suivre ce que fait l'IA en temps réel, et `--persistent` pour conserver le profil (connexions, cookies) d'une session à l'autre.

Pour les workflows sensibles, combine avec Bitwarden CLI (cf. [[semaine-1-securite|Zoom sur la sécurité]]) : l'IA pioche les credentials au moment d'exécuter, jamais en clair dans ton prompt.

---