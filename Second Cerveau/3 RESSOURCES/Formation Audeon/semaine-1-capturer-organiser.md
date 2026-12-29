## Une semaine de capture, et après ?

Dans la leçon précédente, on a mis en place tes processus de capture : un processus par situation, pour que rien de ce qui compte ne se perde.

Mais capturer ne suffit pas. La promesse du second cerveau, c'est que chaque note capturée enrichit ton contexte et devient mobilisable par ton IA. Ce qui pose une question concrète : une fois les notes arrivées dans ton coffre, comment se répartissent-elles dans les bons dossiers ?

C'est le sujet de cette leçon : on va voir où arrive chaque capture, puis comment la commande `/inbox-processor` les répartit dans les bons dossiers.

  Cette leçon montre le **circuit complet** : où chaque capture arrive, comment l'inbox se vide dans les bons dossiers avec la commande `/inbox-processor`, et ce que ça change pour ton IA.

---

## Pourquoi tout doit finir dans l'inbox

L'inbox (`Second Cerveau/0 INBOX/`) est une zone de transit, jamais un lieu de stockage : tout ce qui n'a pas encore de destination définie y attend son tri. Et quand tu la vides, chaque note rejoint l'une des quatre destinations :

| Destination | Quand partir vers là ? |
|---|---|
| `1 PROJETS/` | Ça fait avancer un projet : ça a une fin (une deadline, même floue) |
| `2 CASQUETTES/` | Ça nourrit une responsabilité continue : pas de fin |
| `3 RESSOURCES/` | C'est une référence à garder |
| `5 ARCHIVE/` | C'est terminé ou obsolète |

> **Une note qui reste dans l'inbox n'enrichit pas ton contexte.** Elle n'est reliée à rien, et ton IA ne saura pas la mobiliser. L'inbox se vide, sinon la capture ne sert à rien.

Une nuance : certains processus de capture ont une destination directe. Un surlignage de lecture est déjà une référence : il peut aller directement dans `3 RESSOURCES/` sans passer par le tri. L'inbox accueille tout ce qui n'a pas de destination évidente. La règle reste la même : tout ce qui y entre doit en ressortir.

Une règle de durée, enfin : quelques jours maximum. Une note entrée le lundi doit avoir trouvé sa place avant la weekly review du dimanche.

Le processus complet tient en trois étapes :

  
    Tu captures
    Readwise, Web Clipper, réunions, voix, daily notes.
  
  →
  
    Ça atterrit dans 0 INBOX
    Tout au même endroit, en attente de tri.
  
  →
  
    /inbox-processor répartit
    L'IA propose un dossier pour chaque note, tu valides.
  

---

## Par où arrivent les notes de chaque outil

Regardons outil par outil comment leurs notes arrivent dans ton coffre. Deux cas de figure : le **plugin natif**, qui synchronise tout seul une fois installé, et l'**automatisation**, qu'on construira en semaine 4 avec n8n. Certains outils écrivent déjà directement au bon endroit.

Voici l'état des lieux, situation par situation :

| Situation | Outil | Voie d'arrivée |
|-----------|-------|----------------|
| **Lecture** (articles, livres, PDF, vidéos) | Readwise Reader | Plugin Obsidian Readwise (natif), destination posée à l'installation (ex. `3 RESSOURCES/Readwise/`) |
| **Réunions** (visios et présentiel) | Fathom (Windows/Linux) ou Granola (Mac) | Granola : copier-coller ou export. Fathom : clé API. Les deux : automatisation n8n en semaine 4 |
| **Sur l'ordi et mobile** (pages web) | Obsidian Web Clipper | Extension, destination à régler sur `0 INBOX/` |
| **Réflexions du jour** | Daily notes | Déjà couvert : la note naît dans le coffre |
| **En déplacement / à l'oral** | Obsidian Mobile (puis bot Telegram en semaine 4) | Déjà couvert |

**Outil par outil, coche ce qui est en place chez toi :**

  Et si un outil n'a pas d'intégration ?
  Tous les outils n'ont pas de plugin, et ce n'est pas grave. Si ton outil n'apparaît pas dans le tableau, ou si son intégration n'est pas couverte, ce cas passera par une automatisation, en semaine 4. En attendant, un simple copier-coller dans une note de l'inbox fait l'affaire. Un processus manuel qui fonctionne vaut mieux qu'un outil qui capture dans le vide.

### Readwise : le plugin natif

Pour la lecture, l'intégration est un plugin Obsidian : installé une fois, connecté à ton compte Readwise, il dépose tes surlignages dans ton coffre sans intervention de ta part.

Un seul réglage compte : le **dossier de destination du plugin**, posé à l'installation. La leçon précédente propose `3 RESSOURCES/Readwise/`, un choix cohérent : un surlignage est déjà une ressource classée. Si tu préfères tout faire transiter par l'inbox, tu peux pointer le plugin vers `0 INBOX/` ; les deux fonctionnent. L'important est de savoir où arrivent tes surlignages.

Et la chaîne continue : dans la leçon Zettelkasten, on verra comment les notes que tu veux vraiment assimiler deviennent des notes littéraires, puis des notes permanentes connectées dans ton Garden. Pour l'instant, les Ressources font très bien le travail.

L'installation de Readwise est couverte dans [[semaine-1-contexte-holistique|Les processus de capture]]. Ici, on voit la suite.

### Fathom et Granola : l'intégration à construire (semaine 4)

Fathom transcrit tes réunions automatiquement, mais il n'écrit pas encore dans ton coffre : ce cas passera par une automatisation, en semaine 4. D'ici là, génère ta clé API Fathom (la démarche est détaillée dans la leçon Configurer Fathom + Granola) et copie-colle tes comptes-rendus dans l'inbox. Moins élégant, mais la note sera au bon endroit quand l'automatisation arrivera.

Granola se trouve dans la même situation : aucune intégration automatique n'existe aujourd'hui. Copie-colle ou exporte tes comptes-rendus dans l'inbox ; l'automatisation n8n (webhook ou API) prendra le relais en semaine 4.

### Web Clipper et daily notes : déjà en place

Le Web Clipper capture directement dans ton coffre : dans la leçon précédente, tu as réglé sa destination par défaut sur `0 INBOX/`. Les daily notes vivent dans ta phase de vie active, déjà au bon endroit. Dans les deux cas, ce qui mérite d'être conservé passe par le même tri : `/inbox-processor` pour les notes qui s'accumulent, `/done` en fin de session pour le travail en cours.

---

## /inbox-processor : le geste qui vide l'inbox

Reste le geste qui fait fonctionner tout ça : vider l'inbox.

La routine : dans OpenCode V2, ouvre ton Workspace, tape `@inbox-processor`, sélectionne le skill proposé, puis envoie ta demande. Valide ensuite les propositions item par item.

Une session se déroule en quatre temps :

1. **L'IA prend connaissance de ton contexte.** Elle relit ta fiche personnelle et ta phase de vie active, liste tes projets et tes casquettes en cours, puis inventorie ce qui attend dans `0 INBOX/`, avec un aperçu de chaque note.
2. **Elle te propose une action, item par item.** Pour chaque note : ce qu'elle contient, le type détecté (idée, tâche, référence, réflexion) et sa recommandation. À toi de choisir.
3. **Elle exécute.** Selon ton choix, elle crée une note avec le bon template (projet), ajoute le contenu à une note existante ou crée une sous-note (casquette), propose un sous-dossier et renomme si besoin (ressource), ou explore l'idée avec toi avant de la classer. L'item quitte ensuite l'inbox. Et si une note doit être supprimée, elle te demande d'abord confirmation.
4. **Elle récapitule.** Combien de notes ont rejoint les projets, les casquettes, les ressources, les archives, combien ont été supprimées, et ce qu'il reste.

Pour chaque item, elle parcourt cet arbre de décision :

```
Une note dans 0 INBOX
│
├─  Une initiative avec objectif, échéance et plusieurs actions ? ──→  PROJET
│      (la note devient un projet dans 1 PROJETS/)
│
├─  Ça nourrit un rôle continu ? ───────────────────────────────────→  CASQUETTE
│      (le contenu rejoint la note de contexte, dans 2 CASQUETTES/)
│
├─  C'est une référence à garder ? ─────────────────────────────────→  RESSOURCE
│      (la note part dans 3 RESSOURCES/[sous-dossier])
│
├─  C'est obsolète ou déjà traité ? ────────────────────────────────→  ARCHIVE
│      (la note part dans 5 ARCHIVE/)
│
├─  C'est un doublon ou sans valeur ? ──────────────────────────────→  SUPPRIMER
│      (l'IA demande confirmation avant de supprimer)
│
└─  Trop vague pour trancher ? ─────────────────────────────────────→  DÉVELOPPER
       (l'IA explore l'idée avec toi, puis classe le résultat)
```

Elle te propose la branche qui correspond pour chaque item, à toi de confirmer.

Une session réelle ressemble à ça (exemple condensé ; tes messages sont précédés de `>`) :

  OpenCode Desktop
  
    &gt; @inbox-processor (skill sélectionné)
    J'ai trouvé 3 items dans ton inbox :
    1. Article - Pourquoi la plupart des agences échouent (sauvegardé hier)
    2. Idée - newsletter mensuelle clients (notée à la voix ce matin)
    3. Compte-rendu - appel fournisseur (notes Granola d'hier)
    On les traite un par un ?
    &gt; Vas-y
    Item 1 : type détecté, référence de lecture. Je propose de le classer en ressource, dans 3 RESSOURCES/Articles/. Que veux-tu faire ?
    &gt; Ressource
    Classé. Item 2 : c'est une initiative avec un objectif et une échéance. Je propose d'en faire un projet dans 1 PROJETS/.
    &gt; Oui
    Projet créé avec le template, l'idée est dedans. Item 3 : ça concerne ta casquette achats. Je propose de l'ajouter à sa note de contexte.
    &gt; OK
    Inbox traité ! 1 vers les ressources, 1 vers les projets, 1 vers les casquettes. Ton inbox est vide.
  

---

## Les 3 règles de tri

Le réflexe à acquérir : traiter l'inbox souvent, vite, et sans chercher la perfection.

**1. Traite souvent.** Une note qui passe quelques jours dans l'inbox, c'est normal. Un stock qui s'accumule des semaines, tu ne l'ouvriras plus. Le rituel : chaque soir avant de fermer, `/done` puis un coup d'œil à l'inbox. Le dimanche, la passe complète avec ta weekly review.

**2. Un classement approximatif vaut mieux qu'un classement parfait.** Une note déposée aujourd'hui dans le bon dossier approximatif enrichit ton contexte tout de suite. La même note, parfaitement classée dans trois semaines, n'enrichit rien d'ici là. Un classement se corrige plus tard en deux clics ; une capture perdue ne se rattrape pas.

**3. En cas de doute, demande à l'IA.** Si une note est trop vague, elle te le dira et te proposera de la creuser ensemble ou de la supprimer. C'est le principe de toute la semaine 1 : l'IA propose, tu décides.

Une session est terminée quand l'IA a affiché son récapitulatif et que ton inbox est vide. Et si tu veux t'assurer du « j'ai fait le tour ? », relance le skill `inbox-processor` : la réponse « ton inbox est vide » suffit.

**Fais-le maintenant.** Ton inbox contient déjà des notes ? Lance ta première session aujourd'hui, même avec deux notes. Il est vide ? Crée deux notes de test dans `0 INBOX/` et entraîne-toi : c'est en triant que le réflexe s'installe.

Quand tout ça fonctionne, voilà ce que tu obtiens :

  
    Tu captures
    Chaque situation a son outil. Zéro friction.
  
  →
  
    Ça atterrit dans 0 INBOX
    En transit, jamais en stock.
  
  →
  
    /inbox-processor trie
    L'IA propose, tu valides, l'inbox se vide.
  
  →
  
    Ton contexte s'enrichit
    L'IA connaît tes projets, tes lectures, tes réunions.
  

C'est le cercle vertueux de la leçon précédente, avec l'étape qui manquait. Plus ton contexte s'enrichit, plus ton IA devient pertinente, plus tu as envie de capturer. Et chaque note capturée trouve sa place, parce que le geste de tri existe.

---

## Checklist

> **Résultat attendu :** toutes tes captures arrivent dans ton inbox ou dans leur dossier dédié, et tu as déjà vidé ton inbox une première fois avec `/inbox-processor`. Chaque note capturée trouve sa place, et ton contexte s'enrichit.