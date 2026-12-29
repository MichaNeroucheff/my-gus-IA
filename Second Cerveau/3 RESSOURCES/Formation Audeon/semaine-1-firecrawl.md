## Configurer Firecrawl

Firecrawl donne à ton IA la capacité de **lire le web**. Sans lui, ton IA est aveugle à tout ce qui se passe en ligne. Avec lui, elle peut scraper des pages, faire des recherches, extraire du contenu automatiquement.

---

## Étape 1 : Créer un compte et obtenir ta clé API

![Page d'accueil de Firecrawl, l'API web pour l'IA](/images/ia-mars-2026/firecrawl-homepage.png)

1. Va sur [Firecrawl](https://www.firecrawl.dev/?via=eliott-meunier) (mon lien : **-10%** sur ton abonnement)
2. Clique sur **Get Started**
3. Crée un compte
4. Va dans **API Keys** et génère une clé
5. Copie la clé (format : `fc-xxxxx`)

**Coût :** Le plan gratuit inclut actuellement 1 000 crédits par mois, largement suffisants pour commencer. Si tu passes en payant plus tard, le lien ci-dessus te garde le **-10%**.

---

## Étape 2 : Installer la CLI Firecrawl

La CLI est le chemin recommandé : ton IA l'utilise depuis le terminal sans charger un MCP dans chaque session.

Dans OpenCode V2, tape `@connect-tool`, sélectionne le skill, ajoute « Firecrawl », puis envoie. Pour Claude Code, suis sa procédure de lancement.

Le skill te demande ta clé API (`fc-xxxxx`), détecte tes outils installés et installe la CLI Firecrawl. Tu n'as rien à éditer à la main.

> **Si `connect-tool` n'est pas dispo chez toi**, demande-le directement à OpenCode :
> ```
> Installe et configure la CLI Firecrawl pour que tu puisses scraper,
> rechercher et crawler le web. Voici ma clé API : fc-xxxxx
> ```
> Il utilise la documentation officielle et vérifie `scrape`, `search` et `crawl`.

> **Le MCP reste une option.** Demande-le explicitement à ton IA si tu préfères cette intégration. Pour le parcours standard, garde la CLI.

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