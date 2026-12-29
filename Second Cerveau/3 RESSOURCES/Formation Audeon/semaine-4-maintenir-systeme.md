## Ton système est vivant

Tu as maintenant un système complet : vault Obsidian, serveur IA, automatisations n8n. Mais un système qui n'évolue pas meurt.

Cette leçon te donne les routines pour maintenir ton système en bonne santé.

---

## Les 3 niveaux de maintenance

  
    Quotidien : 2 min
    Le contexte
    Utilise `done` en fin de session. L'IA se souvient.
  
  
    Hebdomadaire : 15 min
    Les commandes
    `inbox-processor` pour traiter ce qui s'accumule. Revue rapide.
  
  
    Mensuel : 30 min
    Le système
    Automatisations actives ? Process à jour ? Nouveaux process à documenter ?
  

### 1. Quotidien : Le contexte

Ton IA est aussi bonne que le contexte que tu lui donnes. Si ton contexte est obsolète, tes réponses le seront aussi.

**Ce qui doit rester à jour :**
- Ta phase de vie actuelle (focus, priorités)
- Tes projets actifs
- Tes casquettes et leurs évolutions

### 2. Hebdomadaire : Les commandes

Utilise les commandes de ton vault pour structurer ta réflexion :

- `inbox-processor` pour traiter ce qui s'accumule.
- `done` en fin de session pour mettre à jour ton contexte.

### 3. Mensuel : Le système lui-même

- Tes automatisations tournent-elles encore ?
- Tes process ont-ils évolué ?
- Faut-il documenter de nouveaux process ?
- Un `clean-context` sur un dossier dont tu es responsable (voir plus bas)

---

## Le skill `done`

À la fin de chaque session, lance le skill `done`. Dans OpenCode V2, tape `@done`, sélectionne le skill, puis envoie ta demande. Pour Claude Code, suis sa procédure de lancement.

**Ce que fait `done` :**
1. Résume ce qui a été fait pendant la session
2. Met à jour les notes de contexte pertinentes
3. Ajoute une entrée au log de session dans la daily note de ta phase de vie active
4. Prépare le contexte pour la prochaine session

**Exemple d'utilisation :**

```
> @done (skill sélectionné)

L'IA va se demander :
- Qu'est-ce qui a été accompli ?
- Quels fichiers ont été modifiés ?
- Quoi retenir pour la prochaine fois ?

Puis elle met à jour automatiquement :
- La daily note de ta phase de vie active, avec le log de session
- Les notes de contexte des projets touchés
```

C'est ce qui permet à l'IA de "se souvenir" entre les sessions.

---

## Les phases de vie

Le système de phases de vie est le cœur de ton journaling. Chaque phase a :
- Une **intention** (ce sur quoi tu te concentres)
- Des **notes hebdomadaires** (réflexions, avancées)
- Un **bilan** (à la fin de la phase)

### Structure d'une phase

```
2 CASQUETTES/Sur ma vie/Life Phases/
└── 18 Back to maths/
    ├── 18 Intention.md      # L'intention de la phase
    ├── 18 Bilan.md          # Bilan de fin de phase
    ├── 2026-05-12.md        # Daily note et log des sessions IA
    ├── 2026-W02.md          # Notes hebdomadaires
    └── 2026-W03.md
```

### Changer de phase : `new-life-phase`

Quand ta vie change de focus (nouveau job, nouveau projet majeur, déménagement...), lance `new-life-phase`. Dans OpenCode V2, tape `@new-life-phase`, sélectionne le skill, ajoute le nom de la nouvelle phase, puis envoie.

**Ce que fait la commande :**

1. **Clôture la phase actuelle**
   - Crée le bilan avec toi (rétrospective guidée)
   - Marque l'intention comme "completed"

2. **Ouvre la nouvelle phase**
   - Crée le nouveau dossier numéroté
   - Crée l'intention (tu la remplis ensemble)
   - Configure les plugins Obsidian (daily notes, calendar)

3. **Met à jour le contexte global**
   - Le fichier AGENTS.md reflète ta nouvelle phase

---

## Vérifier ses contextes

Régulièrement, vérifie que tes fichiers de contexte sont à jour.

### Le fichier principal : AGENTS.md

C'est le fichier que ton IA lit en premier. Il doit contenir :
- Qui tu es (résumé)
- Ta situation actuelle (phase de vie, focus)
- Tes projets actifs
- Tes casquettes

**Pour le mettre à jour :**

```
> Mets à jour mon AGENTS.md avec ma situation actuelle
```

### Les contextes de casquettes

Chaque casquette a sa propre note dans `2 CASQUETTES/`. Vérifie qu'elles reflètent :
- L'état actuel de cette casquette
- Les projets liés
- Les process documentés

### Les contextes de projets

Dans `1 PROJETS/`, chaque projet actif devrait avoir :
- Son état d'avancement
- Les prochaines étapes
- Les blocages éventuels

---

## `clean-context` : nettoyer un dossier de contexte

C'est le skill de la maintenance mensuelle. Là où `done` entretient ton contexte au fil de l'eau, `clean-context` fait le grand nettoyage d'un dossier entier.

**Comment ça marche :** dans OpenCode V2, tape `@clean-context`, sélectionne le skill, ajoute le dossier visé (un projet, une casquette), puis envoie. L'IA :

1. **Lit toutes les notes** du dossier et recompose l'état réel : ce qui ressort vraiment comme direction actuelle, au-delà des notes qui traînent
2. **Analyse sur 5 axes** : les contradictions entre notes, les répétitions, ce qui est obsolète, ce qui est à améliorer, ce qui est mal rangé
3. **Propose un plan** que tu valides action par action (fusionner, archiver, déplacer, réécrire)
4. **Exécute** les actions validées
5. **Logue** l'opération dans la daily note

**Fréquence :** une fois par mois par dossier dont tu es responsable. Ou dès le signal d'alerte : l'IA raconte n'importe quoi sur un dossier ? C'est que le contexte contient du contradictoire. Lance `clean-context` dessus.

**Deux profils, deux façons de l'utiliser :**

  
    Profil relax
    Au signal
    Tu lances clean-context quand l'IA commence à raconter n'importe quoi sur un dossier. Réactif, zéro charge mentale.
  
  
    Profil obsessionnel
    Planifié
    Un passage mensuel programmé sur chaque dossier dont tu es responsable. Le contexte ne dérive jamais.
  

Les deux marchent. Choisis celui qui correspond à ton tempérament, l'important est que le nettoyage ait lieu.

---

## Routine recommandée

### Chaque jour (2 min)
- Utilise `done` à la fin de tes sessions IA

### Chaque mois (30 min)
- Parcours tes automatisations n8n
- Lance `clean-context` sur un dossier dont tu es responsable
- Mets à jour les contextes obsolètes
- Documente les nouveaux process qui ont émergé

### À chaque changement majeur
- `new-life-phase` si ton focus change significativement
- Mets à jour AGENTS.md si ta situation évolue

---

## Les signaux d'alerte

  Ton système a besoin de maintenance si :
  
    
      ⚠
      L'IA te pose des questions dont elle devrait connaître la réponse
    
    
      ⚠
      Tes automatisations échouent silencieusement
    
    
      ⚠
      Tu retrouves des infos obsolètes dans tes notes
    
    
      ⚠
      Tu n'utilises plus certaines commandes que tu avais créées
    
  

---

## Checklist