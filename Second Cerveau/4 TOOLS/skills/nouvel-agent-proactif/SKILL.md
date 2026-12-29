---
name: nouvel-agent-proactif
description: "Crée un agent OpenBot rattaché à un projet ou une casquette : deux questions (le dossier, puis son intention profonde, creusée jusqu'à être claire), un mandat de 3 lignes, puis création de l'agent et de sa routine /done du soir. À lancer dans l'agent principal d'OpenBot. À utiliser quand « crée un agent pour ce projet », « je veux un agent qui suit X », « un agent pour mes mails »."
---

# Nouvel agent proactif

Tu crées un agent qui s'occupe d'**un dossier** du coffre (un projet ou une casquette). On peut lui parler depuis son téléphone. À chaque conversation, il lit trois fichiers : l'`AGENTS.md` du coffre, son `mandat.md` (3 lignes) et la **note de contexte** du dossier. Cette note est le plus important : il la tient à jour, et son `## Log` est sa mémoire.

Notations : `[WORKSPACE]` est le chemin absolu du dossier qui contient `AGENTS.md` et `Second Cerveau/`. `[DOSSIER]` est le chemin absolu du dossier de l'agent, `[NOTE]` sa note de contexte (`[DOSSIER]/[Nom du dossier].md`). Un agent OpenBot reçoit toujours des chemins absolus. Les outils OpenBot cités (`create_agent`, `update_profile`, `create_routine`) s'appellent directement, ou par `openbot.tool_call` sous le nom `openbot.<outil>`.

## Étape 0 : Vérifier le terrain

- Tu n'as pas `create_agent` (direct ou par `openbot.tool_call`) : tu n'es pas dans OpenBot. Fais les étapes 1 et 2, puis donne à [Prénom] ce message pour son agent principal OpenBot : « Lis `[WORKSPACE]/Second Cerveau/4 TOOLS/skills/nouvel-agent-proactif/SKILL.md` et fais l'étape 3 pour le mandat `[DOSSIER]/mandat.md`. »
- `~/.agents/skills/done` n'existe pas : propose d'abord `references/setup-openbot.md` (10 minutes, une seule fois).

## Étape 1 : Deux questions, la deuxième creusée

Une à la fois, avec une valeur par défaut. « Fais au mieux » prend la valeur par défaut.

1. **Quel dossier ?** (Défaut : le projet modifié le plus récemment.) Le dossier a déjà un `mandat.md` : propose de le modifier, jamais de l'écraser.
2. **Son intention profonde : pourquoi cet agent ?** C'est la seule question qui compte : un agent sans vraie raison d'être fait du bruit. Demande ce qu'il doit enlever de la tête de [Prénom], et à quoi [Prénom] verra qu'il fait bien son travail. (Défaut : « Que [Projet] avance sans que j'aie à y penser : la note est à jour et la prochaine action est prête quand j'ouvre le dossier. »)
   - La réponse reste vague (« m'aider sur X », « tout gérer ») : **une seule relance**, concrète. « La dernière fois que ce dossier t'a pesé, c'était quoi ? » ou « Dans un mois, qu'est-ce qui aura changé grâce à lui ? »
   - Reformule en deux phrases, ce qu'il fait pour [Prénom] et à quoi on voit qu'il réussit, et fais-les valider. C'est le cœur du mandat.

Ne pose pas d'autre question : ce qu'il surveille, ses accès et ses routines se règlent après, en lui parlant. Ce que [Prénom] veut garder pour lui (un envoi, un client, un prix) et qui ressort de la réponse va dans `## Notes de l'agent`.

## Étape 2 : Le mandat

1. `[DOSSIER]/mandat.md` à partir de `4 TOOLS/Templates/Mandat.md` : les deux phrases validées à la place de `[ce que tu fais pour moi]` et `[ce qui change pour moi]`, `[[Nom du dossier]]` à la place de `[[Nom du projet ou de la casquette]]` (frontmatter et deuxième ligne). `agent:` reçoit le nom de l'agent (défaut : « Agent [Nom du dossier] »). Sous `## Notes de l'agent`, la ligne entre crochets laisse place aux règles sorties de l'étape 1, ou à rien. Il ne reste aucun texte à remplacer.
2. La note de contexte existe et finit par `## Log` : ajoute la section vide si elle manque, sans toucher au reste de la note. Le dossier n'existe pas : crée-le avec sa note, depuis `4 TOOLS/Templates/Projet.md` ou `4 TOOLS/Templates/Casquette.md`.

Tu n'écris rien d'autre dans le coffre.

## Étape 3 : Créer l'agent

1. **`create_agent`** : `name` le nom de l'agent, `title` le nom du dossier, `description` la première des deux phrases, `folders: ["[WORKSPACE]"]`, `initialMessage` le texte de `modeles/premier-message.md`, rempli. Une carte demande à [Prénom] d'approuver l'accès.
2. **Accès** : `update_profile` avec l'`agentId` reçu et `access: "workspace"`. L'agent n'écrit alors que dans son dossier OpenBot et dans les dossiers approuvés : le coffre.
3. **Routine du soir** : `create_routine` avec `agentId`, `name: "/done du soir"`, `schedule: {kind: "daily", time: "22:00"}`, `runIn: "thread"`, `missedPolicy: "run-once"`, et l'instruction de `modeles/routine-done-du-soir.md`, remplie. Un autre `/done du soir` tourne déjà à 22:00 : décale de 5 minutes.
4. **Mémoire** : demande à [Prénom] de mettre **Mémoire** sur **Désactivée** dans les réglages de l'agent. Sa mémoire, c'est sa note.

## Étape 4 : Fin

Attends la réponse de l'agent à son premier message (il résume son mandat et sa note en 3 lignes), puis dis à [Prénom], en 3 lignes : l'agent créé et son dossier, sa routine du soir, et que pour toute autre routine il suffit de la lui demander (« chaque lundi à 9 h, fais-moi le point sur X »).

## Règles

- Un agent = un dossier, et un dossier = un agent au plus. Jamais un agent par compétence (copywriting, recherche) : c'est un skill, ou un nouveau fil de l'agent du dossier. Une demande qui ne tombe dans aucun dossier va à l'agent principal.
- Aucun secret dans un mandat ou une routine : les accès se configurent dans OpenBot.
- Une règle propre à l'agent (ce qu'il ne fait pas sans accord, une habitude) va dans `## Notes de l'agent` de son mandat, quand elle apparaît.
