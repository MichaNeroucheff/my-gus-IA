Tu as sans doute entendu parler des systèmes d'anonymisation pour l'IA : un outil repère les données personnelles dans ce que tu envoies (noms, emails, téléphones, IBAN), les remplace par des étiquettes comme ``, et le modèle ne voit jamais les vraies valeurs.

La question de cette leçon est simple : **est-ce que ça marche, et est-ce que c'est utile ?**

Pour y répondre, on regarde dans l'ordre ce que ce système ne règle pas, comment il fonctionne, ce qu'il impose comme limites, les outils qui existent, et comment le brancher sur OpenCode, seul ou à plusieurs.

---

## Ce que ça ne règle pas : la loi

On commence par le point qui surprend le plus. Masquer les noms avant l'envoi **ne rend pas l'envoi conforme au RGPD**.

Tant qu'une table permet de retrouver les vraies valeurs (et c'est le cas ici, puisque l'outil doit remettre les noms dans la réponse), on ne parle pas d'anonymisation mais de **pseudonymisation**. Pour la loi, des données pseudonymisées restent des données personnelles. Toutes les obligations s'appliquent : le contrat avec le fournisseur, les règles de transfert hors d'Europe, l'information des personnes.

  Deux mots, deux régimes.
  
    
      Pseudonymisation
      Une table garde la correspondance
      `&lt;PERSON_1&gt;` = Claire Martin. On peut revenir en arrière. Les données restent personnelles : le RGPD s'applique en entier.
      Ce que font tous les outils de cette leçon
    
    
      Anonymisation
      Plus aucun retour possible
      Personne, avec aucun moyen raisonnable, ne peut retrouver la personne. Les données sortent du RGPD.
      Rarement atteint sur du texte libre
    
  

Si tu envoies des données vraiment personnelles et importantes, le socle reste donc celui de la [[semaine-1-securite|leçon sécurité]] :

- un fournisseur en **ZDR** (zéro rétention : rien n'est stocké après la réponse) ;
- un **contrat de sous-traitance signé** avec ce fournisseur (le DPA, *Data Processing Agreement*) ;
- pour des **données de santé**, un hébergeur certifié **HDS**, ou un modèle qui tourne en local.

Le masquage vient **en plus** de ce socle, jamais à la place. Certaines professions l'attendent d'ailleurs explicitement : le guide du Conseil national des barreaux (mars 2026) demande aux avocats de pseudonymiser systématiquement avant d'utiliser une IA générative, même avec un abonnement payant.

Une fois ce socle en place, la question devient : comment cette couche supplémentaire fonctionne-t-elle concrètement ?

---

## Comment ça marche

### Un intermédiaire entre ton agent et le modèle

Normalement, OpenCode envoie tes requêtes directement à l'adresse du fournisseur (OpenRouter, Synthetic, OpenAI). Un système de pseudonymisation est un **proxy** : un petit programme qui se place au milieu.

Pour l'installer, on ne touche pas au modèle. On **remplace l'adresse du fournisseur** dans la configuration d'OpenCode par l'adresse du proxy. OpenCode croit parler au fournisseur, il parle en réalité au proxy, qui masque la requête, la transmet au vrai fournisseur, puis traite la réponse au retour.

  Le proxy au milieu.
  
    
      OpenCode
      ton agent, ton coffre
    
    
      ⇄
      en clair
    
    
      Proxy
      masque à l'aller, restaure au retour
      table de correspondance
    
    
      ⇄
      masqué
    
    
      Modèle cloud
      ne voit que les étiquettes
    
  
  Tout ce qui est à gauche du proxy reste sur ta machine. Seule la version masquée sort.

### Ce qui part, ce qui revient

Prenons une demande simple. Le proxy repère le nom et l'email, les remplace par des étiquettes, et note la correspondance dans une table qui ne quitte jamais ta machine.

  Un aller-retour.
  
    
      1 · Ce que tu tapes
      Rédige une relance pour **Claire Martin** (**claire.martin@boulangerie-martin.fr**) au sujet de la facture de 1 240 €.
    
    
      2 · Ce qui part vers le modèle
      Rédige une relance pour &lt;PERSON_1&gt; (&lt;EMAIL_1&gt;) au sujet de la facture de 1 240 €.
    
    
      3 · Ce que le modèle répond
      Bonjour &lt;PERSON_1&gt;, je me permets de revenir vers vous concernant la facture…
    
    
      4 · Ce que tu lis
      Bonjour **Claire Martin**, je me permets de revenir vers vous concernant la facture…
    
  
  
    Table locale · &lt;PERSON_1&gt; = Claire Martin · &lt;EMAIL_1&gt; = claire.martin@boulangerie-martin.fr
  

Le retour compte autant que l'aller. Quand l'agent agit, par exemple quand il écrit un fichier ou envoie le mail, le proxy doit remettre les **vraies valeurs dans l'action**. Sinon ton agent écrirait littéralement `` dans le champ destinataire.

### Comment le proxy repère les données

Les outils combinent trois méthodes :

  
    Règles
    Les formats connus
    Emails, téléphones, IBAN, cartes bancaires, clés API. Un motif plus un calcul de clé de contrôle. Quasi infaillible sur ce qu'il connaît.
  
  
    Liste de mots
    Ton dictionnaire
    Les noms de tes clients, de tes contacts, de tes projets confidentiels. Dès que le mot apparaît, il est remplacé.
  
  
    Petit modèle local
    Les noms qu'on n'a pas listés
    Un modèle de détection, qui tourne sur ta machine, reconnaît les noms de personnes, d'entreprises et les adresses dans une phrase.
  

Les règles et le dictionnaire sont fiables mais ne trouvent que ce qu'on leur a décrit. Le petit modèle trouve des noms qu'il n'a jamais vus, mais il se trompe plus souvent. Les bons outils utilisent les trois.

### En ligne ou en local

Il existe deux familles d'outils, selon l'endroit où tourne ce proxy.

  
    En ligne
    Un service chez un éditeur
    Tes requêtes passent par les serveurs de l'éditeur, qui masque puis transmet. Ce sont des offres pour grandes entreprises, sur devis (Limina, ex-Private AI, ou Tonic Textual). Limite de fond : la donnée en clair part chez un tiers avant même d'arriver au modèle. Tu déplaces le problème au lieu de le régler.
  
  
    En local · ce qu'on recommande
    Un programme sur ta machine
    Le proxy tourne sur ton ordinateur, ou sur une machine de ton équipe. La version en clair et la table de correspondance ne sortent jamais. Les outils sont open source et gratuits.
  

  
    
    [getlimina.ai](https://www.getlimina.ai/en) : offre en ligne, sur devis
  
  
    
    [tonic.ai/products/textual](https://www.tonic.ai/products/textual) : offre en ligne, sur devis
  

Sur le papier, le principe est simple. Reste à savoir ce qu'il vaut en pratique.

---

## Les limites

### La détection rate des noms

Les règles trouvent presque tous les emails et les IBAN. Les noms de personnes, c'est une autre affaire. Sur du texte en français que le modèle de détection n'a jamais vu, les meilleurs scores mesurés tournent **autour de 0,6 sur 1 pour les noms de personnes**, contre 0,99 pour les emails. Un nom qui n'est pas détecté part en clair, sans que tu le voies.

C'est pour ça que le dictionnaire compte autant : la liste de tes clients et de tes contacts rattrape ce que le modèle rate.

### Le contexte suffit à identifier quelqu'un

Le proxy masque les noms, pas la situation. « Le gérant de la seule boulangerie bio de Plougastel, en litige avec son bailleur » n'a besoin d'aucun nom pour être reconnu. Un texte libre détaillé reste identifiant après masquage.

### Le modèle doit recopier l'étiquette à l'identique

Tout le retour repose sur un point fragile : le modèle doit réécrire `` exactement. S'il écrit « M. PERSON_1 » ou abrège l'étiquette, le proxy ne la reconnaît plus, et tu lis l'étiquette brute dans la réponse. Dans une action (écrire un fichier, envoyer un mail), une étiquette non restaurée doit bloquer l'action, pas l'exécuter.

### Le modèle raisonne avec moins d'informations

Avec ``, le modèle ne sait plus si c'est un homme ou une femme (accords, « Madame » ou « Monsieur »), ni de quel pays vient la personne. Si tu masques aussi les montants ou les dates, il perd les ordres de grandeur et les délais. La réponse est parfois moins juste.

### Faux positifs, lenteur, jeunesse des outils

- **Le code** : un détecteur généraliste prend parfois un nom de variable ou un chemin de fichier pour un nom de personne, et le masque.
- **La lenteur** : chaque requête passe par une étape de détection en plus. Les bons outils ne rescannent que le nouveau texte ; les autres ralentissent nettement l'agent.
- **La stabilité** : un agent renvoie toute la conversation à chaque tour. Si le masquage change d'un tour à l'autre, le cache du fournisseur ne sert plus et la facture de tokens monte.
- **La maturité** : presque tous ces outils sont nés en 2026 et reposent sur une seule personne. Ils peuvent disparaître ou changer vite.

Si, malgré ces limites, tu veux cette couche de protection en plus, il reste à choisir l'outil.

---

## Les outils qui existent

On en retient trois : une brique historique, et les deux proxys les plus utiles pour toi.

### Presidio : la brique historique

[Presidio](https://presidio.dataprivacystack.org) a été créé par Microsoft, qui l'a depuis confié à la communauté : il est maintenu par l'organisation *Data Privacy Stack*, toujours gratuit et open source.

Presidio n'est pas un proxy prêt à brancher : c'est une **bibliothèque de détection** sur laquelle beaucoup d'outils sont construits. Pour l'utiliser avec OpenCode, il faut l'assembler soi-même (par exemple avec LiteLLM, une passerelle qui sait l'appeler). Deux limites à connaître : il ne contient aucune règle pour les identifiants français (numéro de sécurité sociale, SIRET, TVA), et le retour des vraies valeurs n'est pas fourni clé en main.

  
  [presidio.dataprivacystack.org](https://presidio.dataprivacystack.org) : la bibliothèque, désormais portée par la communauté

### PasteGuard : le plus adopté

[PasteGuard](https://pasteguard.com) est un proxy prêt à l'emploi : une commande Docker et il tourne sur ta machine. Il expose des adresses compatibles OpenAI, Anthropic et Codex, donc OpenCode, Claude Code et Codex peuvent passer par lui.

- **Détection** : des règles avec clés de contrôle (emails, téléphones, IBAN, TVA européenne, clés API) et un petit modèle multilingue (GLiNER) pour les noms et les lieux.
- **Mode masquage** : il remplace, envoie, puis restaure les vraies valeurs dans la réponse, y compris quand elle s'affiche au fil de l'eau.
- **Mode routage** : quand une requête contient des données sensibles, il peut l'envoyer à un modèle qui tourne en local (Ollama) au lieu du cloud.
- **Extension navigateur** pour ChatGPT, Claude et Gemini, en plus du proxy.

Sa qualité de détection en français n'est pas documentée : teste-le sur tes propres textes avant de t'y fier.

  
  [pasteguard.com](https://pasteguard.com) : open source (Apache 2.0), le projet le plus suivi

### PrivAiTe : le plus prudent, et pensé pour le français

[PrivAiTe](https://crp4222.github.io/PrivAiTe/) est aussi un proxy local, compatible OpenAI, avec un mode prévu pour les agents en ligne de commande comme Claude Code.

- **Détection** : Presidio, plus un modèle spaCy **français** et le modèle de détection open source d'OpenAI (*Privacy Filter*).
- **Restauration complète** : dans le texte, dans les actions de l'agent (appels d'outils) et dans le raisonnement.
- **Échec fermé** : si la détection plante, la requête est bloquée au lieu de partir en clair.
- **Limite** : il ne scanne pas les instructions de base de l'agent (le fichier `AGENTS.md` ou `CLAUDE.md`). Si tu y as mis des informations sur tes clients, elles partent en clair.

  
  [crp4222.github.io/PrivAiTe](https://crp4222.github.io/PrivAiTe/) : open source (BSD 3), plus petit projet, plus prudent

### Les trois côte à côte

| | Presidio | PasteGuard | PrivAiTe |
|---|---|---|---|
| Ce que c'est | Une bibliothèque de détection | Un proxy prêt à l'emploi | Un proxy prêt à l'emploi |
| Branchement sur OpenCode | À assembler (ex. avec LiteLLM) | Changer l'adresse du fournisseur | Changer l'adresse du fournisseur |
| Français | Selon le modèle chargé, aucune règle FR | Modèle multilingue, non mesuré | Modèle spaCy français |
| Restaure les vraies valeurs | À coder soi-même | Oui, y compris au fil de l'eau | Oui, texte, actions et raisonnement |
| Si la détection plante | Selon ton assemblage | Non précisé | La requête est bloquée |
| Point fort | Base de beaucoup d'outils | Routage vers un modèle local | Prudence, français |
| Point faible | Rien de prêt | Français à tester | Ne scanne pas `AGENTS.md` |

Pour démarrer, **PasteGuard** est le plus simple. Si tu travailles surtout en français et que tu veux qu'une erreur bloque plutôt que laisse passer, essaie **PrivAiTe**. Dans les deux cas, fais le test décrit plus bas avant de compter dessus.

Une fois l'outil choisi, dernière question : comment le brancher, sur ta machine ou pour toute une équipe ?

---

## Le brancher sur OpenCode

### Seul, sur ton ordinateur

Trois étapes :

1. **Lancer le proxy** sur ta machine (Docker pour PasteGuard, Python pour PrivAiTe). Il écoute sur une adresse locale, du type `http://localhost:3000`.
2. **Lui donner ta vraie clé API** du fournisseur (Synthetic, OpenRouter), pour qu'il puisse transmettre les requêtes.
3. **Remplacer l'adresse du fournisseur** dans la configuration d'OpenCode par celle du proxy.

La syntaxe exacte change selon la version d'OpenCode et selon l'outil. Le plus fiable est de laisser ton IA lire les deux documentations et préparer la modification :

  Prompt à coller dans OpenCode

```
Je veux faire passer mes requêtes IA par un proxy de pseudonymisation local.

1. Lis la documentation de l'outil : https://github.com/sgasser/pasteguard
   (ou https://github.com/crp4222/PrivAiTe si je te le précise).
2. Lis la documentation des providers d'OpenCode : https://opencode.ai/docs/providers
3. Lis mon opencode.json et dis-moi quelle version de la syntaxe il utilise.

Ensuite, explique-moi comment lancer le proxy sur ma machine, puis propose un
diff de opencode.json qui remplace l'adresse de mon provider actuel par celle
du proxy, sans rien supprimer d'autre. Attends ma validation avant de modifier.
Après la modification, donne-moi un test : une phrase avec un faux nom et un
faux email, et comment vérifier dans les logs du proxy ce qui est réellement parti.
```

### À plusieurs, une seule machine pour toute l'équipe

Si vous êtes plusieurs, chacun n'a pas besoin d'installer et de maintenir son propre proxy. Vous l'installez **une fois, sur une machine** de l'équipe (un Mac mini au bureau, un petit serveur), et tout le monde fait pointer son OpenCode vers **la même adresse**. Chaque requête passe par cette machine, est masquée, part chez le fournisseur, et la réponse revient restaurée sur le poste de la personne qui l'a envoyée.

  Un proxy pour l'équipe.
  
    
      OpenCode · Léa
      OpenCode · Karim
      OpenCode · Marc
    
    
      ⇄
      réseau interne
    
    
      Proxy partagé
      une machine de l'équipe
      une seule adresse pour tous
    
    
      ⇄
      masqué
    
    
      Modèle cloud
    
  

Trois avantages : une seule installation à maintenir, **un seul dictionnaire** (la liste des clients de l'entreprise profite à tout le monde), et des réglages identiques pour toute l'équipe.

En contrepartie, cette machine voit **toutes les requêtes en clair** et garde la table de correspondance. Elle doit donc rester accessible uniquement depuis le réseau de l'équipe (réseau du bureau ou réseau privé type Tailscale), jamais ouverte sur internet. C'est le même principe que le Mac Studio partagé de la [[semaine-1-securite|leçon sécurité]], appliqué au proxy.

### Tester avant de faire confiance

Avant de compter sur l'outil, prends une vingtaine de vrais textes de ton quotidien (mails, comptes rendus, notes clients), fais-les passer par le proxy et regarde dans ses logs ce qui est réellement parti. Note les noms qui sont passés en clair et ajoute-les au dictionnaire. C'est ce test, plus que le choix de l'outil, qui te dit ce que vaut ta protection.

---

## Alors, ça marche ? C'est utile ?

**Ça marche en partie.** Les emails, téléphones, IBAN et les noms de ton dictionnaire sont masqués de façon fiable. Les noms imprévus et le contexte, beaucoup moins.

**C'est utile comme deuxième couche**, quand tu manipules des données clients ou que ta profession l'exige, une fois le ZDR et le DPA en place. Ce n'est pas une solution pour les données de santé, les dossiers RH ou tout ce qui reste identifiable par le contexte : pour celles-là, la bonne réponse est de ne pas les envoyer dans le cloud et d'utiliser un modèle local.

| Ta situation | Le masquage | Ce qu'il te faut d'abord |
|---|---|---|
| Usage perso, pas de données de tiers | Pas nécessaire | Un fournisseur sans entraînement sur tes données |
| Données clients ordinaires (mails, CRM, comptes rendus) | Utile en deuxième couche | ZDR et DPA signé |
| Profession à secret (avocat, par exemple) | Attendu par la déontologie | ZDR, DPA, fournisseur européen de préférence |
| Santé, RH sensible | Insuffisant | Modèle local ou hébergeur HDS |

---