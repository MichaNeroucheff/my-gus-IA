# Modèle : Compte-rendu de réunion

**Nom par défaut :** `compte-rendu-reunion`
**Ce que fait le skill :** transforme un transcript ou des notes de réunion en compte-rendu : décisions, actions (qui, quoi, quand), questions ouvertes, mail de suivi en brouillon. Il range le compte-rendu dans la casquette ou le projet concerné et ajoute les actions à la note de la semaine. Il n'envoie rien.
**Méthode d'origine :** la revue de réunion utilisée chez Audeon (transcript lu en entier, rangement et tâches validés avant écriture, actions propagées dans la note hebdo) et les skills du Business OS « Meeting review » et « Compte-rendu de réunion » (tri en quatre catégories, aucune action sans prénom ni date, intention distinguée de la décision, notes internes séparées du récap envoyable).

## Prérequis

Teste en lecture seule l'outil installé en semaine 1 :
- Granola ou Fathom : leur MCP (la dernière réunion et son transcript).
- Mails, pour le brouillon de suivi : `gog gmail search "in:sent" --max 5`, `himalaya envelope list` ou le MCP `ms365`.

Aucun accès : propose de le connecter (leçon de la semaine 1, ou `@connect-tool`), ou d'installer la version copier-coller : l'utilisateur colle le transcript ou ses notes, le skill rend le compte-rendu et le brouillon en texte.

## Questions de personnalisation

Une à la fois, avec la valeur par défaut entre parenthèses.

1. **D'où viennent tes transcripts ?** Granola, Fathom, notes à la main, dictée après la réunion. (Défaut : l'outil détecté, sinon le copier-coller.)
2. **Quels types de réunions ?** Propose : point client, lancement de mission, réunion d'équipe, rendez-vous prospect, partenaire. (Défaut : point client et réunion d'équipe.)
3. **Format du compte-rendu ?** Propose, dans l'ordre : résumé en 3 à 5 phrases, participants et rôles, décisions (quoi, qui a tranché, impact), actions (responsable, échéance, priorité), questions ouvertes, prochaines étapes, chiffres cités, points de vigilance internes. Une page au plus. (Défaut : ces sections.)
4. **Ce qui doit toujours y figurer ?** Ce qu'il cherche en premier en relisant : un montant, une date de livraison, le prochain rendez-vous, une validation. (Défaut : les décisions et le prochain rendez-vous.)
5. **Où le ranger ?** Dans le dossier de la casquette (`Second Cerveau/2 CASQUETTES/`) ou du projet (`Second Cerveau/1 PROJETS/`), sous `AAAA-MM-JJ - <Sujet> - CR.md`. Ses actions vont dans la note de la semaine (`YYYY-WXX.md`, phase active de `Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/`). (Défaut : ces deux endroits.)
6. **Un récap aux participants ?** Jamais, à la demande, ou toujours pour les clients. Toujours en brouillon. (Défaut : brouillon pour les réunions client, rien pour l'interne.)
7. **Ton du récap ?** Lis « Style de communication IA » dans `Moi.md`, puis demande : tutoiement ou vouvoiement, signature, longueur. (Défaut : `Moi.md`, vouvoiement avec un client, lisible en 30 secondes.)

**Exemple réel à demander :** le transcript ou les notes d'une réunion récente, et un compte-rendu qu'il a aimé s'il en a un, collé tel quel.

## Méthode de base (à reprendre dans le skill)

1. **Lire tout le transcript**, jusqu'à la dernière ligne, en reprenant si l'outil tronque. Jamais à partir du résumé automatique : il rate les décisions dites en passant. Un passage inaudible se marque `[incomplet, à vérifier]`, sans déduction. Relever participants et rôles.
2. **Trier chaque élément** : décision (choix acté qui engage), action (tâche assignée à une personne), question ouverte (point non tranché), information (à omettre sauf si indispensable). « J'aime bien cette approche » est une question ouverte ; « C'est acté » est une décision. « Je vous envoie ça » en fin de réunion est une action.
3. **Rendre chaque ligne opérationnelle.** Décision : quoi, qui a tranché, impact, et la réticence éventuelle d'un participant. Action : verbe et livrable, un prénom, une échéance, une priorité, ses dépendances. Jamais « on » ni « l'équipe ». Échéance non dite : proposer un délai marqué « (proposé, à confirmer) ». Question ouverte : qui répond, pour quand, les bloquantes d'abord.
4. **Écrire, conclusion d'abord.** Résumé et décisions en tête, faits traçables au transcript. Les points de vigilance (inquiétude perçue, attente implicite) vont dans une section interne, qui ne sort jamais. Le transcript brut reste dessous.
5. **Croiser avec l'existant.** Lire la note de la casquette ou du projet concerné et signaler ce que chaque décision y change (échéance, prochaine étape, chantier). Cette note ne bouge que si une décision change une échéance ou un chantier : seulement la ligne concernée, après accord, sans réécrire le reste ni recopier le compte-rendu.
6. **Valider.** Proposer nom et emplacement, puis les actions de l'utilisateur : « C'est bien ça ? Tu en ajoutes ou en retires ? Une impression à noter ? ». Rien n'est écrit avant la réponse.
7. **Propager.** Ajouter les actions validées de l'utilisateur à la note de la semaine, sous le jour de leur échéance (sous « Transverse / Intentions » si elle tombe après la semaine), suivies de `*(depuis réunion du JJ/MM)*`. Une action déjà présente n'est pas ajoutée une deuxième fois. Note de la semaine absente : proposer de la créer avec `4 TOOLS/Templates/Weekly Note.md`. Dans le compte-rendu, mettre le lien `[[...]]` vers sa casquette ou son projet.
8. **Brouillon de suivi** si prévu : décisions, actions de notre côté, actions de votre côté, points en suspens avec une proposition, prochaine réunion. Factuel, sans reproche (« Validation des écrans attendue avant vendredi »). À envoyer sous 24 h.
9. **Récap** en 4 lignes : fichier, actions ajoutées, brouillon, note de la casquette ou du projet modifiée ou non.

## Squelette du skill à écrire

Remplis le squelette commun de `@create-skill` (Input, Output, Priorités, Processus, contrôle qualité, Quand t'arrêter et demander, Exemples, Règles, Ce que tu ne fais pas) avec :
- **Input :** la source (question 1) ou les notes collées, le type de réunion (question 2).
- **Output :** le compte-rendu au format de la question 3, rangé selon la question 5, le brouillon selon la question 6.
- **Processus :** les 9 étapes, avec les choix des questions écrits comme règles « Si..., alors... » (ex. « Si c'est un point client, alors prépare le brouillon de suivi. »). Les commandes exactes pour lire le transcript et créer le brouillon (`gog gmail drafts create`, sinon le texte à copier).
- **Contrôle qualité :** tout est traçable au transcript ; aucune action sans prénom ni échéance ; aucune échéance inventée ; les éléments de la question 4 sont présents ; la section interne reste hors du brouillon.
- **Quand t'arrêter et demander :** responsable ambigu, décision douteuse, passage inaudible sur un point clé, sujet sensible.
- **Exemples :** le compte-rendu réel de l'utilisateur, verbatim, ou « exemple à ajouter ».
- **Règles :** « Tu n'envoies aucun récap ni message sans mon accord explicite pour ce message précis : tu prépares un brouillon. Tu n'écris ni ne modifies aucune note avant ma validation, et tu ne supprimes jamais le transcript. »

## Test

Lance le skill sur une vraie réunion récente, jusqu'à l'étape 6 et au brouillon s'il est prévu, sans rien écrire dans le coffre ni dans la boîte mail. Demande : les décisions sont-elles exactes ? Manque-t-il une action ? Corrige les sections, le rangement ou le ton selon les réponses.
