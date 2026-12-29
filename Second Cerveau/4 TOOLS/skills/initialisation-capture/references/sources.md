# Les sources, une par une

Pour chaque source, les options, de la plus simple à la plus technique. Les menus et les prix des outils changent : vérifie la documentation et la page tarifs avant de guider ou d'annoncer un chiffre.

**Pour un script capteur** (`4 TOOLS/capteurs/<source>.py`) : Python 3.9 ou plus, rien d'autre (`python3 --version` ; Windows `py --version`, sinon l'installeur de python.org avec « Add python.exe to PATH »). Note le chemin absolu de Python (`python3 -c "import sys; print(sys.executable)"`) pour la planification. Le capteur garde la liste de ce qu'il a importé hors du coffre (`~/.local/state/second-cerveau/`) : une note rangée ne revient jamais. Ses réglages vont dans `~/.config/second-cerveau/<source>.env` (Windows : `C:\Users\<nom>\.config\second-cerveau\`), une ligne `CLE=valeur` sans guillemets ; `TZ` est le fuseau des dates.

## Granola (réunions)

- **Plan Business ou Enterprise (API) :** le capteur `granola.py`, clé à créer dans les réglages de Granola, rubrique API. Une note par réunion terminée (résumé, notes, transcript), 20 minutes après la dernière modification. Dans un espace partagé, `GRANOLA_EMAIL` ne garde que les réunions de [Prénom].
- **Autre plan :** pas de capteur. Connecte le MCP gratuit de Granola à son IA (`@connect-tool`) : `@inbox-processor` va chercher les réunions récentes au moment du tri. Teste en lançant `@inbox-processor` après une réunion.
- **Plugin Obsidian de synchronisation Granola** (Modules complémentaires de la communauté, par exemple « Granola Sync ») : possible, à condition de passer le test de rangement (étape 2.4 du skill). Certains recréent les notes déplacées : dans ce cas, prends une des deux options ci-dessus.

```
GRANOLA_API_KEY=
GRANOLA_EMAIL=
TZ=Europe/Paris
```

## Fathom (réunions)

- **Plan :** vérifie sur la page tarifs de Fathom que l'accès à l'API est inclus dans le plan de [Prénom].
- **Clé :** à créer dans les réglages de Fathom, rubrique API.
- **Ce qui arrive :** une note par réunion, avec le résumé de Fathom et le transcript horodaté. Une réunion encore en traitement chez Fathom arrive au passage suivant.

- **Compte d'équipe :** `FATHOM_EMAIL` ne garde que les réunions enregistrées par [Prénom].

```
FATHOM_API_KEY=
FATHOM_EMAIL=
TZ=Europe/Paris
```

## Readwise et Reader (lectures)

Abonnement Readwise (Reader inclus) ; les surlignages Kindle, Apple Livres et des autres sources connectées passent aussi par là.

- **Avec Obsidian (le plus simple) :** le plugin officiel « Readwise Official » (Réglages, Modules complémentaires de la communauté). Connecte le compte, puis dossier de base = `0 INBOX/Readwise`. Il synchronise quand Obsidian est ouvert. Premier import : seulement les livres récents si possible, sinon des centaines de notes arrivent d'un coup.
- **Sans Obsidian ouvert (serveur, ordinateur toujours allumé) :** le capteur `readwise.py`, token sur https://readwise.io/access_token. Une note par livre ou article avec les surlignages nouveaux ; la suite d'un livre arrive dans une nouvelle note, qu'`@inbox-processor` fusionne. Premier passage : 7 derniers jours (`--tout` pour l'historique, une fois, à la main).
- **Un seul des deux**, sinon tout arrive en double.
- **En plus :** Readwise connecté à son IA (`@connect-tool`, MCP ou CLI), elle retrouve aussi ce qu'il a enregistré sans surligner.

```
READWISE_TOKEN=
TZ=Europe/Paris
```

## Dossier de dépôt (fichiers, mémos vocaux, PDF)

- **Sur l'ordinateur, pas de capteur :** un PDF ou un scan se glisse directement dans `0 INBOX/`. Le dossier de dépôt sert surtout pour le téléphone.
- **Le dossier :** un dossier ordinaire de l'ordinateur, hors du coffre (le capteur refuse un dossier dans le coffre), nommé par exemple `Dépôt second cerveau`. Idéalement dans un espace synchronisé avec le téléphone (iCloud Drive, Dropbox, Google Drive installé sur l'ordinateur) : depuis le téléphone, le bouton Partager envoie un mémo vocal, un PDF ou une photo de document dans ce dossier.
- **Ce qui arrive :** un `.md` ou `.txt` devient une note avec son texte. Tout autre fichier (audio, PDF, image) est déplacé dans `0 INBOX/` avec une note qui l'affiche. Un mémo vocal est marqué « pas encore transcrit ». Un fichier déjà importé (même contenu) n'est jamais réimporté : il part dans `Déjà importés/`.
- **Fichiers en cours de copie :** le capteur attend 2 minutes après la dernière modification d'un fichier avant de le prendre.
- **Mac et iCloud Drive :** un fichier pas encore téléchargé sur le Mac est ignoré jusqu'à son téléchargement. Règle le dossier pour qu'il reste téléchargé sur le Mac. Voir aussi « Operation not permitted » dans la section Réparer du skill.
- **Mieux qu'un vocal :** quand c'est possible, la dictée (clavier du téléphone, Superwhisper, Wispr Flow) donne directement du texte, plus facile à trier qu'un fichier audio.

`DOSSIER_DEPOT` accepte `~` pour le dossier personnel.

```
DOSSIER_DEPOT=~/Dépôt second cerveau
TZ=Europe/Paris
```

## Pages web (Obsidian Web Clipper, sans script)

- Installe l'extension Obsidian Web Clipper (https://obsidian.md/clipper) dans le navigateur de [Prénom]. Sur iPhone, c'est une extension Safari.
- Dans les réglages de l'extension, modèle par défaut : emplacement de la note (« Note location ») = `0 INBOX`, et le bon coffre si [Prénom] en a plusieurs.
- Essai : clipper une page, vérifier qu'elle arrive dans `0 INBOX/`.

## Idées en mobilité (Obsidian Mobile et dictée, sans script)

- Dans Obsidian Mobile, réglages, Fichiers et liens : emplacement par défaut des nouvelles notes = le dossier `0 INBOX`.
- Le coffre doit être synchronisé entre l'ordinateur et le téléphone (Obsidian Sync, iCloud).
- Une idée va dans la note du jour ou dans une nouvelle note de `0 INBOX/`, dictée plutôt que tapée : la dictée du clavier suffit, Superwhisper, Wispr Flow ou la dictée de Granola donnent un texte plus propre. Avec Granola, une note vocale arrive comme une réunion.
- Essai : une note créée sur le téléphone apparaît dans `0 INBOX/` sur l'ordinateur.

## Messages et mails (rien à capter)

Ils restent dans leur messagerie : les copier tous noierait le coffre. Son IA les lit en direct une fois l'outil connecté (`@connect-tool`), et en semaine 3 ses agents proactifs les lisent pour lui. Un message important (une décision, un accord, un brief) : il en copie l'essentiel dans une note de `0 INBOX/`.

## Routine de l'IA (sans plugin ni script)

Pour un outil sans plugin, quand [Prénom] ne peut pas lancer de script (ordinateur du travail) : connecte l'outil à son IA (`@connect-tool`, MCP ou CLI), puis ajoute une consigne de capture au début de la tâche du soir de `planification.md` (« Le tri du soir »), une seule tâche pour les deux :

```
Avant le tri : va chercher dans <outil> ce qui est nouveau depuis 3 jours et crée une note par élément dans Second Cerveau/0 INBOX/ (frontmatter source: <outil>, source_id: <identifiant>). Un élément dont le source_id existe déjà dans le coffre ne se recrée pas.
```

Pour Granola sans plan Business, c'est déjà prévu dans `@inbox-processor`. Teste la consigne une fois à la main avant de la planifier. C'est l'option la plus chère (tokens) : à remplacer par un plugin ou un capteur dès que possible.

## Variante : le coffre est dans iCloud Drive

Les scripts trouvent l'inbox à partir de leur propre emplacement. Si le coffre est dans iCloud Drive et que macOS bloque l'accès (« Operation not permitted »), ou si iCloud décharge les scripts du disque, copie le dossier `4 TOOLS/capteurs/` dans `~/.local/share/second-cerveau/capteurs/` et ajoute dans chaque `.env` le chemin complet de l'inbox :

```
INBOX_DIR=<chemin complet du coffre>/0 INBOX
```

Les tâches planifiées pointent alors vers la copie. Après une mise à jour des scripts dans le coffre, recopie-les.
