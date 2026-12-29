## Connecter ses outils IA

Ton vault est en place, OpenCode est connecté. Cette leçon a deux parties : **comment connecter les outils que tu utilises déjà** à ton système, puis **quels outils propres à l'ère de l'IA** valent le coup d'être ajoutés (le web, ton navigateur, tes réunions, la génération d'images).

  Avant de commencer : de quel matériel as-tu besoin ?
  Pour installer le parcours, utilise un ordinateur Windows, Mac ou Linux. Un usage bureautique et web confortable suffit pour commencer avec des modèles en ligne. Une tablette reste pratique pour consulter et capturer, pas pour l'installation complète. Un VPS est optionnel. Les modèles locaux sont un cas à part : consulte la [[semaine-1-securite|leçon sécurité]] ou contacte le support avant de les installer.

Et première surprise : contrairement à ce que tout internet te répète, **le MCP n'est pas la seule façon de connecter un outil**. Ce n'est souvent même pas la meilleure.

  Nouveau · novembre 2026
  Ton interface a déjà un navigateur
  Codex, Claude Code et OpenCode ont maintenant leur **navigateur intégré** : ton IA peut naviguer, cliquer, remplir des formulaires et faire des captures, sans rien installer. Pour la plupart des usages, tu n'as donc plus besoin de Playwright : commence par le navigateur de ton interface.
  Dans la trousse ci-dessous, le navigateur intégré remplace donc Playwright comme essentiel. Playwright reste en complément, pour les automatisations plus poussées.

---

## Les 4 voies pour connecter un outil

Pour chaque outil, il existe jusqu'à quatre chemins. Le bon réflexe est de choisir le chemin adapté à l'outil, jamais de supposer que « connecter » veut dire « installer le MCP ».

  
    Souvent le meilleur choix
    1. La CLI (Command Line Interface)
    Un outil qui s'utilise dans le terminal. Ton IA y vit déjà : elle sait s'en servir nativement, sans rien charger dans son contexte.
    **Avantages :** souvent plus puissante que le MCP du même service, zéro coût de contexte, réponse instantanée.
**Exemples :** gog (suite Google), Himalaya (emails), gh (GitHub), Obsidian, Readwise Reader.
  

  
    Le standard universel
    2. Le MCP
    Le protocole standard pour brancher un outil à n'importe quelle IA. Idéal quand l'outil expose beaucoup d'opérations structurées.
    **Avantages :** riche, standardisé, marche partout.
**Limites :** charge 20 à 30k tokens de contexte par session, et certains MCP sont plus restreints que la CLI du même service.
  

  
    Le sur-mesure
    3. Clé API + skill
    Pas de MCP, pas de CLI, mais une API ? Un petit skill qui documente les appels (endpoint, auth, opérations courantes) et ton IA appelle l'API directement.
    **Avantages :** flexible, léger, exactement tes usages.
**Pour :** les SaaS simples, les services sans intégration officielle.
  

  
    Le minimal
    4. Endpoint HTTP documenté
    Parfois il suffit de noter une URL et son authentification dans ton Infrastructure.md : ton IA saura l'appeler quand il faut.
    **Pour :** un webhook, un dashboard, une API en lecture seule utilisée une fois de temps en temps.
  

  La doctrine du bootcamp
  À capacités égales, **préfère la CLI au MCP**. Et surtout : c'est le travail de ton IA de chercher la meilleure voie pour chaque outil, jamais le tien. Tu demandes « connecte-moi X », elle recherche, compare les 4 voies, et te recommande la bonne.

---

## Pourquoi la CLI d'abord : ton IA est native du terminal

Quand tu demandes à ton IA d'aller voir dans un dossier, elle lance `ls`. Pour chercher un mot dans tes notes, elle lance `grep`. Pour créer un dossier, `mkdir`. **Le terminal, c'est déjà sa langue maternelle** : toutes les IA sont entraînées dessus avant leur sortie (il existe même un benchmark dédié, le Terminal Bench). C'est exactement pour ça que ton système est si rapide : pas d'appel à un service externe qui renvoie 20 000 tokens en 5 secondes, juste des commandes déterministes à réponse instantanée.

### L'exemple qui dit tout : envoyer un email avec gog

`gog` est une CLI (non officielle, mais excellente) qui donne à ton IA toute la suite Google dans le terminal. Regarde comme c'est économe :

```bash
gog -h            # liste toutes les commandes disponibles
gog send -h       # les paramètres de l'envoi de mail
gog send destinataire@mail.com --subject "Objet" --body "Le message"
```

Une seule ligne, zéro fluff, zéro token chargé en contexte, et l'IA apprend l'outil toute seule avec `-h`. Compare avec les MCP Gmail : la plupart sont **restreints en écriture** (lecture oui, envoi limité ou absent, pour des raisons de sécurité des MCP officiels connectés partout), et chargent leurs descriptions d'outils à chaque session. Même service, deux voies, deux niveaux de puissance : **on cherche, puis on choisit**.

Pour tes emails : **gog** pour la suite Google, **Himalaya** pour tous les autres comptes. Et beaucoup d'outils que tu utilises ont une CLI, officielle ou non, sans que tu le soupçonnes : Obsidian en a une (recherche, édition, rétroliens), Readwise Reader aussi. Si un outil CLI sert dans un de tes process, documente son usage dans la fiche process ; sinon, l'IA apprend avec `-h` au moment voulu.

---

## Le coût caché des MCP

Chaque MCP activé charge ses descriptions d'outils dans le contexte de ton IA **au démarrage de chaque session**, que tu l'utilises ou pas.

  
    « test » sans MCP
    6 000
    tokens d'entrée
  
  
    « test » avec 4 MCP actifs
    47 000
    tokens d'entrée
  

Le même mot envoyé à l'IA, presque 8 fois plus cher, et une fenêtre de contexte déjà à moitié mangée avant ta première vraie question.

Quelques ordres de grandeur réels : le MCP Beeper (tes messages), c'est **2 653 tokens** de descriptions d'outils chargés à chaque session. Le MCP Firecrawl, c'est **16 000 tokens** pour 26 outils, dont plusieurs dont tu n'auras jamais besoin (désactiver son seul outil de feedback fait gagner 1 000 tokens). Et Firecrawl a aussi une CLI, tout aussi puissante, à zéro token. La plupart des interfaces permettent d'ailleurs de désactiver les outils individuellement à l'intérieur d'un MCP.

**Le réflexe :** démarre à zéro MCP actif. Active un MCP quand tu en as besoin, désactive-le après. Dans OpenCode, chaque MCP a son interrupteur dans les paramètres.

---

## C'est quoi un MCP, alors ?

Pour comprendre pourquoi le MCP existe, il faut comprendre le problème qu'il résout. Les services communiquent entre eux par **API** : un protocole spécifique à chaque service, avec ses URLs, ses paramètres, ses règles, et souvent une documentation de 100 000 tokens. Une IA qui appelle une API directement s'y reprend à huit fois avant de trouver la bonne syntaxe.

Le **MCP** (Model Context Protocol), standard ouvert créé par Anthropic, est la réponse : un **petit serveur de traduction** entre ton IA et l'API du service. L'IA dit « j'aimerais envoyer un mail », le MCP traduit en la bonne requête API, avec la bonne convention et la bonne syntaxe.

  
    
      OpenCode
      Ton interface IA
    
    
      
    
    
      MCP (Model Context Protocol)
      Le pont entre l'IA et les outils
    
    
      
    
    
      
        Firecrawl
        Web
      
      
        Playwright
        Navigation
      
      
        fal.ai
        Images + vidéos
      
      
        Fathom
        Réunions
      
      
        QMD
        Recherche vault
      
      
        + d'autres
        n8n, NocoDB...
      
    
  

### Les 3 types de MCP

Un MCP, ça peut tourner à 3 endroits différents. C'est utile à comprendre parce que ça change comment tu l'installes et où vont tes données.

  
    Le plus courant
    1. MCP Local (stdio)
    Un petit programme qui tourne sur **ton ordinateur**. Ton IA le lance via une commande (typiquement `npx`) et lui parle directement. Le standard historique, encore largement majoritaire.
    **Exemples :** Firecrawl, Playwright MCP, MCP filesystem.
**Avantage :** rapide, privé (rien ne sort).
**Limite :** il faut Node.js installé.
  

  
    Le nouveau standard
    2. MCP Remote (HTTP Streamable)
    Un MCP **hébergé chez le service lui-même** (le MCP de Notion tourne sur les serveurs de Notion). Ton IA s'y connecte via une URL (souvent avec OAuth ou un token). Pas d'install locale.
    **Avantage :** zéro install, toujours à jour, et accessible depuis les apps mobiles (les « connecteurs » de Claude ou ChatGPT, ce sont des MCP remote).
**Exemples :** GitHub, Linear, Notion, Stripe.
  

  
    Ancien standard (déprécié)
    3. MCP Remote (SSE)
    Une version plus ancienne du remote, basée sur Server-Sent Events. **Remplacée par HTTP Streamable**, mais encore présente sur certains services qui n'ont pas migré. Si tu vois `/sse` dans une URL MCP, c'est ça.
    **À savoir :** ça marche encore, mais préfère HTTP Streamable quand le service propose les deux. Le SSE va disparaître progressivement.
  

> Tu n'as pas besoin de retenir les détails techniques. Retiens juste : **local** (tourne sur ton ordinateur, indisponible depuis ton téléphone) vs **remote** (URL, zéro install, accessible partout, ce qui se généralise).

  Officiel ne veut pas dire meilleur
  Les MCP officiels, connectables partout, sont souvent bridés par prudence : le MCP Gmail officiel n'envoie pas de mails, le MCP officiel de n8n est très restreint. Les MCP non officiels (ou la CLI) du même service sont souvent bien plus puissants. Parfois, il faut creuser un peu : c'est exactement ce que /connect-tool fait pour toi.

---

## Le skill `connect-tool`

On t'a préparé un skill qui applique toute cette doctrine à ta place.

  Skill fourni dans ton vault
  `connect-tool`
  Dans OpenCode V2, tape `@connect-tool`, sélectionne le skill, puis ajoute ta demande, par exemple « je veux mes e-mails sur Outlook », avant de l'envoyer. Pour Claude Code, suis sa procédure de lancement. Le skill fait passer ton IA par un process complet :
  
- Rechercher sur internet tout ce qui existe pour cet outil (MCP, CLI, API, SDK), en privilégiant la CLI quand elle existe
- Faire un audit de sécurité et te recommander la meilleure voie, avec le pourquoi, puis attendre ton accord
- Rassembler les credentials nécessaires (clé API, token...)
- Installer correctement selon ton environnement (OpenCode, Claude Code, Claude Desktop) sans rien casser
- Documenter dans ton coffre, et vérifier que l'outil répond

  **Tu as une ancienne version du coffre ?** Ce skill s'appelait /connect-mcp dans les versions précédentes du template. Re-télécharge le template depuis la plateforme pour récupérer /connect-tool à jour.
  **Exemples de demandes après sélection :** Firecrawl, mes emails, ou Playwright pour l'automatisation web.

Si tu veux comprendre ce qui se passe sous le capot (l'arbre de décision des 4 voies, le format du `opencode.json`, les différences entre OpenCode et Claude Code), le skill est lisible : `Second Cerveau/4 TOOLS/skills/connect-tool/SKILL.md`.

---

## Les outils qu'on te recommande

Maintenant que tu sais comment on connecte un outil, le mieux est de **parcourir un à un les articles ci-dessous**. On y détaille pour chaque outil : à quoi il sert concrètement, pourquoi on l'a sélectionné parmi les alternatives, la voie de connexion retenue, et la procédure d'installation pas à pas.

Tu n'es pas obligé de tous les installer tout de suite, mais lis-les tous pour avoir une vue d'ensemble de la trousse à outils. Tu sauras quoi activer le jour où tu en as besoin.

### Firecrawl : Accès au web

**Ce que ça fait :** Ton IA peut lire n'importe quelle page web, faire des recherches, extraire du contenu.

**Coût :** Gratuit (1 000 crédits par mois). Largement suffisant pour commencer.

→ Voir le complément **Configurer Firecrawl**

---

### Le navigateur intégré (et Playwright en complément)

**Ce que ça fait :** Ton IA navigue sur le web comme un humain, clique, remplit des formulaires, prend des captures. Codex, Claude Code et OpenCode le font maintenant avec leur navigateur intégré, sans rien installer. Pour des automatisations plus poussées, la CLI officielle Playwright (`@playwright/cli`, Microsoft) reste disponible.

**Coût :** Gratuit (open-source `@playwright/cli`, tourne en local).

→ Voir le complément **Configurer Playwright (contrôle navigateur)**

---

### fal.ai : Génération d'images et de vidéos

**Ce que ça fait :** Donne à ton IA accès à tous les modèles SOTA de génération d'images et de vidéos via un seul MCP officiel. L'IA pioche le bon modèle selon ta demande.

**Coût :** Pay-as-you-go, des fractions de centime par image, de quelques centimes à quelques euros par vidéo. Pas d'abonnement.

→ Voir le complément **Générer des images et des vidéos avec ton IA (fal.ai)**

---

### Fathom + Granola : Transcription de réunions

**Ce que ça fait :** Enregistre et transcrit automatiquement tes réunions. Génère des résumés et action items. Deux outils complémentaires : **Fathom** (un bot qui rejoint Zoom, Meet, Teams, multi-plateforme) ou **Granola** (sans bot, capte l'audio directement sur ton Mac, marche aussi en présentiel).

**Coût :** Plans gratuits pour les deux. Fathom : enregistrements illimités, 5 résumés IA/mois. Granola : 25 réunions/mois sur le plan gratuit.

→ Voir le complément **Configurer Fathom + Granola**

---

### QMD : Recherche sémantique dans ton vault (optionnel)

**Ce que ça fait :** Ton IA peut fouiller dans **toutes** tes notes d'un coup et trouver les passages pertinents, même s'ils n'utilisent pas les mêmes mots.

**Coût :** Gratuit et open-source. Tourne sur Mac M1+, Linux, ou Windows via WSL2.

→ Voir le complément **Vectoriser ton coffre avec QMD**

---

## Par où commencer

**Ordre recommandé :**

  
    1
    
      Firecrawl
      5 min · essentiel
    
  
  
    2
    
      Playwright CLI
      5 min · essentiel
    
  
  
    3
    
      Fathom
      si réunions régulières
    
  
  
    4
    
      fal.ai
      si contenu visuel (images + vidéos)
    
  
  
    5
    
      QMD
      quand vault &gt; 100 notes
    
  

Tu n'es pas obligé de tout installer maintenant. Commence par Firecrawl, et teste le navigateur intégré de ton interface. Ajoute les autres au fil du bootcamp. Et le réflexe reste le même : active au besoin, désactive après.

---