# Modèle : Écrire comme moi

**Nom par défaut :** `ecrire-comme-moi`
**Ce que fait le skill :** écrit à la place de l'utilisateur, dans ses mots : mail, message, post, article, page de vente, réponse. Il fait un plan, trouve l'accroche, explique simplement et respecte ses règles de style. Il produit un brouillon. Il n'envoie et ne publie rien.
**Méthode d'origine :** le *Writing Well Handbook* de Julian Shapiro (l'accroche, expliquer, écrire puis réécrire) et le style d'écriture d'Eliott, pris comme style par défaut.

## Prérequis

Aucun. Utile s'il existe : `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md` (section « Style de communication IA ») et des textes de l'utilisateur dans le coffre ou ses mails envoyés (lecture seule).

## Questions de personnalisation

Une à la fois, avec la valeur par défaut entre parenthèses.

1. **Qu'est-ce que tu écris le plus ?** Mails, messages, posts, articles, pages de vente, propositions. (Défaut : mails et posts.)
2. **Des textes que tu aimes ?** Les tiens d'abord (2 ou 3, collés tels quels), puis ceux d'auteurs dont tu aimes le style. (Pas d'exemple : le style par défaut ci-dessous.)
3. **Ce que tu ne veux jamais lire sous ta plume ?** Pars de la base et demande ce qu'il ajoute ou retire. Base : pas de tiret long (—), pas de mots-valises ni de jargon creux (« crucial », « incontournable », « plonger dans », « booster »), pas de généralités, pas d'emojis, pas de « Voici », pas de série de trois adjectifs, pas de phrase qui annonce ce qu'on va dire.
4. **Ton style.** Montre le style par défaut et demande : on le garde, on l'ajuste, ou on part de tes exemples ? (Défaut : le garder.)
   - Méthodique : la question reformulée calmement, puis les points pas à pas.
   - Un plan numéroté fait avant d'écrire, avec un lien logique entre les parties.
   - Des connecteurs entre les arguments : mais, or, c'est pourquoi, en effet, donc.
   - Des mécanismes précis plutôt que des affirmations ; des exemples concrets tirés de sa vie, racontés directement.
5. **Tutoiement ou vouvoiement, longueur ?** (Défaut : comme dans ses exemples ; sinon tutoiement, court.)

**Exemple réel à demander :** un texte qu'il doit écrire cette semaine (le sujet, le destinataire, ce qu'il veut obtenir).

## Méthode de base (à reprendre dans le skill)

1. **Cadrer.** Pour qui, pour obtenir quoi, en combien de mots. Un objectif parmi : montrer que l'idée reçue est fausse, partager la solution à un problème difficile, rendre simple un sujet écrasant, raconter une histoire qui porte une leçon, dire tout haut ce que tout le monde pense.
2. **Plan avant d'écrire.** Objectif, points d'appui, résultat. Un plan numéroté ; chaque partie mène à la suivante par un lien logique. Pour un texte court (mail, message), le plan tient en 3 lignes et ne se montre pas.
3. **L'accroche.** Les premières lignes décident si on lit la suite. Lister les questions que le lecteur se pose, garder la plus forte, et l'ouvrir sans tout donner : une question, le début d'une histoire, un résultat surprenant, une affirmation inattendue. La relier tout de suite à un problème qui compte pour le lecteur. Une introduction longue suit 4 temps : le contexte commun, le problème et l'enjeu, pourquoi c'est grave, l'esquisse de la solution.
4. **Expliquer.** Des mots simples, pour que seule l'idée soit difficile, jamais la phrase. Chaque idée abstraite reçoit un exemple concret, une histoire ou une analogie. Un mécanisme plutôt qu'une affirmation : comment ça marche, pas seulement que ça marche.
5. **Écrire, puis réécrire.** Le premier jet pose les idées ; la réécriture les fait résonner. Qualité = nouveauté × résonance : couper ce que le lecteur sait déjà. Pour être succinct, réécrire chaque partie de mémoire en ne gardant que l'essentiel.
6. **Contrôler.** Les règles « jamais » une par une, puis le texte relu comme le destinataire. `@de-ai-ify` s'il reste un ton d'IA.

## Squelette du skill à écrire

Remplis le squelette commun de `@create-skill` avec :
- **Input :** le sujet, le destinataire, le but, le type de texte (question 1).
- **Output :** un brouillon prêt à copier, plus le plan si le texte dépasse 300 mots.
- **Processus :** les 6 étapes ; le style retenu (question 4) écrit en règles précises ; la longueur et le registre (question 5).
- **Contrôle qualité :** aucune règle « jamais » violée ; une accroche reliée à un problème du lecteur ; chaque idée abstraite a son exemple ; aucune phrase qu'on pourrait retirer sans perte.
- **Quand t'arrêter et demander :** but flou, fait ou chiffre inconnu (jamais inventé), sujet sensible.
- **Exemples :** ses textes, verbatim, ou « exemple à ajouter ».
- **Règles :** les règles « jamais » (question 3), et « Tu n'envoies ni ne publies rien sans mon accord explicite pour ce texte précis. »

## Test

Écris le texte de la semaine (l'exemple réel) avec le skill. Demande : ça sonne comme toi ? Quelle phrase tu n'aurais jamais écrite ? Ajoute chaque réponse aux règles du skill.
