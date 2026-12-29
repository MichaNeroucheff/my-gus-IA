## Connecter ton IA à n8n

Cette semaine, on passe de "je demande à l'IA" à "ça se fait tout seul".

Pour ça, on va connecter ton IA (Claude Code ou OpenCode) à ton n8n via un **MCP** (Model Context Protocol). Une fois connecté, l'IA pourra directement lire, créer et modifier tes workflows n8n.

*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « le client » ou « le team member », transpose à ton système personnel, tout s'applique.*

Track A ou track B, la méthode est identique : n8n cloud fonctionne exactement pareil, seule l'URL de l'API change (celle de ton instance cloud au lieu de `automate.ton-domaine.com`).

---

## C'est quoi un MCP ?

Un MCP, c'est un pont entre ton IA (Claude Code ou OpenCode) et un outil externe.

Sans MCP : tu décris ce que tu veux à l'IA, elle te donne du code, tu le copies dans n8n manuellement.

Avec MCP : tu décris ce que tu veux à l'IA, elle crée directement le workflow dans ton n8n.

  Avant vs Après le MCP
  
    
      Sans MCP
      
        1. Tu décris ton automatisation
        2. L'IA te donne du code
        3. Tu copies dans n8n
        4. Ça ne marche pas
        5. Tu copies l'erreur
        6. Tu recolles le fix...
        Boucle infinie de copier-coller
      
    
    
      Avec MCP
      
        1. Tu décris ton automatisation
        2. L'IA crée dans n8n
        3. L'IA vérifie et corrige
        4. L'IA te dit quoi configurer
        C'est fait.
      
    
  

---

## Comment ça fonctionne

  
    
      Claude Code / OpenCode
      Ton agent IA local
    
    
      ↕
      MCP (Model Context Protocol)
      ↕
    
    
      n8n
      automate.ton-domaine.com
    
  
  L'IA peut lire, créer et modifier tes workflows directement

## Prérequis

Tu as besoin de :
- Ton serveur avec n8n (configuré dans cette même semaine)
- OU un essai gratuit n8n Cloud (puis payant) sur [n8n.io](https://n8n.io), ou n8n auto-hébergé sur ton serveur

![n8n — plateforme d'automatisation de workflows](/images/ia-mars-2026/n8n-homepage.png)

---

## Étape 1 : Récupérer ton API Key n8n

1. Ouvre ton n8n (ex: `https://automate.tondomaine.com`)
2. Clique sur l'icône **engrenage** en bas à gauche (Settings)
3. Va dans **API**
4. Clique sur **Create API Key**
5. Donne un nom (ex: "Mon IA")
6. **Copie la clé immédiatement** — elle ne s'affichera plus

---

## Étape 2 : Installer le MCP

**Si tu utilises OpenCode :** ouvre le fichier `opencode.json` à la racine de ton projet (crée-le s'il n'existe pas) et ajoute la configuration suivante en remplaçant les valeurs :

```json
{
  "mcp": {
    "servers": {
      "n8n": {
        "type": "local",
        "command": ["npx", "-y", "n8n-mcp"],
        "environment": {
          "N8N_API_URL": "https://ton-n8n.com",
          "N8N_API_KEY": "ta-clé-api",
          "MCP_MODE": "stdio",
          "LOG_LEVEL": "error",
          "DISABLE_CONSOLE_OUTPUT": "true"
        }
      }
    }
  }
}
```

**Exemple concret :**

```json
{
  "mcp": {
    "servers": {
      "n8n": {
        "type": "local",
        "command": ["npx", "-y", "n8n-mcp"],
        "environment": {
          "N8N_API_URL": "https://automate.mondomaine.com",
          "N8N_API_KEY": "eyJhbGciOiJIUzI1NiIs...",
          "MCP_MODE": "stdio",
          "LOG_LEVEL": "error",
          "DISABLE_CONSOLE_OUTPUT": "true"
        }
      }
    }
  }
}
```

Sauvegarde le fichier, puis relance OpenCode pour que la configuration soit prise en compte.

> **Si tu utilises Claude Code**, tu peux utiliser la commande CLI à la place :
> ```bash
> claude mcp add n8n \
>   -e N8N_API_URL=https://ton-n8n.com \
>   -e N8N_API_KEY=ta-clé-api \
>   -e MCP_MODE=stdio \
>   -e LOG_LEVEL=error \
>   -e DISABLE_CONSOLE_OUTPUT=true \
>   --scope user \
>   -- npx -y n8n-mcp
> ```

---

## Étape 3 : Vérifier l'installation

Vérifie que ton `opencode.json` contient bien `mcp.servers.n8n`. Puis relance OpenCode : le serveur MCP devrait se connecter automatiquement.

> Si tu utilises Claude Code, tu peux vérifier avec `claude mcp list` dans le terminal.

---

## Étape 4 : Tester

Ouvre ton IA (Claude Code ou OpenCode) dans ton vault et demande :

> "Liste mes workflows n8n"

Si tu vois la liste de tes workflows, c'est bon.

Tu peux aussi tester :

> "Crée-moi un workflow n8n de test qui fait juste un log 'Hello World'"

---

## Dépannage

**Le serveur ne se connecte pas :**
- Vérifie que ton URL n8n est correcte (sans `/api/v1` à la fin)
- Vérifie que ta clé API est valide
- Relance ton IA complètement

**Pour voir le statut des MCP :**

Tape `/mcp` dans ton IA (Claude Code ou OpenCode).

**Pour supprimer et recréer :**

Supprime la section `"n8n"` dans `mcp.servers` de ton `opencode.json`, sauvegarde, puis rajoute-la avec les bonnes valeurs.

> Si tu utilises Claude Code : `claude mcp remove n8n` puis relance la commande `claude mcp add`.

---

## Checklist