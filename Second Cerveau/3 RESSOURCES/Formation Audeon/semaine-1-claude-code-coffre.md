> **Cette leçon s'adresse aux utilisateurs de Claude Code.** OpenCode Desktop reste la stack recommandée par défaut dans ce bootcamp. Mais si tu as un abonnement Claude Pro, Max, Team ou Enterprise et que tu veux travailler dans Claude Code, tu peux aujourd'hui le faire depuis plusieurs interfaces : Claude Desktop, VS Code ou le terminal.
>
> **Tu veux utiliser ton abonnement Claude tout en restant dans OpenCode ?** La voie **Claude Agent** est détaillée dans la leçon [[semaine-1-opencode|Utiliser OpenCode]], avec ses prérequis et ses limites de version. La suite de cette leçon concerne Claude Code utilisé directement dans ses propres interfaces.

## Claude Code existe sur plusieurs interfaces

Avant, la distinction était simple : Claude Desktop servait surtout à discuter, Claude Code servait à travailler dans les fichiers.

Aujourd'hui, c'est plus nuancé. Anthropic a intégré Claude Code dans plusieurs interfaces : le terminal, VS Code, le web et l'app Claude Desktop.

Le principe reste le même : **Claude Code est l'agent qui lit ton dossier, comprend ton contexte et peut modifier tes fichiers**. Ce qui change, c'est l'endroit depuis lequel tu l'utilises.

  
    Claude Desktop - Chat et Cowork
    
      → Discussion générale et tâches déléguées
      → Réfléchir, reformuler, brainstormer
      → Pas fait pour travailler directement dans ton coffre
    
  
  
    Claude Desktop - Code
    
      → Claude Code en interface graphique
      → Session Local sur ton Workspace, il voit tes fichiers
      → Bon choix si tu veux éviter le terminal
    
  
  
    Claude Code CLI
    
      → Même agent, lancé depuis le terminal
      → Place-toi dans ton Workspace, tape claude
      → Bon choix si tu es à l'aise avec les commandes
    
  

Le piège, c'est le mot "Desktop".

Dans l'app Claude Desktop, la position `Chat et Cowork` reste de la conversation et de la délégation de tâches. Pour travailler dans ton coffre, il faut passer dans la position `Code` du sélecteur, choisir l'environnement `Local`, puis sélectionner ton dossier `WORKSPACE`.

Dans le contexte du bootcamp, tu as donc trois repères simples :

- **OpenCode Desktop** reste la voie recommandée par défaut dans le parcours.
- **Claude Desktop, position Code** est une alternative valable si tu veux utiliser ton abonnement Claude et rester dans une interface graphique.
- **Claude Code CLI** reste utile si tu es à l'aise avec le terminal, les scripts et les commandes.

### Quelle interface pour ton coffre ?

| | À quoi ça sert | Bon choix pour le coffre ? |
|---|---|---|
| Claude Desktop - `Chat et Cowork` | Discuter, réfléchir, reformuler, brainstormer, déléguer des tâches | Non, pas pour opérer directement ton coffre |
| Claude Desktop - `Code` | Utiliser Claude Code dans une interface graphique | Oui, si tu ouvres une session `Local` sur ton `WORKSPACE` |
| Claude Code CLI | Utiliser Claude Code depuis le terminal | Oui, si tu lances `claude` depuis ton `WORKSPACE` |

L'essentiel : **ton coffre ne dépend pas de l'interface**. Ton système repose sur tes fichiers Markdown, tes dossiers, tes process et tes skills. OpenCode, Claude Code Desktop ou Claude Code CLI sont des portes d'entrée différentes vers ce même système.

Attention en revanche : la configuration des MCP et des skills dépend de l'interface utilisée. Le détail est dans les sections qui suivent.

---

## Ouvrir Claude Code Desktop dans ton coffre

Si tu veux éviter le terminal, tu peux passer par l'app Claude Desktop.

1. Ouvre Claude Desktop.
2. Dans le sélecteur en haut à gauche, à droite de "Claude", choisis la position `Code` (l'autre position regroupe `Chat` et `Cowork`).
3. Choisis l'environnement `Local` (pas `Cloud`, pas `Contrôle à distance`).
4. Clique sur `Aucun dossier`, puis sur `Ouvrir un dossier`.
5. Sélectionne ton dossier `WORKSPACE`, pas seulement le dossier `Second Cerveau`.

Selon la version de l'app, les libellés varient légèrement (la doc Anthropic documente elle-même des changements de nommage entre versions). Si un écran diffère, cherche la fonction équivalente plutôt que le mot exact.

Pourquoi le dossier `WORKSPACE` ? Parce que ton système IA ne se limite pas à ton coffre Obsidian. Il peut aussi contenir des projets, des sites, des scripts, des automatisations ou des dossiers clients à côté de ton Second Cerveau.

En ouvrant Claude Code à la racine du Workspace, tu lui donnes la bonne carte du territoire.

À partir de là, Claude Code peut lire les fichiers du dossier, proposer des modifications, écrire dans ton coffre et exécuter certaines commandes selon le mode de permission choisi.

Au début, reste en mode prudent : `Manuel` ou `Plan`. Tu gardes la main, tu lis les changements proposés, puis tu acceptes seulement ce qui te convient.

---

## Ouvrir Claude Code CLI dans ton coffre

Si Claude Code n'est pas encore installé, suis la [page d'installation officielle d'Anthropic](https://docs.claude.com/en/docs/claude-code/setup) (méthodes natives recommandées : Homebrew sur macOS, WinGet sur Windows, apt/dnf/apk sur Linux). Une fois installé, pour l'utiliser dans ton système :

```bash
# Va dans ton Workspace racine
cd ~/Documents/WORKSPACE

# Lance Claude Code
claude
```

Claude Code démarre, lit l'`AGENTS.md` ou `CLAUDE.md` à la racine, remonte les parents s'il y en a, et a accès à tous les fichiers du dossier (Second Cerveau + autres projets).

> **Astuce :** crée un alias dans ton `.zshrc` ou `.bashrc` :
> ```bash
> alias cco="cd ~/Documents/WORKSPACE && claude"
> ```
> Tu tapes `cco` n'importe où, tu atterris dans ton coffre avec Claude Code lancé.

---

## Où sont rangés les MCP au niveau user

> **Ces réglages concernent Claude Code utilisé directement.** Avec **Claude Agent dans OpenCode**, conserve tes outils, permissions, skills et MCP configurés dans OpenCode. Les réglages Claude Code, ses fichiers `CLAUDE.md`, ses hooks, ses serveurs MCP, ses skills et sa mémoire ne sont pas chargés par cette intégration. Les manipulations ci-dessous servent si tu veux aussi utiliser Claude Code seul. Voir la [documentation Claude Agent](https://opencode.ai/v2/docs/claude-agent).

Pour qu'un MCP soit dispo dans **toutes tes sessions** (peu importe le dossier où tu lances Claude Code), tu dois le configurer au **scope user** (ce que les anciennes versions appelaient « global »).

### Pour Claude Code (CLI terminal)

Deux options :

**Option 1 : la commande `claude mcp add` (la plus simple)**

```bash
claude mcp add --scope user firecrawl npx -y firecrawl-mcp
claude mcp add --scope user playwright npx -y @playwright/mcp@latest
```

Ces MCP sont disponibles partout, dans n'importe quel dossier où tu lances `claude`.

**Option 2 : éditer le fichier de config user**

Le fichier de config global de Claude Code CLI est `~/.claude.json` (dans ton home, le même pour toutes tes sessions). Il contient ton OAuth, tes MCP au **scope user** (dispos partout) **et** au **scope local** (privés à un projet précis, indexés par chemin), plus l'état de chaque projet. Tu peux y ajouter une section MCP à la main, mais la commande `claude mcp add` est plus propre : elle écrit au bon scope, fait des backups automatiques, et garde les 5 derniers backups.

> **Attention** : `~/.claude.json` ≠ `~/.claude/`. Le **fichier** `.json` héberge la config MCP et l'état. Le **dossier** `.claude/` (sans extension) héberge tes skills, agents et commandes user-level (cf. section suivante).

### Pour Claude Desktop (app GUI)

Pas de commande dédiée. Tu édites directement le fichier JSON :

- **macOS** : `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows** : `%APPDATA%\Claude\claude_desktop_config.json`

Format :

```json
{
  "mcpServers": {
    "firecrawl": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp"],
      "env": {
        "FIRECRAWL_API_KEY": "fc_xxxxx"
      }
    },
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

> **Important :** après avoir édité ce fichier, **quitte complètement Claude Desktop** (Cmd+Q sur macOS, pas juste fermer la fenêtre) et relance. L'app ne recharge pas la config à chaud.
>
> Pour debug : les logs sont dans `~/Library/Logs/Claude/`. Le fichier `mcp.log` donne les connexions, et `mcp-server-.log` donne les erreurs spécifiques à chaque serveur.

### Différence clé à retenir

| | Claude Code (CLI) | Claude Desktop (app) |
|---|---|---|
| Config MCP user | `~/.claude.json` ou `claude mcp add --scope user` | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Config MCP projet | `.mcp.json` à la racine du projet | Pas de scope projet, tout est global |
| Skills | `~/.claude/skills/` (user) ou `.claude/skills/` (projet) | Lus depuis `~/.claude/skills/` également |
| Rechargement config | À chaque `claude` (auto) | Restart complet de l'app obligatoire |

---

## Skills dans Claude Code : pas de `skills.paths` déclaratif

Si tu utilises **Claude Agent dans OpenCode**, garde les skills configurés dans OpenCode : tu n'as pas besoin de créer les liens `.claude/skills` décrits ci-dessous pour cette intégration.

C'est **la grosse différence** avec OpenCode. Dans OpenCode, tu listes des dossiers de skills dans `opencode.json` :

```json
{
  "skills": {
    "paths": [
      "./Second Cerveau/4 TOOLS/skills",
      "./skills-equipe"
    ]
  }
}
```

Et OpenCode charge tous les skills des chemins listés. **Claude Code ne supporte pas ça.** Il lit les skills **uniquement** dans deux endroits :

- **`~/.claude/skills/`** : skills **user / globaux** (perso, dispos dans toutes tes sessions, peu importe le dossier où tu lances `claude`)
- **`.claude/skills/`** : skills **projet** (à la racine du dossier où tu lances `claude`, non visibles ailleurs)

Deux détails utiles :

- **Hot reload** : ajouter, éditer ou supprimer un skill prend effet dans la session courante, pas besoin de redémarrer Claude Code.
- **Conflit de nom** : si un skill du même nom existe à plusieurs niveaux, l'ordre de priorité est `enterprise > user > project`.

Si tes skills vivent dans `Second Cerveau/4 TOOLS/skills/` (la convention de ce bootcamp), Claude Code ne les voit pas par défaut.

### La solution : symlink

Tu crées un **symlink** (Mac/Linux) ou **junction** (Windows) entre `.claude/skills` et le dossier réel de tes skills dans le coffre.

**Mac / Linux :**

```bash
# À la racine de ton Workspace (là où tu lances claude)
cd ~/Documents/WORKSPACE

# Crée le dossier .claude s'il n'existe pas
mkdir -p .claude

# Symlink : .claude/skills pointe vers le vrai dossier
# Important : le path source doit être relatif depuis l'emplacement du symlink,
# donc on entre d'abord dans .claude puis on remonte d'un cran.
cd .claude && ln -s "../Second Cerveau/4 TOOLS/skills" skills && cd ..
```

> **Si ta structure de coffre est custom** (par exemple tu as renommé "Second Cerveau" en "REFLECTIA" ou utilisé une arbo différente d'IPCRA) : plutôt que de te battre avec les symlinks, demande à Claude Code de faire une passe sur l'ensemble du dossier pour corriger tous les chemins, et stocke tes skills directement dans `.claude/skills/`. C'est plus simple, ça évite les couches indirectes, et tu économises les tokens consommés par grep + résolution de symlink à chaque session.

**Windows (junction, sans droits admin) :**

```cmd
cd "C:\Users\Toi\Documents\WORKSPACE"
mkdir .claude
mklink /J ".claude\skills" "Second Cerveau\4 TOOLS\skills"
```

Vérifie :

```bash
ls -la .claude/skills/
# Doit afficher le contenu de Second Cerveau/4 TOOLS/skills/
```

À partir de là, Claude Code voit tous tes skills (`/initialisation`, `/import`, `/weekly-review`, `/done`...) comme s'ils étaient nativement dans `.claude/skills/`. Tu tapes `/` dans Claude Code, tu vois la liste complète.

### Variante : skills dispos partout via `~/.claude/skills`

Si tu veux que tes skills coffre soient dispos **dans tous les projets** (pas seulement dans le Workspace), fais le symlink depuis `~/.claude/skills` à la place :

```bash
# Attention : si tu as déjà des skills perso dans ~/.claude/skills, sauvegarde-les avant
ln -s ~/Documents/WORKSPACE/Second\ Cerveau/4\ TOOLS/skills ~/.claude/skills
```

Trade-off : tu n'as plus de dossier user séparé pour des skills uniquement perso. Pour la plupart des cas, le symlink projet (`.claude/skills` dans le Workspace) suffit largement.

---

## Récap : utiliser Claude Code dans ton coffre

  
    Sans terminal
    Claude Desktop, position Code
    
1. Ouvre Claude Desktop
2. Passe dans la position Code du sélecteur en haut à gauche
3. Choisis l'environnement Local
4. Clique sur Aucun dossier, puis Ouvrir un dossier, et sélectionne ton WORKSPACE
5. Démarre en mode Manuel ou Plan

  
  
    Avec le terminal
    Claude Code CLI
    
1. Installe Claude Code (méthode officielle Anthropic)
2. Lance-le depuis le Workspace : cd &#126;/Documents/WORKSPACE &amp;&amp; claude
3. Ajoute tes MCP au bon scope
4. Branche tes skills dans .claude/skills/ ou &#126;/.claude/skills/

  

  Ton Workspace est la source de contexte ; Claude Code est l'agent qui vient travailler dessus.

C'est l'idée centrale du bootcamp : tu ne dépends pas d'une interface "magique". Tu construis un système portable, lisible, dont tu es le détenteur, que plusieurs IA peuvent venir utiliser.

---

## Sources

- [Set up Claude Code (page d'installation officielle)](https://docs.claude.com/en/docs/claude-code/setup)
- [Connect Claude Code to tools via MCP](https://docs.claude.com/en/docs/claude-code/mcp)
- [Extend Claude with skills](https://docs.claude.com/en/docs/claude-code/skills)
- [Claude Code settings](https://docs.claude.com/en/docs/claude-code/settings)
- [Connect to local MCP servers (Claude Desktop)](https://modelcontextprotocol.io/docs/develop/connect-local-servers)