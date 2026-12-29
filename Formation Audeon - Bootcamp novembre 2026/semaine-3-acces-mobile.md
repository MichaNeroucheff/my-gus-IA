> **Leçon Track B (avec serveur).** Piloter tes sessions à distance suppose un serveur qui tourne. Si tu n'as pas encore tranché, commence par [[semaine-3-besoin-serveur|As-tu besoin d'un serveur ?]]

> **Partie 2 sur l'accès mobile.** La partie 1 (capture en mobilité, le setup minimal) est en semaine 1 : [[semaine-4-remote-control|L'accès mobile à ton système →]]. Cette leçon-ci s'occupe de la suite : **piloter ton IA et tes sessions à distance** une fois ton serveur installé plus haut dans cette semaine.

---

## L'idée

Maintenant que ton serveur tourne et qu'OpenCode y est installé (cf. [[semaine-3-ia-opencode|OpenCode sur le serveur]]), tu peux **lancer des sessions IA complètes depuis ton téléphone**. Ton serveur fait le boulot, ton téléphone envoie les instructions et reçoit les résultats.

Trois façons de t'y connecter selon ton besoin du moment. Tu peux toutes les avoir, elles se complètent.

---

## OpenCode (la stack par défaut du bootcamp)

### Option 1 : l'interface web `opencode.ton-domaine.com` (recommandé)

C'est de loin **le moyen le plus simple**. Une fois OpenCode déployé sur ton serveur, tu y accèdes directement depuis ton navigateur mobile à l'adresse `opencode.ton-domaine.com`.

**Comment ça marche :**
1. Sur ton téléphone, ouvre Safari (iOS) ou Chrome (Android)
2. Va sur `https://opencode.ton-domaine.com`
3. Connecte-toi (auth Cloudron)
4. Tu es dans une session OpenCode complète, dans ton navigateur

**Ajoute un raccourci sur l'écran d'accueil :**

- **iOS (Safari)** : icône de partage en bas → *Sur l'écran d'accueil* → *Ajouter*. Tu auras une icône qui ouvre OpenCode comme une vraie app.
- **Android (Chrome)** : menu *...* en haut à droite → *Ajouter à l'écran d'accueil*. Pareil, ça lance OpenCode en mode app.

À partir de là, OpenCode est dans ton dock comme n'importe quelle app. Un tap, tu parles à ton IA. C'est le setup qu'on recommande.

> **Note Cloudron Pro :** comme expliqué dans [[semaine-3-ia-opencode|OpenCode sur le serveur]], l'interface web `opencode.ton-domaine.com` nécessite **Cloudron Pro** (15€/mois) car le sous-domaine compte comme une app supplémentaire. Si tu restes sur le plan gratuit, passe directement à l'Option 2 ou 3.

### Option 2 : Termius (SSH direct vers ton serveur)

![Termius : client SSH moderne pour iOS et Android](/images/ia-mars-2026/termius-homepage.png)

Si tu préfères un terminal mobile pur (ou si tu n'as pas Cloudron Pro), **Termius** te donne un SSH propre vers ton serveur.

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

### Option 3 : Bot Telegram (chat rapide)

Le bot Telegram que tu as configuré plus haut dans cette semaine te permet de poser des **questions rapides** à ton IA directement dans Telegram. Pas une session interactive, juste un échange court.

**Quand l'utiliser :**
- « Quelles sont mes priorités demain ? »
- « Rappelle-moi ce que j'ai noté sur [sujet] »
- « Que disais-je dans ma daily du 12 mai ? »

Tu envoies un message au bot, il répond avec les infos de ton vault. C'est le plus rapide pour une question courte.

**Limites :** Réponses limitées en longueur (4096 caractères Telegram), pas idéal pour créer des notes longues ou avoir une vraie session de travail. Pour ça, utilise l'interface web ou Termius.

---

## Si tu utilises Claude Code

Le setup est plus simple : `/remote-control` (déjà inclus dans Claude Code) + l'app **Claude** sur ton téléphone.

1. Sur ton ordi, dans Claude Code lancé dans ton vault, tape `/remote-control` et suis les instructions
2. Ouvre l'app Claude sur ton téléphone, connecte-toi avec le même compte
3. Va dans la **sidebar gauche** → onglet **« Code »** : c'est là que tes sessions actives s'affichent (pas dans le chat principal)

Limite : ton ordi doit rester **allumé** avec Claude Code **ouvert**. Si ton Mac se met en veille, ça coupe. C'est exactement la limite que le serveur permet de dépasser pour les utilisateurs OpenCode.

---

## Et pour modifier des notes en mobilité ?

Si tu veux juste éditer une note depuis ton téléphone sans lancer de session IA : **GitHub Mobile** fait le boulot. Ton vault est sur GitHub, l'app GitHub l'affiche, te laisse éditer et commit. La sync vers ton ordi est immédiate.

Pour la **capture** (notes vocales, idées au fil de l'eau), reste sur le setup partie 1 : dictée vocale (SuperWhisper / Wispr Flow) qui écrit directement dans Obsidian ou GitHub Mobile.

---

## Récap : quel outil pour quoi ?

### Si tu utilises OpenCode

| Besoin | Outil |
|---|---|
| Session IA complète en mobilité | `opencode.ton-domaine.com` (web app sur l'écran d'accueil) |
| Terminal pur, accès SSH | Termius + `cco` |
| Question rapide en chat | Bot Telegram |
| Lire / éditer une note | GitHub Mobile |

### Si tu utilises Claude Code

| Besoin | Outil |
|---|---|
| Session IA à distance | App Claude (sidebar → Code) + `/remote-control` sur l'ordi |
| Lire / éditer une note | GitHub Mobile |

---

## Checklist