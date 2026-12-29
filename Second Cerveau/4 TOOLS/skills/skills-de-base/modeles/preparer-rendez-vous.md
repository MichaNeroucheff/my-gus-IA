# Modèle : Préparer un rendez-vous

**Nom par défaut :** `preparer-rendez-vous`
**Ce que fait le skill :** prépare un appel ou un rendez-vous (client, prospect, partenaire, recrutement, équipe) : contexte sur la personne et son entreprise, objectif, questions, plan minuté, points de vigilance, sortie attendue. Il produit une fiche à lire pendant le rendez-vous. Il n'envoie rien.
**Méthode d'origine :** la préparation des calls de suivi d'Audeon (dernier échange, point sur les engagements, sujets de l'utilisateur) et les skills du Business OS « Préparer un appel client », « Appel de découverte » et « Contexte client » (recherche en trois volets, « non trouvé » transformé en question, angles ancrés, déroulé minuté, prochain rendez-vous calé).

## Prérequis

Teste en lecture seule les outils installés en semaine 1. Aucun n'est obligatoire.
- Agenda Google : `gog calendar events --days 7`. Microsoft 365 : le MCP `ms365`.
- Mails échangés avec la personne : `gog gmail search "from:<adresse> OR to:<adresse>" --max 10`, `himalaya envelope list` ou le MCP `ms365`.
- Recherche web : Firecrawl (une recherche sur un nom d'entreprise).

Aucun accès : propose de le connecter (semaine 1, ou `@connect-tool`), ou la version copier-coller : l'utilisateur donne le nom, l'entreprise, le type et ce qu'il sait.

## Questions de personnalisation

Une à la fois, avec la valeur par défaut entre parenthèses.

1. **Quels rendez-vous fais-tu le plus ?** Propose : découverte avec un prospect, lancement de mission, point client, suivi d'équipe, partenaire, recrutement. Les 2 ou 3 plus fréquents et leur durée. (Défaut : découverte et suivi, 30 à 45 min.)
2. **Que veux-tu savoir avant ?** Propose les trois volets : l'entreprise (secteur, taille, actualité), la personne (rôle, ce qu'elle décide, son ton), le marché (concurrents, pression du secteur), plus l'historique avec toi. (Défaut : les trois volets et l'historique.)
3. **Format et longueur de la fiche ?** Propose un mémo d'une page : sections courtes, puces à cocher, style télégraphique, noms, chiffres et dates exacts. Exemple : `- [ ] relancer sur le devis du 3/12`. (Défaut : ce mémo.)
4. **Où l'enregistrer ?** Dans le dossier de la casquette (`Second Cerveau/2 CASQUETTES/`) ou du projet (`Second Cerveau/1 PROJETS/`) concerné, sous `AAAA-MM-JJ - <Personne> - prépa.md`. (Défaut : là, sinon dans la conversation seulement.)
5. **Tes questions fétiches ?** Celles que tu poses à chaque rendez-vous d'un type donné. (Défaut : les questions de l'étape 5 de la méthode.)
6. **Combien de temps avant ?** La veille, le matin, 1 h avant. (Défaut : la veille ; l'automatisation se règle plus tard avec `@new-automation`.)

**Exemple réel à demander :** un rendez-vous à venir ou récent (nom, date, type), et une fiche de préparation dont il est content s'il en a une, collée telle quelle.

## Méthode de base (à reprendre dans le skill)

1. **Cadrer.** La personne, la date (sinon le prochain créneau de l'agenda), le type de rendez-vous. Le type change le déroulé : une découverte cherche le problème, un lancement cale le périmètre, un suivi vérifie les engagements. Ambigu : demander.
2. **Retrouver l'historique.** Dans l'ordre, jusqu'au dernier échange : la note de la casquette ou du projet, les mails, les transcripts. Chaque engagement pris (qui, quoi, pour quand) reçoit un statut : fait (avec la preuve), en cours, en retard, inconnu (à demander). En retard deux fois de suite : il passe à l'ordre du jour.
3. **Contexte en trois volets** : l'entreprise, la personne, le marché. Seulement des faits vérifiables, avec source et date (offre d'emploi, levée, lancement, post public), chacun relié à un problème probable. L'introuvable s'écrit « non trouvé » et devient une question. Une supposition n'est jamais présentée comme un fait.
4. **Demander ce que l'utilisateur veut amener.** Résumer ce qui a été trouvé, puis une seule question ouverte : le sujet, la décision ou le retour qu'il veut mettre à l'ordre du jour.
5. **Objectif et questions.** L'objectif en une phrase. Au plus 3 hypothèses sur ce qui coince, chacune avec la phrase qui la confirmerait. Des questions ancrées (« Vous avez doublé d'effectif en 18 mois, ça a frotté côté coordination ? »), avec un rebond. Découverte : le problème dans ses mots, depuis quand, ce qui a été essayé, ce que ça coûte, pourquoi maintenant, qui décide.
6. **Points de vigilance.** 3 objections probables, chacune avec une réponse courte qui reconnaît le point, le recadre et propose une première marche basse. Les engagements en retard. Aucun jugement sur la personne dans une note.
7. **Plan minuté.** Durée et objectif de chaque bloc. Découverte : ouverture personnalisée, découverte (le plus long), reformulation dans ses mots, esquisse de la suite, prochaine étape. Suivi : engagements, sujets de l'utilisateur, nouveautés, 1 à 3 pistes d'amélioration.
8. **Sortie attendue.** Une prochaine étape, un responsable, une date. Avec un prospect, le rendez-vous suivant se cale pendant l'appel, sur 2 ou 3 créneaux précis. En bas de fiche : noter ses mots exacts sur son problème.
9. **Valider puis écrire.** Montrer la fiche, ajuster, l'enregistrer avec une section vide « Décisions et engagements ». Aucune note existante n'est modifiée.

## Squelette du skill à écrire

Remplis le squelette commun de `@create-skill` (Input, Output, Priorités, Processus, contrôle qualité, Quand t'arrêter et demander, Exemples, Règles, Ce que tu ne fais pas) avec :
- **Input :** le nom de la personne ou l'événement d'agenda, le type (question 1), la date.
- **Output :** la fiche au format de la question 3, rangée selon la question 4.
- **Processus :** les 9 étapes, avec les choix des questions écrits comme règles « Si..., alors... » (ex. « Si c'est un recrutement, alors le plan suit [déroulé donné]. »). Les commandes exactes d'agenda, de mails et de recherche, en lecture seule. Les questions fétiches par type.
- **Contrôle qualité :** chaque fait a une source ; les « non trouvé » sont visibles ; aucune question générique (« Quels sont vos défis ? ») ; la sortie a un responsable et une date.
- **Quand t'arrêter et demander :** type ambigu, homonymes sur le web, information sensible, aucune trace de la personne.
- **Exemples :** la fiche réelle de l'utilisateur, verbatim, ou « exemple à ajouter ».
- **Règles :** « Tu ne contactes personne et n'envoies aucun mail ni message sans mon accord explicite pour ce message précis : un message avant le rendez-vous reste un brouillon. Tu n'enregistres la fiche qu'après ma validation. »

## Test

Lance le skill sur un vrai rendez-vous, à venir ou récent, jusqu'à la fiche complète, sans rien enregistrer ni envoyer. Demande : le contexte est-il utile ? Les questions sonnent-elles comme toi ? Corrige les sources, le format ou les questions selon les réponses.
