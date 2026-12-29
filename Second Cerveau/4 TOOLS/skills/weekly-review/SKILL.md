---
name: weekly-review
description: "Weekly review : bilan de la semaine écoulée, carry-forward des tâches non complétées, intentions transverses, et répartition de la semaine suivante jour par jour."
---

# Weekly Review

Bilan de la semaine, carry-forward des tâches non complétées, intentions transverses, et planification de la semaine suivante répartie par jour. Pas d'organisation par type d'énergie : on reste sur une vue jour par jour, plus simple à tenir.

## Process

### Étape 1 : Lire le contexte
Lis `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md` pour comprendre l'utilisateur. Lis aussi les daily notes de la semaine dans la phase active pour avoir le contexte des sessions récentes.

### Étape 2 : Détecter la phase active et les semaines
Du vendredi au dimanche, on planifie la semaine qui commence lundi ; du lundi au jeudi, la semaine en cours. La semaine écoulée est celle d'avant.
```bash
PHASE_DIR=$(ls -d "Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/"*/ 2>/dev/null | sort -V | tail -1)
PHASE_NAME=$(basename "$PHASE_DIR")
jours() { date -v"$1"d "+$2" 2>/dev/null || date -d "$1 days" "+$2"; }   # macOS, puis Linux
DOW=$(date +%u)   # 1 = lundi, 7 = dimanche
if [ "$DOW" -ge 5 ]; then DECALAGE=$((8 - DOW)); else DECALAGE=0; fi
NEXT_WEEK=$(jours "+$DECALAGE" %G-W%V)
PREV_WEEK=$(jours "$((DECALAGE - 7))" %G-W%V)
echo "Phase: $PHASE_NAME | Semaine planifiée: $NEXT_WEEK | Écoulée: $PREV_WEEK"
```
`%G-W%V` est la semaine ISO : le 1er janvier 2027 tombe dans `2026-W53`, pas dans `2027-W53`.

### Étape 3 : Carry-forward des tâches non complétées
Lire la weekly note de la semaine écoulée (`$PREV_WEEK.md`) dans la phase active (ou, si elle n'y est pas, dans la phase précédente). Extraire toutes les lignes `- [ ]` (tâches non complétées). Les garder pour ré-injection dans la nouvelle note. Si la note précédente n'existe pas, passer cette étape.

### Étape 4 : Scanner l'activité de la semaine
```bash
find . -type f -name "*.md" -mtime -7 2>/dev/null | grep -v ".git" | head -50
```
Scanner en particulier les dossiers `Second Cerveau/1 PROJETS/`, `Second Cerveau/2 CASQUETTES/`, `Second Cerveau/0 INBOX/`. Présenter un résumé rapide de ce qui a bougé cette semaine. Repérer au passage les tâches ouvertes ou évoquées dans les fichiers modifiés.

**Agents proactifs.** S'il y a des agents (des `mandat.md` dans les dossiers), relis les lignes `## Ce qui s'est passé sans toi` des daily notes de la semaine. Pour chaque agent, résume en une ligne ce qu'il a fait et pose la question : on garde, on ajuste (son mandat, une routine), ou on l'arrête ? Un agent resté muet toute la semaine passe en premier. Tu ne modifies ni mandat ni routine : l'utilisateur le demande à l'agent lui-même.

### Étape 5 : Brain dump
Poser la question :
> Comment s'est passée ta semaine ? Qu'est-ce qui a avancé, qu'est-ce qui a bloqué, qu'est-ce qui a émergé ?

Attendre la réponse libre (l'utilisateur peut parler avec SuperWhisper). Extraire les éléments clés : avancées, blocages, émergences, et les nouvelles tâches qui en découlent.

### Étape 6 : Intentions transverses
Demander :
> Quelles sont tes 2-3 intentions transverses pour la semaine ? (les fils rouges qui traversent la semaine, pas liés à un jour précis)

Ces intentions vont en haut de la note, dans la section "Transverse / Intentions".

### Étape 7 : Répartir les tâches par jour
Répartir TOUTES les tâches sur les jours de la semaine (Lundi à Dimanche) : les tâches carry-forward (étape 3), les nouvelles issues du brain dump (étape 5), et les tâches repérées dans les fichiers modifiés (étape 4).

Pour chaque jour :
- Lister les tâches en `- [ ]`.
- Grouper par projet avec un sous-titre `### [[Projet]]` quand plusieurs tâches d'un même projet se suivent, sinon lister directement.
- Une tâche peut apparaître sur plusieurs jours si elle s'étale (par exemple "Avancer sur [[Projet X]]" du mardi au jeudi).

Présenter la répartition proposée.

### Étape 8 : Coaching d'alignement
Relire l'intention de la phase active (`<phase>/* Intention.md`) et les notes des projets cités dans la répartition, sans poser de question. Répondre court :
- **Aligné** : ce qui dans la semaine fait avancer les objectifs de la phase.
- **Absent ou en dérive** : objectif de la phase sans aucune tâche cette semaine, tâche reportée deux semaines de suite, tâche rattachée à rien.
- **Suggestion** : un ou deux ajustements concrets, au plus. L'utilisateur décide.

Pas de compliment, pas de reformulation flatteuse. Attendre la validation ou les corrections de la répartition avant de générer la note.

### Étape 9 : Générer la weekly note
Écris `$NEXT_WEEK.md` dans la phase active. Elle n'existe pas : crée-la avec ce format. Elle existe déjà (ouverte avec le plugin Calendar, ou commencée à la main) : complète-la avec ce format sans effacer ni réécrire ce qui y est déjà ; une tâche déjà présente ne se duplique pas.

```markdown
---
type: weekly
week: YYYY-WXX
phase: "[Phase name]"
---
# YYYY-WXX (DD-DD mon)

## Transverse / Intentions
- [Intention 1]
- [Intention 2]

## Lundi
### [[Projet]]
- [ ] Tâche

## Mardi
- [ ] Tâche

## Mercredi
- [ ] Tâche

## Jeudi
- [ ] Tâche

## Vendredi
- [ ] Tâche

## Samedi
- [ ] Tâche

## Dimanche
- [ ] Tâche
```

Les intentions transverses viennent de l'étape 6. La répartition par jour vient des étapes 7 et 8, validée. Le brain dump (étape 5) sert à extraire tâches et intentions, il n'est pas recopié tel quel dans la note.

C'est la seule note que ce skill écrit : la weekly note écoulée, les notes de projet, `Moi.md` et l'intention de la phase ne bougent pas. Un point à y reporter se propose dans la confirmation.

### Étape 10 : Confirmation
Afficher un résumé : nombre de tâches carry-forward, intentions transverses retenues, nombre de tâches par jour, et les tâches prioritaires de la semaine.

## Output Style
- En français
- Concis, pas de blabla
- Interactif (attendre les réponses)
- Pas d'emojis
- Pas d'em-dash
