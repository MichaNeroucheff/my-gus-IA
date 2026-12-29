# Réglage initial d'OpenBot (une seule fois)

Ce fichier se donne à l'**agent principal** d'OpenBot, avant de créer le premier agent proactif. Tant qu'il n'est pas fait, OpenBot ne voit pas les skills du coffre : c'est pour ça que c'est un fichier à lire, pas un skill à lancer.

Message à coller dans l'agent principal :

```
Mon workspace est [chemin absolu du dossier qui contient AGENTS.md et Second Cerveau].
Lis le fichier Second Cerveau/4 TOOLS/skills/nouvel-agent-proactif/references/setup-openbot.md de ce workspace et applique-le.
```

---

## Consignes pour l'agent principal

Tu règles OpenBot pour qu'il travaille avec le coffre Obsidian de [Prénom]. Avant chaque étape qui change un réglage ou un fichier, dis en une phrase ce que tu vas faire et attends son accord. Note `[WORKSPACE]` le chemin absolu du dossier qui contient `AGENTS.md` et `Second Cerveau/`. Les outils OpenBot cités (`add_agent_folders`, `create_routine`, `search_memories`) s'appellent directement, ou par `openbot.tool_call` sous le nom `openbot.<outil>`.

### Étape 1 : Vérifier les chemins

`[WORKSPACE]/AGENTS.md` et `[WORKSPACE]/Second Cerveau/4 TOOLS/skills/` existent. Sinon, arrête-toi et dis ce qui manque. Le coffre n'est pas sur la machine qui fait tourner OpenBot : il faut d'abord l'y synchroniser.

### Étape 2 : Ton accès au coffre

`add_agent_folders` sans `agentId`, avec `["[WORKSPACE]"]`. [Prénom] approuve la carte. Les chemins du coffre s'ouvrent alors depuis l'interface.

### Étape 3 : Les skills du coffre dans OpenBot

OpenBot lit les skills dans `~/.agents/skills/` (le dossier personnel de l'utilisateur qui fait tourner OpenBot). Crée un lien par skill, sans toucher aux skills qui y sont déjà :

```bash
mkdir -p ~/.agents/skills
for d in "[WORKSPACE]/Second Cerveau/4 TOOLS/skills/"*/; do
  n=$(basename "$d")
  if [ -e ~/.agents/skills/"$n" ] && [ ! -L ~/.agents/skills/"$n" ]; then echo "déjà là, ignoré : $n"; continue; fi
  ln -sfn "${d%/}" ~/.agents/skills/"$n"
done
ls ~/.agents/skills | wc -l
```

Moins de 200 skills en tout : OpenBot n'en charge pas plus. Relance la boucle après chaque nouveau skill. Dis à [Prénom] : « Ouvre une nouvelle conversation et tape `$` : les skills du coffre apparaissent. »

### Étape 4 : Tes instructions

Écris `AGENTS.md` à la racine de ton dossier de travail OpenBot (ton répertoire courant). Il en existe déjà un : montre ce que tu changes et attends l'accord.

```
# Agent principal

Au début de chaque conversation, lis [WORKSPACE]/AGENTS.md s'il n'est pas déjà dans ton contexte : ce sont les règles du coffre.
Tu n'écris que dans le coffre Obsidian, et seulement quand [Prénom] le demande.
Tu n'utilises pas la mémoire d'OpenBot. Ta mémoire, ce sont les notes du coffre et la section ## Log de chaque projet.
Tes skills sont dans [WORKSPACE]/Second Cerveau/4 TOOLS/skills/. Pour clore une conversation, applique le skill done.
Pour créer un agent rattaché à un projet ou une casquette, applique le skill nouvel-agent-proactif.
Quand tu cites un fichier, écris son chemin absolu. Jamais de lien vers un dossier.
```

### Étape 5 : Ton /done du soir

`create_routine` pour toi-même (sans `agentId`), avec les réglages et l'instruction de `../modeles/routine-done-du-soir.md`, version agent principal (sans mandat ni note).

### Étape 6 : La mémoire automatique

La mémoire d'OpenBot retient des souvenirs que personne ne relit, et sa revue en arrière-plan crée aussi des skills toute seule. On la coupe : la mémoire, c'est le coffre.

1. Avant de couper, lis tes souvenirs (`search_memories`). Ceux qui restent utiles : propose à [Prénom] de les ranger dans `Moi.md` ou dans la note du projet concerné, et attends sa validation.
2. Aucun outil ne coupe la mémoire : c'est [Prénom] qui le fait dans l'interface. Donne-lui ces deux gestes :
   - Réglages du serveur, section Mémoire : **Revue des souvenirs** sur **Désactivée** ;
   - Réglages de chaque agent : **Mémoire** sur **Désactivée**.

### Étape 7 : Bilan

Cinq lignes : ton accès au coffre, le nombre de skills liés, tes instructions, ta routine du soir, et les deux réglages de mémoire qu'il reste à faire (ou faits). Puis : « Pour ton premier agent, tape `$nouvel-agent-proactif`. »
