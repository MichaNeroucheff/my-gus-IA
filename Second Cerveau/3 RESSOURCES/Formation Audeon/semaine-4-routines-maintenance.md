## Pourquoi cette leçon existe

Tu as construit un système complet pendant ces 5 semaines. Mais un système qui n'est pas entretenu meurt — pas en trois jours, mais en dix-huit mois. Sans routines de maintenance, ton vault devient un cimetière de notes, et ton contexte IA perd sa pertinence.

Cette leçon te donne la philosophie et les **rituels concrets** pour que ton système tienne **dix ans**, pas dix-huit mois.

C'est la différence entre un système qui t'amplifie dans la durée et un système qui devient un poids.

---

## Le regard long terme

La première erreur classique : penser ton système comme utilitaire **à l'instant T**. Tu captures ce qui te semble utile *maintenant*. Résultat : dans 18 mois, tu as un cimetière de notes qui étaient pertinentes à *un autre moment* de ta vie.

Le renversement à opérer est simple : **à chaque note, pose-toi la question** :

> « Est-ce que cette note sera encore utile dans 2 ans ? »

Si la réponse est non, c'est une note éphémère. Elle va dans une daily note, pas dans ton contexte long terme.

### Le test des 10 ans

  
    Non maintenable
    100
    notes créées par jour
    Sans tri, sans intention. Dans 10 ans, tu ne t'en sors plus. Masse critique = bruit.
  
  
    Maintenable
    3
    notes à haute valeur, par jour
    Archivées quand les projets se terminent. Redispatchées quand elles servent ailleurs. Dans 10 ans, ça tient encore.
  

La vraie question n'est pas « qu'est-ce que je capture ? ». C'est « comment je fais le **delta entre le bruit et le signal** ? ».

---

## Le piège du wiki personnel

  Règle
  Un wiki personnel exhaustif n'est pas souhaitable. Ce n'est pas maintenable.
  Au-delà d'une masse critique, tout devient bruit. La réponse n'est pas « tout capturer ». C'est **capturer avec intention, et archiver sans hésiter**.

Si tu as l'impression qu'il faut tout écrire, tout noter, tout classifier — tu vas droit dans le mur. Un bon système est un système **opinionated** : il reflète une intention claire, pas une volonté d'exhaustivité.

---

## La weekly review — ton rituel central

C'est **LE** rituel qui fait vivre ton système. Sans lui, tout ce qu'on a construit s'étouffe. Avec lui, ton système reste vivant, pertinent, à jour.

### Les 4 questions du dimanche

  
    Question 1
    Quels projets sont terminés cette semaine ?
    Identifie ce qui est clos. Ce qui n'avance plus. Ce qui n'a plus de raison d'être ouvert.
  
  
    Question 2
    Quelles casquettes sont finies ou à archiver ?
    Une casquette peut mourir. Un rôle peut se terminer. Une responsabilité peut être transmise.
  
  
    Question 3
    Y a-t-il de l'info pertinente pour *ailleurs* ?
    Dans ce que j'archive, y a-t-il quelque chose qui servirait à un autre projet, à une autre casquette, à une ressource ?
  
  
    Question 4
    Qu'est-ce que je redispatche, qu'est-ce que j'archive ?
    Je déplace l'info latérale au bon endroit. Le reste — tout le reste — va dans l'archive sans remords.
  

### La règle du redispatch

Quand tu archives un projet, **ne perds jamais l'info latérale**. Une insight utile à un autre projet ? Déplace-la avant d'archiver. Une décision qui mérite de vivre dans ta note de casquette ? Pareil. Une référence qui va nourrir une ressource ? Même logique.

**Le reste — tout le reste — va dans l'archive sans remords.**

C'est ça le cœur de la maintenance : tu ne jettes pas, tu ne gardes pas tout, tu **redispatches avec intention**.

---

## Les moments de tri intra-projet

La weekly review s'occupe du grand macro. Mais à l'intérieur d'un projet, il faut aussi régulièrement **trier**. C'est plus ciblé, plus intime.

### Les 4 questions du tri par projet

  
    ⚠
    
      Y a-t-il des contradictions entre les notes ?
      Deux notes disent l'inverse. Laquelle est à jour ? Fusionner, archiver l'autre.
    
  
  
    ↻
    
      Y a-t-il des répétitions ?
      Trois notes disent la même chose. Garder la meilleure, archiver les doublons.
    
  
  
    ◎
    
      C'est quoi la vision actuelle du projet ?
      Quelle est la direction *aujourd'hui* ? Quelles notes reflètent encore ça ? Lesquelles datent d'une époque révolue ?
    
  
  
    ✓
    
      Les notes sont-elles à jour ?
      Cette note a 6 mois. Toujours valable ? Sinon : update ou archive.
    
  

**Après le tri, tu archives sans hésiter** ce qui n'est plus aligné. C'est là que l'obsession de la qualité du contexte prend tout son sens.

---

## Le prompt de maintenance

Tu peux t'appuyer sur l'IA pour exécuter ces routines. Copie ce prompt, colle-le dans ta session IA (OpenCode ou Claude Code), pointe-le vers un dossier projet — et elle te propose un plan d'action.

```markdown
# Rôle

Tu es mon assistant de maintenance du contexte.

# Mission

Je te donne un dossier projet. Tu analyses l'ensemble des notes et tu me réponds sur 5 axes :

1. **Vision actuelle du projet** — ce qui ressort comme direction réelle
   aujourd'hui, au-delà des notes qui traînent depuis longtemps.

2. **Contradictions détectées** — notes qui se contredisent entre elles.
   Pour chacune, propose laquelle garder, laquelle fusionner, laquelle archiver.

3. **Répétitions** — informations dupliquées à fusionner. Indique les notes
   concernées et propose une version synthétique.

4. **Notes obsolètes** — notes qui ne sont plus alignées avec la vision actuelle.
   À archiver sans remords.

5. **Info latérale précieuse** — éléments qui serviraient mieux ailleurs :
   - Autre projet (lequel ?)
   - Autre casquette (laquelle ?)
   - Note de ressource permanente

# Règles

- Sois direct. Pas de diplomatie inutile.
- Propose des actions concrètes, pas des analyses abstraites.
- Si tu hésites entre deux options, dis-le clairement plutôt que de trancher au hasard.
- Préfère archiver plutôt que garder "au cas où". Le doute tranche vers l'archive.
- Ne touche à rien sans validation. Tu proposes, je décide.

# Output attendu

Un rapport structuré avec les 5 axes, chaque point actionnable, et une checklist finale
que je peux cocher au fur et à mesure.
```

**Ce prompt est une v1. Il va s'améliorer dans le temps.** Toutes les mises à jour de la formation te seront poussées automatiquement — tu recevras les nouvelles versions au fil des améliorations.

### La version packagée : /clean-context

Ce rituel de tri existe aussi en commande prête à l'emploi dans ton coffre : `/clean-context`. Tu la lances sur le dossier visé (un projet, une casquette), l'IA lit tout, analyse contradictions, répétitions, obsolète, à améliorer et mal rangé, te propose un plan que tu valides action par action, puis logue dans la daily note. Le fonctionnement détaillé est dans la leçon [[semaine-4-maintenir-systeme|Maintenir son système]]. Même fréquence que le tri mensuel ci-dessous : une fois par mois par dossier dont tu es responsable, ou dès qu'un signal d'alerte apparaît (l'IA raconte n'importe quoi sur un dossier).

---

## La vraie règle : obsession qualité du contexte

  La discipline clé
  
    Développe une obsession pour la qualité de ton contexte.
  
  
    C'est la seule discipline qui différencie un système qui tient dans 10 ans d'un cimetière de notes qui t'épuise.
  

Cette obsession se manifeste dans trois réflexes :

1. **Avant de capturer** — est-ce que je vais en avoir besoin dans 2 ans ?
2. **Pendant que je crée** — est-ce que cette note exprime une intention claire ou juste une pulsion ?
3. **Quand je trie** — est-ce que je préfère archiver par peur ou archiver parce que j'ai décidé ?

Ce n'est pas de la perfection. C'est de la **sobriété intentionnelle**.

---

## Fréquences recommandées

  
    Chaque semaine — 30 min
    Weekly review macro
    Les 4 questions du dimanche. Projets clos, redispatch, archivage. Le pilier.
  
  
    Chaque mois — 45 min
    Tri par projet majeur
    Un dossier à la fois. /clean-context ou le prompt de maintenance. Contradictions, répétitions, vision.
  
  
    Chaque trimestre — 2h
    Revue de casquettes
    Est-ce que mes casquettes reflètent encore ma vie ? Ma phase de vie est-elle toujours la bonne ?
  

**Le minimum vital** : la weekly review. Si tu ne fais qu'une chose, fais celle-là. Elle seule couvre 80 % du travail de maintenance.

---

## Erreurs classiques à éviter

  
    ✗
    
      « Je vais le faire quand j'aurai le temps »
      Non. C'est la discipline hebdomadaire qui crée le temps — pas l'inverse. Bloque le créneau, point.
    
  
  
    ✗
    
      « J'archive pas, au cas où »
      L'archive n'est pas la poubelle. Tu peux toujours retrouver. Mais tu sors le bruit de ta vue active. Le doute tranche vers l'archive.
    
  
  
    ✗
    
      « Je vais tout refaire proprement un jour »
      Le refactor total est une illusion. La maintenance se fait par petites doses régulières — 30 minutes le dimanche — pas en mode big bang.
    
  
  
    ✗
    
      « Si je structure mieux, je maintiendrai moins »
      Faux. Une structure parfaite n'existe pas. La maintenance est un rituel permanent, pas un bug de ton système. Accepte-le.
    
  

---

## Checklist

> **Output attendu :** Un rituel hebdomadaire en place, un créneau mensuel de tri par projet bloqué dans ton agenda, et le prompt de maintenance sauvegardé dans ton système — prêt à être utilisé dès le prochain tri.