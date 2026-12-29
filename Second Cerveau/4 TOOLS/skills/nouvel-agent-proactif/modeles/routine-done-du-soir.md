# Routine : /done du soir

À créer avec `create_routine` : `agentId` de l'agent, `name: "/done du soir"`, `schedule: {kind: "daily", time: "22:00"}`, `runIn: "thread"`, `missedPolicy: "run-once"`. L'instruction est le texte entre les lignes `---`, rempli avec des chemins absolus. Pour l'agent principal, qui n'a pas de mandat, retire le mandat et la note, et ajoute : « Range chaque sujet dans la note de son projet ou de sa casquette. »

---

/done du soir, en mode agent : personne ne lit, ne pose aucune question.

Si ce n'est pas déjà dans ton contexte, lis [WORKSPACE]/AGENTS.md, ton mandat [DOSSIER]/mandat.md et ta note de contexte [NOTE]. Puis applique le skill [WORKSPACE]/Second Cerveau/4 TOOLS/skills/done/SKILL.md en mode agent sur la journée : tes conversations des dernières 24 h (openbot.history_search avec after « 24h », puis openbot.history_read) et les notes ajoutées ou modifiées aujourd'hui.

Rien de neuf : n'écris rien et termine par openbot.routine_no_update.

---
