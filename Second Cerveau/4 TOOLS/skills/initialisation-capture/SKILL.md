---
name: initialisation-capture
description: "Mettre en place la capture du second cerveau : pour chaque source de l'utilisateur (réunions, lectures, idées, pages web, fichiers), trouver le moyen le plus simple de faire arriver les nouveautés dans 0 INBOX (plugin ou réglage d'une app, script capteur planifié, ou routine de l'IA), puis tester que ça arrive bien. À utiliser quand « installe ma capture », « connecte Granola (ou Readwise, Fathom) à mon inbox », « mes réunions n'arrivent pas dans Obsidian », « répare granola », ou après une note « connexion à refaire » dans l'inbox."
---

# Initialisation de la capture

But : tout ce que [Prénom] entend, lit et note arrive seul dans `0 INBOX/`, puis `@inbox-processor` le range. Tu fais la technique, [Prénom] répond à des questions simples.

Pour chaque source, prends **le chemin le plus simple qui marche chez lui**. Trois façons de relier une source à l'inbox, dans cet ordre :
1. **Un plugin Obsidian ou un réglage de l'app** (Readwise, Web Clipper, Obsidian Mobile) ;
2. **Un capteur** : un script de `capteurs/`, planifié toutes les 15 minutes, quand l'outil n'a pas de plugin (Fathom) ;
3. **Une routine de son IA**, en dernier recours, quand il ne peut pas lancer de script (ordinateur du travail) : l'outil est connecté à son IA (`@connect-tool`), qui va chercher les nouveautés chaque soir. Ça consomme des tokens.

Ressources (dossier `Second Cerveau/4 TOOLS/`) :
- `skills/initialisation-capture/references/sources.md` : les options par source et leurs réglages ;
- `capteurs/` : des scripts modèles (Granola, Fathom, Readwise, dossier de dépôt), à tester et adapter ;
- `skills/initialisation-capture/references/planification.md` : comment planifier un script ou une routine (Mac, Windows, Linux).

**Où tu écris.** Dans le coffre : les notes qui arrivent dans `0 INBOX/`, une ligne par capteur dans `4 TOOLS/Infrastructure.md`, un capteur nouveau ou adapté dans `4 TOOLS/capteurs/`, et la ligne de tri dans le skill `weekly-review` s'il la veut. Rien d'autre. Hors du coffre : les fichiers `.env`, les tâches planifiées, les journaux.

## 1. Les sources, une question à la fois

« Tes réunions, tu les enregistres avec quoi ? », « Ce que tu lis, tu le surlignes où ? », « Une idée dehors, tu la notes où ? », « Des PDF, scans ou vocaux à garder ? », « Des pages web ? », « Une situation où tu ne sais pas comment noter (sport, voiture) ? ». Puis récapitule : une ligne par source, avec l'option choisie dans `references/sources.md`, et commence par la plus utilisée.

Les messages et les mails restent dans leur outil : rien à capter. Son IA les lit en direct une fois l'outil connecté (`@connect-tool`). Un message important se copie dans une note de `0 INBOX/`.

## 2. Pour chaque source : installer, puis prouver que ça arrive

1. **Installe l'option retenue** en suivant `references/sources.md`. Les menus des apps changent : si l'écran ne correspond pas, cherche la documentation à jour.
2. **Une clé ou un token** : dans un fichier `~/.config/second-cerveau/<source>.env` (droits 600), hors du coffre. Crée-le à partir du modèle de `references/sources.md`, avec la clé vide, et ouvre-le pour lui (Mac : `open -e <fichier>`, Windows : `notepad <fichier>`) : il colle la clé et enregistre. Jamais dans le coffre, jamais affichée. Vérifie sa présence sans l'afficher (`grep -c '^CLE=.' fichier`). S'il colle la clé dans la conversation, ne la répète pas.
3. **Teste pour de vrai** : un élément récent (une réunion, un surlignage, une page clippée, une note du téléphone) doit apparaître dans `0 INBOX/`. Ouvre-le et demande si le contenu lui va.
4. **Teste le rangement** : déplace cet élément hors de l'inbox, relance la synchro : il ne doit pas revenir. S'il revient, change d'option.
5. **Un script** : essai à blanc (`--dry-run`), premier passage réel, puis planification toutes les 15 minutes avec `references/planification.md`, sur un seul ordinateur. Note-le en une ligne dans `4 TOOLS/Infrastructure.md` (crée le fichier s'il n'existe pas) : script, fréquence, machine, fichier de clé, jamais la clé.

Une source sans option dans `references/sources.md` : un export vers le dossier de dépôt, un capteur écrit sur le modèle de `capteurs/granola.py` (avec `commun.py`), une routine de l'IA (`references/sources.md`, « Routine de l'IA »), ou un copier-coller dans `0 INBOX/`. Dis simplement ce qui est possible.

## 3. Le tri

Trois façons de lancer `@inbox-processor`, à lui de choisir :
1. **À la main**, au moins une fois par semaine : conseillé les premières semaines, on voit ce qui arrive et on ajuste.
2. **À la fin de sa weekly review** : avec son accord, ajoute à la fin des étapes de `4 TOOLS/skills/weekly-review/SKILL.md` une ligne « Termine par inbox-processor s'il reste des notes dans 0 INBOX. »
3. **Automatiquement**, chaque soir, en mode programmé : la tâche `opencode run` de `references/planification.md`, ou, à partir de la semaine 3, une routine de son agent principal OpenBot (« Applique inbox-processor en mode programmé »).

## 4. Bilan

En 4 lignes : chaque source et comment elle arrive, le test passé, ce qui est planifié, et quoi faire si une note « connexion à refaire » apparaît (relancer ce skill : « répare [source] »).

## Réparer un capteur

Lis les 20 dernières lignes de `~/.local/state/second-cerveau/<source>.log` :
- **« refuse la clé » (401/403)** ou **« manquant dans »** : nouvelle clé dans le `.env`, puis `--dry-run`, puis supprime la note « connexion à refaire » de l'inbox ;
- **« réseau indisponible », « la source répond 5xx » ou « ne répond pas correctement »** : rien à faire, le passage suivant rattrape (3 jours en arrière) ;
- **« coffre introuvable »** : les scripts ont été copiés hors du coffre, ou `INBOX_DIR` est mal écrit (`references/sources.md`, « Variante : le coffre est dans iCloud Drive ») ;
- **« le dossier de dépôt doit être hors du coffre »** : choisis un dossier de dépôt hors du coffre ;
- **journal vide ou ancien** : la tâche ne tourne plus, vérifie-la (`planification.md`, « Lister ») ;
- **Mac, « Operation not permitted »** : donner à Python l'accès complet au disque, ou déplacer le dossier hors de Documents, Bureau ou iCloud ;
- **doublons** : le même capteur tourne sur deux ordinateurs, ou un plugin et un script captent la même source : n'en garder qu'un.
