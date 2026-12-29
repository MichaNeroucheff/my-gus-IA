---
name: done
description: "Fin de session : met les notes de contexte à jour là où la situation a changé, élimine toute note plus ancienne qui contredit ce qui est vrai aujourd'hui, ajoute une entrée datée dans le ## Log et une ligne dans la note du jour. Marche aussi en mode agent (le /done du soir d'un agent OpenBot)."
---

# Fin de session

Chemins relatifs au dossier `Second Cerveau/`. Les sections d'une note décrivent **la situation actuelle** ; l'historique vit dans `## Log` (dernière section, entrée la plus récente en haut).

**Mode agent** : personne ne lit en direct (agent OpenBot, ou la consigne dit « mode agent »). Tu ne poses aucune question, tu ne fais aucun rapport, et tu n'écris rien s'il n'y a rien de neuf.

## Étape 1 : Ce qui est vrai maintenant

Une question : **qu'est-ce qui est vrai maintenant et qui n'était pas écrit ce matin ?** Décisions, faits nouveaux (prix, statut, date, personne), préférences sur la façon de travailler, tâches terminées.

La matière :
- la session, ou en mode agent **les conversations du jour** : `openbot.history_search` avec `after: "24h"` (suis le `cursor`), puis `openbot.history_read` sur chaque conversation active ; ignore les routines qui n'ont rien produit ;
- **les notes ajoutées ou modifiées aujourd'hui** : `find . -name '*.md' -newermt "$(date +%F)" -not -path './.obsidian/*'`. Lis celles qui touchent ton sujet (en mode agent, d'abord ton dossier) : une décision prise dans une note compte autant qu'une décision prise en conversation.

Ce qui est déjà dans la première entrée du `## Log` ne se répète pas.

## Étape 2 : Plus aucune note en contradiction

Pour chaque fait nouveau, cherche les notes qui disent encore l'inverse, pas seulement la note du projet : `grep -ril "<mots-clés du sujet>" .` (hors `5 ARCHIVE/`), puis lis les passages trouvés. Exemple : un prix change, toutes les notes qui citent l'ancien prix sont concernées.

Pour chaque note en contradiction, une seule action :
- **Mettre à jour** la ligne fausse (le cas courant) ;
- **Archiver** dans `5 ARCHIVE/` une note entièrement dépassée ;
- **Marquer** en tête une note qu'on garde comme trace : `> Plus à jour : voir [[Note]].`

Objectif : à la fin, aucune note active ne contredit ce qui est vrai aujourd'hui. Sois précis : on corrige la phrase fausse, on ne réécrit pas la note. Ajoutes-tu 2 lignes, retire les 2 lignes périmées. Une note qui ne contredit rien ne se touche pas, même si tu la trouves mal écrite.

Le fait nouveau lui-même va dans **une seule note** : la note principale du projet (`1 PROJETS/[Projet]/[Projet].md`) ou de la casquette (`2 CASQUETTES/[Casquette]/[Casquette].md`) ; info personnelle dans `2 CASQUETTES/Sur ma vie/Moi.md`. **Mode agent** : une préférence sur ta façon de travailler va dans `## Notes de l'agent` de ton `mandat.md`.

## Étape 3 : Log et note du jour

1. **Log**, en haut de `## Log` (créée en fin de note si elle manque), 1 à 3 lignes, une seule entrée par jour et par note :
   ```markdown
   - 2026-12-14 · [Ce qui a été fait, résultat concret]. Décidé : [...]. À faire : [...].
   ```
   **Mode agent** : `(agent)` après la date.
2. **Note du jour** : phase active (`ls -d "2 CASQUETTES/Sur ma vie/Life Phases/"*/ | sort -V | tail -1`), fichier `YYYY-MM-DD.md` (modèle `4 TOOLS/Templates/Daily Note.md`). Une ligne par note touchée, `- [[Projet]] : [en quelques mots]`, dans `## Log du jour` (avant `## Fin de journée`). **Mode agent** : dans `## Ce qui s'est passé sans toi`, en fin de note.
3. **Tâches** : coche `- [x]` les tâches terminées (weekly note de la phase active ou note du projet).

## Étape 4 : Rapport (mode humain)

En 3 lignes : notes retouchées (+N / -M mots), contradictions corrigées, Log et note du jour. **Mode agent** : rien ; dans une routine OpenBot sans rien de neuf, termine par `openbot.routine_no_update`.

## Règles

- Tu n'écris qu'à ces endroits : la note principale du projet ou de la casquette (ou `Moi.md`), avec son `## Log` ; les notes en contradiction (étape 2 : la ligne fausse, le déplacement vers `5 ARCHIVE/` ou la mention en tête) ; la note du jour, dans la seule section indiquée ; les cases cochées de l'étape 3 ; en mode agent, `## Notes de l'agent` de ton mandat.
- Tu ne crées aucune note, sauf la note du jour si elle manque. Tu ne touches ni à `AGENTS.md`, ni aux skills, ni au contenu des notes de `5 ARCHIVE/`.
- Jamais de date ailleurs que dans `## Log` et la note du jour.
- Une note qui dépasse ~500 mots hors Log accumule souvent du journal : quand tu la touches, déplace ses passages datés dans son `## Log`, à leur date (ou retire-les s'ils y sont déjà), sans toucher au reste.
