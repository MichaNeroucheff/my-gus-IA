---
name: de-ai-ify
description: Supprimer les patterns IA et restaurer une voix humaine
---

# De-AI-ify : Rendre un texte humain

Supprime les patterns typiques de l'IA et restaure une voix naturelle et humaine.

Le texte à traiter : le fichier ou le texte que l'utilisateur donne dans sa demande. Rien n'est donné : demande-le.

## Ce qui est supprimé

### 1. Transitions mécaniques
- "De plus," "Par ailleurs," "En outre," "Néanmoins"
- Abus de "Cependant" et "Toutefois"
- "Bien que X, Y" en ouverture systématique

### 2. Clichés IA
- "Dans un monde en constante évolution"
- "Force est de constater"
- "Il convient de souligner"
- "Exploiter le potentiel de"
- "Tirer parti de"

### 3. Langue de bois
- "Il est important de noter que"
- "Il convient de mentionner"
- Quantificateurs vagues : "divers," "nombreux," "multiples"
- "En effet" utilisé comme béquille

### 4. Jargon corporate
- "optimiser" → "améliorer"
- "implémenter" → "mettre en place"
- "capitaliser sur" → "utiliser"
- "synergie" → collaboration / lien
- "scalable" → qui peut grandir

### 5. Patterns robotiques
- Questions rhétoriques suivies de leur réponse immédiate
- Structures parallèles obsessives
- Toujours exactement 3 exemples
- Annonce de ce qu'on va dire avant de le dire
- Conclusions qui résument exactement ce qui vient d'être dit

## Ce qui est ajouté

### Voix naturelle
- Longueurs de phrases variées
- Ton conversationnel
- Affirmations directes
- Exemples concrets et spécifiques

### Rythme humain
- Transitions naturelles (ou pas de transition du tout)
- Assertions confiantes
- Perspective personnelle
- Formulations authentiques

## Process

1. **Lire le texte original** en entier
2. **Appliquer la dé-AI-ification**, sans changer le sens ni ajouter de fait
3. **Rendre le résultat** :
   - texte collé dans la conversation : la version humanisée dans la conversation, aucun fichier écrit ;
   - fichier : une copie à côté de l'original, même nom avec le suffixe `-HUMAN` (ex. `Article-HUMAN.md`). L'original n'est jamais modifié. La copie existe déjà : demande s'il faut la remplacer ou ajouter un numéro.
4. **Fournir un changelog des modifications**

## Output

Tu obtiens :
- La version humanisée (dans la conversation, ou dans la copie `-HUMAN`)
- Un changelog montrant ce qui a été modifié
- Une liste des endroits qui pourraient bénéficier d'exemples concrets

## Exemples de transformations

**Avant (IA) :** "Dans un monde où l'intelligence artificielle ne cesse de se développer, il est crucial de comprendre que tirer parti de l'IA de manière efficace ne se résume pas à utiliser la technologie la plus avancée. Il s'agit d'exploiter son potentiel transformateur pour débloquer des opportunités sans précédent."

**Après (humain) :** "L'IA marche mieux quand tu l'utilises pour des tâches précises. Concentre-toi sur ce qu'elle fait bien : écrire du code, analyser des données, répondre à des questions."
