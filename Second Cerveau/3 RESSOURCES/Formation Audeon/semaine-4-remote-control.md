## L'accès mobile à ton système

On est en fin de parcours : ton serveur est en place (installé en semaine 4) et ton IA y tourne. Résultat, ton téléphone devient une vraie télécommande, en plus de rester ton antenne de capture. Deux usages en mobilité, tous les deux disponibles dès maintenant :

- **Capturer** : attraper l'idée, le lien, la note vocale au moment où ils arrivent, avant qu'ils ne disparaissent.
- **Piloter à distance** : lancer de vraies sessions IA sur ton serveur depuis ton téléphone. Le serveur fait le boulot, ton téléphone envoie les instructions et reçoit les résultats.

---

## Capturer en mobilité (le socle)

Le trio de capture est normalement déjà en place depuis l'installation technique : **Obsidian Mobile** ouvert sur ton coffre, **Obsidian Sync** actif, et une app de **dictée vocale** (SuperWhisper ou Wispr Flow) pour dicter au lieu de taper avec les pouces.

Le flow : une idée arrive, tu ouvres Obsidian Mobile, ta daily note du jour (ou une note dans `0 INBOX/`), tu dictes en vocal. La note remonte sur ton ordi et ton serveur via la sync. C'est tout.

Le détail des processus de capture (vocal, web, lecture, déplacement) est dans la leçon dédiée : [[semaine-1-contexte-holistique|Les processus de capture →]].

---

## Piloter ton IA à distance (disponible maintenant)

Ton serveur tourne : tu peux lancer des sessions IA complètes depuis ton téléphone, pas seulement capturer. La façon de t'y connecter dépend de ta stack.

### Si tu utilises Claude Code

Claude Code a une commande intégrée : `/remote-control`. Tu la lances sur ton ordi et tu prends la main depuis l'app Claude mobile.

1. Installe l'app **Claude** (iOS / Android), connecte-toi avec le même compte que ton abonnement
2. Sur ton ordi, dans Claude Code lancé dans ton vault, tape `/remote-control` et suis les instructions
3. Depuis l'app Claude sur ton téléphone (sidebar gauche, onglet **Code**), envoie tes instructions

Ton ordi exécute, ton téléphone reçoit le résultat. Limite : ton ordi doit rester **allumé**, Claude Code **ouvert**, et il faut une connexion Internet des deux côtés.

### Si tu utilises Codex

L'**app ChatGPT** sur ton téléphone pilote à distance tes sessions **Codex** lancées sur ton ordi. Même principe que `/remote-control` côté Claude : l'ordi fait le boulot, le téléphone envoie les instructions.

### Si tu utilises OpenCode (la stack par défaut du bootcamp)

OpenCode a sa propre **application mobile** ([iPhone](https://apps.apple.com/us/app/opencode/id6788226734), [Android](https://play.google.com/store/apps/details?id=ai.opencode.mobilecode)). C'est une télécommande : tes sessions tournent sur ta machine, l'application les affiche et te laisse les piloter, au texte ou à la voix.

1. Installe l'application **OpenCode** sur ton téléphone
2. Sur ton Mac, lance `opencode pair --remote` dans un terminal
3. Scanne le QR code avec l'application (il ne marche qu'une fois et expire au bout de 5 minutes)

Comme pour Claude Code, ton Mac doit rester allumé. C'est là que le serveur change tout : on appaire aussi l'application **à ton serveur**, qui ne dort jamais, et tu passes de l'un à l'autre selon le moment. Le setup complet, avec l'interface web et Termius en complément : [[semaine-3-acces-mobile|Accès mobile : piloter ton IA à distance →]].

---

## Checklist