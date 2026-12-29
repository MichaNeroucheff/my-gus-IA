> **Leçon Track B (avec serveur).** Piloter tes sessions à distance suppose un serveur qui tourne. Si tu n'as pas encore tranché, commence par [[semaine-3-besoin-serveur|As-tu besoin d'un serveur ?]]

> **Partie 2 sur l'accès mobile.** La partie 1 (capture en mobilité, le setup minimal) est en semaine 1 : [[semaine-4-remote-control|L'accès mobile à ton système →]]. Cette leçon-ci s'occupe de la suite : **piloter ton IA et tes sessions à distance** une fois ton serveur installé.

---

## L'idée

Maintenant que ton serveur tourne et qu'OpenCode y est installé (cf. [[semaine-3-ia-opencode|OpenCode sur le serveur]]), tu peux **lancer des sessions IA complètes depuis ton téléphone**. Ton serveur fait le boulot, ton téléphone envoie les instructions et reçoit les résultats.

Plusieurs façons de t'y connecter selon ton besoin du moment. Tu peux toutes les avoir, elles se complètent.

---

## OpenCode (la stack par défaut du bootcamp)

### Option 1 : l'application mobile OpenCode (recommandé)

Depuis OpenCode 2, OpenCode a sa propre application : [App Store (iPhone)](https://apps.apple.com/us/app/opencode/id6788226734) ou [Google Play (Android)](https://play.google.com/store/apps/details?id=ai.opencode.mobilecode). C'est une télécommande : tes sessions tournent sur la machine où tourne OpenCode, et l'application les affiche et te laisse les piloter, au texte ou à la voix.

Le setup qu'on recommande : **appaire l'application à ton serveur et à ton Mac**.

- **La connexion « Serveur »** : l'appairage est fait dans le prompt de [[semaine-3-ia-opencode|OpenCode sur le serveur]] (`opencode pair --remote`, lancé sur le serveur). Elle marche tout le temps, même quand ton Mac dort.
- **La connexion « Mac »** : sur ton Mac, lance `opencode pair --remote` dans un terminal et scanne le QR code avec l'application. Elle marche tant que ton Mac est allumé, et elle te donne accès aux fichiers qui ne sont que sur ton Mac.

Tu passes de l'une à l'autre dans l'application. Le lien d'appairage ne marche qu'une fois et expire au bout de 5 minutes : si tu dois recommencer, relance la commande.

> `--remote` passe par une adresse distante chiffrée de bout en bout, protégée par le mot de passe de ton serveur OpenCode. Si ton téléphone et ta machine sont sur le même Wi-Fi, tu peux t'en passer : lance une fois `opencode service set hostname 0.0.0.0`, puis `opencode pair`.

Et sur ton Mac, le raccourci `oc-serveur` créé dans la même leçon te fait travailler sur le serveur depuis ton ordinateur. Sans lui, `opencode` reste en local.

### Option 2 : l'interface web `opencode.ton-domaine.com`

Une fois OpenCode déployé sur ton serveur, tu y accèdes aussi depuis n'importe quel navigateur, à l'adresse `opencode.ton-domaine.com`. Pratique sur un ordinateur qui n'est pas le tien.

**Comment ça marche :**
1. Sur ton téléphone, ouvre Safari (iOS) ou Chrome (Android)
2. Va sur `https://opencode.ton-domaine.com`
3. Connecte-toi (auth Cloudron)
4. Tu es dans une session OpenCode complète, dans ton navigateur

**Ajoute un raccourci sur l'écran d'accueil :**

- **iOS (Safari)** : icône de partage en bas → *Sur l'écran d'accueil* → *Ajouter*. Tu auras une icône qui ouvre OpenCode comme une vraie app.
- **Android (Chrome)** : menu *...* en haut à droite → *Ajouter à l'écran d'accueil*. Pareil, ça lance OpenCode en mode app.

À partir de là, l'interface web s'ouvre comme une app. L'application mobile reste plus agréable au quotidien.

> **Note Cloudron Pro :** comme expliqué dans [[semaine-3-ia-opencode|OpenCode sur le serveur]], l'interface web `opencode.ton-domaine.com` nécessite **Cloudron Pro** (15€/mois) car le sous-domaine compte comme une app supplémentaire. Si tu restes sur le plan gratuit, l'application mobile (Option 1) fait le travail.

### Option 3 : Termius (SSH direct vers ton serveur)

![Termius : client SSH moderne pour iOS et Android](/images/ia-mars-2026/termius-homepage.png)

Si tu préfères un terminal mobile pur, **Termius** te donne un SSH propre vers ton serveur. Utile aussi pour dépanner le serveur depuis ton téléphone.

**Installation :** App Store / Play Store, version gratuite suffit.

**Configuration :**

1. **Importe d'abord ta clé SSH dans Termius** (sans elle, impossible de se connecter au serveur durci) :
   - Onglet *Keychain* → *+* → *New Key*
   - **Name** : `cle-serveur-ia`
   - **Private Key** : colle le contenu de ta clé privée `~/.ssh/id_ed25519` (depuis ton password manager où tu l'as sauvegardée, ou en récupérant le fichier depuis ton Mac). C'est la clé entière, qui commence par `-----BEGIN OPENSSH PRIVATE KEY-----`.
   - **Public Key** : Termius peut la déduire automatiquement, ou tu colles `~/.ssh/id_ed25519.pub`
   - *Save*
2. **Ajoute ensuite le host** :
   - Onglet *Hosts* → *+* → *New Host*
   - **Alias** : `Serveur IA`
   - **Hostname** : l'IP de ton serveur
   - **Port** : `2222`
   - **Username** : `root`
   - **Key** : sélectionne `cle-serveur-ia` (celle que tu viens d'importer)
   - *Save*

> **Astuce sécurité :** ne stocke jamais ta clé privée en clair dans tes notes ou ton Drive. Garde-la dans ton password manager (Bitwarden, 1Password), et copie-la dans Termius via la fonction *Autofill* ou un copier-coller ponctuel.

**Lancer OpenCode :**

Le mega-prompt d'installation a créé un alias `cco` qui fait `cd /opt/vault/digital-garden && opencode`.

Depuis Termius, une fois connecté :
```bash
cco
```

Et tu as une session OpenCode complète, en CLI, depuis ton mobile. Parfait pour les longues conversations dans le métro.

### Option 4 (optionnelle) : le bot Telegram

Si tu as installé l'option Telegram dans [[semaine-3-ia-opencode|OpenCode sur le serveur]], le bot te permet de poser des **questions rapides** à ton IA directement dans Telegram, et de lui envoyer des vocaux ou des fichiers.

**Quand l'utiliser :**
- « Quelles sont mes priorités demain ? »
- « Rappelle-moi ce que j'ai noté sur [sujet] »
- « Que disais-je dans ma daily du 12 mai ? »

Tu envoies un message au bot, il répond avec les infos de ton vault. C'est le plus rapide pour une question courte.

**Limites :** Réponses limitées en longueur (4096 caractères Telegram), pas idéal pour une vraie session de travail. Pour ça, l'application mobile fait mieux.

---

## Si tu utilises Claude Code

Le setup est plus simple : `/remote-control` (déjà inclus dans Claude Code) + l'app **Claude** sur ton téléphone.

1. Sur ton ordi, dans Claude Code lancé dans ton vault, tape `/remote-control` et suis les instructions
2. Ouvre l'app Claude sur ton téléphone, connecte-toi avec le même compte
3. Va dans la **sidebar gauche** → onglet **« Code »** : c'est là que tes sessions actives s'affichent (pas dans le chat principal)

Limite : ton ordi doit rester **allumé** avec Claude Code **ouvert**. Si ton Mac se met en veille, ça coupe. C'est exactement la limite que le serveur permet de dépasser avec OpenCode : la connexion « Serveur » de l'application marche même quand ton Mac dort.

---

## Et pour modifier des notes en mobilité ?

Si tu veux juste éditer une note depuis ton téléphone sans lancer de session IA : **GitHub Mobile** fait le boulot. Ton vault est sur GitHub, l'app GitHub l'affiche, te laisse éditer et commit. La sync vers ton ordi est immédiate.

Pour la **capture** (notes vocales, idées au fil de l'eau), reste sur le setup partie 1 : dictée vocale (SuperWhisper / Wispr Flow) qui écrit directement dans Obsidian ou GitHub Mobile.

---

## Récap : quel outil pour quoi ?

### Si tu utilises OpenCode

| Besoin | Outil |
|---|---|
| Session IA complète en mobilité, sur le serveur | Application OpenCode, connexion « Serveur » |
| Session sur ton Mac (fichiers locaux), Mac allumé | Application OpenCode, connexion « Mac » |
| Depuis ton Mac, travailler sur le serveur | `oc-serveur` |
| Depuis un navigateur | `opencode.ton-domaine.com` |
| Terminal pur, accès SSH | Termius + `cco` |
| (Option) Question rapide en chat | Bot Telegram |
| Lire / éditer une note | GitHub Mobile |

### Si tu utilises Claude Code

| Besoin | Outil |
|---|---|
| Session IA à distance | App Claude (sidebar → Code) + `/remote-control` sur l'ordi |
| Lire / éditer une note | GitHub Mobile |

---

## Checklist