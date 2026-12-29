## Créer des applications avec l'IA (Claude Code / OpenCode)

> **Note :** Cette leçon présente Claude Code, l'outil de développement d'Anthropic. Les mêmes principes s'appliquent avec OpenCode.

Tu n'as pas besoin de savoir coder pour créer des applications. Les outils de développement IA comme Claude Code et OpenCode changent complètement la donne.

Cette leçon bonus explore comment aller au-delà de la gestion de notes — vers la création d'outils, de sites web, d'applications.

![Documentation officielle de Claude Code — l'outil de développement agentique d'Anthropic](/images/ia-mars-2026/claude-code-docs.png)

---

## Vidéo 1 : Guide Claude Code pour non-développeurs

  
[Vidéo : Guide Claude Code pour non-développeurs](https://www.youtube-nocookie.com/embed/U8F50w4GTq8)

### L'adoption par les non-techniques

Chez Anthropic même, les équipes marketing, juridique et design utilisent Claude Code pour :
- Automatiser leurs propres workflows
- Prototyper des outils internes
- Générer du contenu

Trois commandes suffisent pour démarrer : `opencode`, `/init`, et tes commandes métier personnalisées.

### Le terminal n'est qu'une interface texte

Le terminal fait peur pour rien. C'est juste une fenêtre où tu tapes du texte et où l'IA te répond. Pas besoin d'écrire du code — tu décris ce que tu veux en français.

### Ce qui change tout

- **Interaction naturelle** — Tu parles à ton IA comme à un collègue développeur
- **Itération rapide** — "Ajoute X", "Change Y", "Corrige Z"
- **Contexte persistant** — L'IA se souvient de ton projet grâce au fichier AGENTS.md (ou CLAUDE.md)
- **Création end-to-end** — De l'idée à l'application fonctionnelle

---

## Vidéo 2 : Stack IA optimisée (Interview Martin Donadieu)

  
[Vidéo : Stack IA optimisée - Martin Donadieu](https://www.youtube-nocookie.com/embed/IReA5B7wvUw)

Martin Donadieu est développeur solo derrière Capgo (solution de live updates pour apps mobiles). Il partage comment il utilise Claude Code pour être aussi productif qu'une équipe entière.

### Git Worktrees : Le game-changer

Un **worktree** permet de travailler sur plusieurs branches Git en parallèle, chacune dans son propre dossier.

**Sans worktrees :**
```
mon-projet/
└── (une seule branche à la fois)
```

**Avec worktrees :**
```
mon-projet/           # branche main
mon-projet-feature-a/ # branche feature-a
mon-projet-bugfix/    # branche bugfix
```

### Pourquoi c'est puissant avec Claude Code

Tu peux lancer **plusieurs sessions IA en parallèle** :
- Une qui travaille sur la feature A
- Une qui corrige un bug
- Une qui refactorise du code

Chaque session a son propre contexte isolé. Pas d'interférence.

### Commandes pratiques

```bash
# Créer un worktree pour une feature
git worktree add ../mon-projet-feature-x feature-x

# Lister les worktrees existants
git worktree list

# Supprimer un worktree terminé
git worktree remove ../mon-projet-feature-x
```

### Le workflow de Martin

  
    1. Décomposer
    Chaque ticket/feature est bien défini à l'avance
  
  ↓
  
    2. Isoler
    Un worktree Git par feature — contextes séparés
  
  ↓
  
    
      IA A
      Feature X
    
    
      IA B
      Bugfix
    
    
      IA C
      Refacto
    
  
  3. Déléguer — Sessions IA en parallèle
  ↓
  
    4. Review & Merge
    Martin révise chaque branche et merge dans main
  

Résultat : il peut traiter plusieurs features en parallèle au lieu d'une seule.

---

## Concepts clés pour le développement avec l'IA

### 1. Le fichier AGENTS.md (ou CLAUDE.md)

C'est le contexte que l'IA lit en premier. Plus il est précis, meilleur sera le code généré.

**Structure recommandée pour un projet dev :**

```markdown
# Mon Projet

## Stack
- Framework : Next.js 14
- Base de données : PocketBase
- Style : Tailwind CSS

## Architecture
- `/app` — Pages et routes
- `/components` — Composants réutilisables
- `/lib` — Utilitaires et config

## Conventions
- Nommage des composants : PascalCase
- Nommage des fichiers : kebab-case
- Tests : Vitest

## Commandes
- `npm run dev` — Lancer en local
- `npm run build` — Build production
- `npm test` — Lancer les tests
```

### 2. Les commandes slash personnalisées

Crée des commandes pour tes tâches répétitives :

```
.opencode/commands/       # (ou .claude/commands/ dans Claude Code)
├── new-component.md    # Créer un nouveau composant
├── add-feature.md      # Ajouter une feature
└── fix-bug.md          # Corriger un bug
```

**Exemple `/new-component.md` :**

```markdown
Crée un nouveau composant React dans `/components/`.

Structure :
1. Fichier TypeScript avec props typées
2. Style avec Tailwind
3. Export nommé

Le composant doit être :
- Accessible (aria labels)
- Responsive (mobile-first)
- Réutilisable (props flexibles)
```

### 3. VS Code + Extension Claude

L'extension Claude pour VS Code permet d'utiliser Claude directement dans l'éditeur :
- Sélectionne du code → "Explique ce code"
- Sélectionne du code → "Refactorise"
- Ouvre le chat dans le panneau latéral

Complémentaire au terminal Claude Code :
- **Terminal** — Pour les tâches lourdes, création de fichiers, modifications multiples
- **Extension** — Pour les modifications rapides, explications ponctuelles

---

## Workflow pour non-développeurs

  
    Étape 1
    Définir le projet clairement (quoi, pour qui, features)
  
  ↓
  
    Étape 2
    Commencer minimal — une page, une feature
  
  ↓
  
    Étape 3
    Itérer feature par feature avec l'IA
  
  ↓
  
    Étape 4
    Demander des explications pour comprendre
  
  ↓
  
    Étape 5
    Tester, corriger, répéter
  

### Étape 1 : Définis ton projet clairement

Avant de lancer ton IA :
- **Quoi** — Qu'est-ce que tu veux créer exactement ?
- **Pour qui** — Qui va l'utiliser ?
- **Fonctionnalités** — Liste les 3-5 features essentielles

### Étape 2 : Commence minimal

```
> Crée-moi une page web simple qui affiche [X].
> Utilise HTML et CSS basiques, pas de framework.
```

Ne demande pas une app complète d'un coup. Un écran, une feature.

### Étape 3 : Itère feature par feature

```
> Ajoute un bouton qui fait [Y]
> Maintenant ajoute un formulaire pour [Z]
> Change la couleur du header en bleu
```

### Étape 4 : Demande des explications

```
> Explique-moi ce que tu viens de créer
> Pourquoi as-tu utilisé [cette approche] ?
> Qu'est-ce que ce fichier fait ?
```

Comprendre (même vaguement) ce que fait le code t'aide à mieux itérer.

### Étape 5 : Teste et corrige

```
> Ça ne marche pas, voici l'erreur : [copie l'erreur]
> Le bouton ne fait rien quand je clique
> La page est cassée sur mobile
```

---

## Projets pour pratiquer

**Niveau 1 — Scripts utilitaires**
- Un script qui renomme des fichiers selon un pattern
- Un script qui organise les téléchargements par type
- Un script qui génère des résumés de fichiers markdown

**Niveau 2 — Pages web statiques**
- Une page portfolio personnelle
- Une landing page pour un projet
- Un CV interactif

**Niveau 3 — Applications avec données**
- Un tableau de bord personnel (tracking d'habitudes, finances)
- Un outil de prise de notes simplifié
- Un générateur de factures

**Niveau 4 — Intégrations et automatisations**
- Un bot Telegram personnalisé (au-delà de ce qu'on a vu)
- Une API qui connecte deux services
- Un dashboard qui agrège plusieurs sources

---

## Ressources complémentaires

- [Documentation officielle Claude Code](https://docs.claude.com/en/docs/claude-code)
- [Best practices Anthropic](https://www.anthropic.com/engineering/claude-code-best-practices)
- [Guide Git Worktrees](https://git-scm.com/docs/git-worktree)
- [Extension Claude pour VS Code](https://marketplace.visualstudio.com/items?itemName=anthropic.claude)

---

## Checklist