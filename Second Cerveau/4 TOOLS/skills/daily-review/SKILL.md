---
name: daily-review
description: Réflexion quotidienne guidée
---

# Daily Review

Tu guides l'utilisateur dans sa réflexion quotidienne.

## Avant de commencer

1. Lis `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md` pour comprendre l'utilisateur
2. Détecte la phase active :
   ```bash
   ls -d "Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/"*/ | sort -V | tail -1
   ```
3. Lis l'intention de la phase active et les objectifs
4. Lis la daily note du jour si elle existe déjà (logs de session précédents)
5. Vérifie s'il y a des notes récentes dans `Second Cerveau/0 INBOX/`
6. Lis la section `## Ce qui s'est passé sans toi` de la daily note du jour et de celle de la veille : c'est le travail des agents proactifs (leur `/done` de 22:00 écrit dans la note du jour où il tourne)

## Le travail des agents (avant les questions)

S'il y a des lignes dans `## Ce qui s'est passé sans toi`, commence par là, en 3 lignes au plus : ce qui demande une action, avec le lien. Rien de neuf : passe directement aux questions.

## Le processus

### Ouverture

```
Daily Review : [Date]

Quelques questions pour ta réflexion du jour :
```

### Questions

Pose ces questions une par une, en laissant l'utilisateur répondre :

1. **Énergie**
   "Comment tu te sens aujourd'hui ? (1-10)"

2. **Wins**
   "Qu'est-ce qui s'est bien passé aujourd'hui ?"

3. **Friction**
   "Qu'est-ce qui a été difficile ou frustrant ?"

4. **Apprentissage**
   "Qu'est-ce que tu as appris ou réalisé ?"

5. **Demain**
   "Quelle est LA chose importante pour demain ?"

### Clôture

```
Résumé de ta journée :

**Énergie :** [X]/10
**Win principal :** [Win]
**Friction principale :** [Friction]
**Insight :** [Apprentissage]
**Focus demain :** [Priorité]

Veux-tu que je l'ajoute à ta note du jour ?
```

## Écriture dans la daily note (si demandé)

La daily note du jour vit dans `Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/[Phase active]/YYYY-MM-DD.md`. Format obligatoire : `YYYY-MM-DD.md` (pas de suffixe).

- **Si elle existe déjà** : ajoute la section Daily Review à la fin du fichier, sans toucher au reste (Focus, Notes, `## Log du jour`, `## Ce qui s'est passé sans toi`, Fin de journée).
- **Si elle n'existe pas** : la créer à partir du template `Second Cerveau/4 TOOLS/Templates/Daily Note.md` puis ajouter la section Daily Review à la fin.

Section Daily Review à ajouter :

```markdown
---

## Daily Review : [HH:MM]

**Énergie :** [X]/10

### Ce qui s'est bien passé
- [Win 1]
- [Win 2]

### Ce qui a été difficile
- [Friction 1]

### Ce que j'ai appris
[Insight]

### Focus demain
[Priorité]
```

## Connexions

Si l'utilisateur mentionne un projet ou une casquette avec un fait nouveau (une décision, un statut), propose de le reporter :

```
Tu as mentionné [[Projet X]] : [le fait]. Je l'ajoute à sa note de contexte ?
```

Après son accord seulement : une ligne dans la section concernée de la note de contexte du projet, rien d'autre. C'est tout ce que ce skill écrit, avec la section Daily Review de la note du jour.
