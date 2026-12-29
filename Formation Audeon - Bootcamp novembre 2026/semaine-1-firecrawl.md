## Configurer Firecrawl

Firecrawl donne à ton IA la capacité de **lire le web**. Sans lui, ton IA est aveugle à tout ce qui se passe en ligne. Avec lui, elle peut scraper des pages, faire des recherches, extraire du contenu automatiquement.

---

## Étape 1 : Créer un compte et obtenir ta clé API

![Page d'accueil de Firecrawl, l'API web pour l'IA](/images/ia-mars-2026/firecrawl-homepage.png)

1. Va sur [firecrawl.link/eliott-meunier](https://firecrawl.link/eliott-meunier) (mon lien : **-10%** sur ton abonnement)
2. Clique sur **Get Started**
3. Crée un compte
4. Va dans **API Keys** et génère une clé
5. Copie la clé (format : `fc-xxxxx`)

**Coût :** Le plan gratuit (500 pages) suffit largement pour commencer. Si tu passes en payant plus tard, le lien ci-dessus te garde le **-10%**.

---

## Étape 2 : Installer le MCP avec `connect-tool`

C'est ton **premier MCP**, et on utilise pour lui la même méthode que pour tous les autres du bootcamp (Playwright, Beeper, Microsoft 365...) : le skill `connect-tool` fourni dans ton vault.

Dans OpenCode V2, tape `@connect-tool`, sélectionne le skill, ajoute « Firecrawl », puis envoie. Pour Claude Code, suis sa procédure de lancement.

Le skill te demande ta clé API (`fc-xxxxx`), détecte tes outils installés (OpenCode, Claude Code, Claude Desktop), patche la config tout seul et vérifie que tout est en place. Tu n'as rien à éditer à la main.

> **Si `connect-tool` n'est pas dispo chez toi**, demande-le directement à OpenCode :
> ```
> J'aimerais que tu installes le MCP Firecrawl pour pouvoir scraper et
> rechercher sur le web. Voici ma clé API : fc-xxxxx
> ```
> Il configure le MCP et patche sa propre config, tu n'as rien à faire manuellement.

---

## Étape 3 : Utiliser

Maintenant tu peux demander directement à ton IA :

```
Scrape la page https://exemple.com et résume le contenu
```

```
Recherche sur le web les dernières tendances en IA et fais-moi une synthèse
```

```
Extrais toute la documentation de ce site et crée des notes dans mon vault
```

L'IA choisira automatiquement d'utiliser Firecrawl quand ta demande concerne le web.

---

## Les 3 modes de Firecrawl

  
    Scrape
    Extraire le contenu d'une page précise. Le plus courant.
  
  
    Search
    Rechercher sur le web et obtenir les résultats pertinents.
  
  
    Crawl
    Parcourir un site entier et extraire toutes les pages.
  

---

## Cas d'usage concrets

### Veille automatisée

```
Recherche les 5 derniers articles sur [mon domaine].
Résume chaque article en 3 bullet points.
Crée une note de veille dans mon vault.
```

### Extraire une documentation

```
Crawle la documentation de [outil] sur https://docs.exemple.com
Crée des notes atomiques pour chaque concept important.
```

### Analyser un concurrent

```
Scrape la page pricing de [concurrent].
Compare avec notre offre.
Liste les différences clés.
```

---