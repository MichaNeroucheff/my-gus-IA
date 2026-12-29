# Modèle : Proposition commerciale

**Nom par défaut :** `proposition-commerciale`
**Ce que fait le skill :** transforme un échange avec un client (transcript d'appel, notes, mail) en proposition commerciale ou en devis, en Markdown, prêt à relire. Il cadre d'abord, fait valider chaque section, n'invente aucun prix et n'envoie rien.
**Méthode d'origine :** la proposition en 5 sections du Business OS Audeon, le skill de devis (mentions légales, hors périmètre, paiement) et la façon dont Audeon rédige ses propositions (cadrer avant d'écrire, texte validé avant la mise en page).

## Prérequis

Aucun outil obligatoire : l'utilisateur peut coller ses notes. Teste en lecture seule ce qui est disponible :
- Transcripts : Fathom ou Granola, si connectés (3 derniers appels).
- Mails : `gog gmail search "in:inbox" --max 5`, `himalaya envelope list` ou le MCP `ms365`.

Le skill produit du Markdown ; le PDF se fait ensuite avec l'outil de l'utilisateur (Word, Google Docs, Canva...).

## Questions de personnalisation

Une à la fois, avec la valeur par défaut entre parenthèses.

1. **Tes offres et leurs fourchettes de prix ?** Pour chaque offre : contenu, prix ou fourchette, tarif de référence s'il existe. (Défaut : prix « à compléter », jamais inventés.)
2. **Quelle structure ?** Propose les 5 sections (contexte et problèmes, objectifs, approche, budget, preuves) suivies des prochaines étapes, et une version d'une page pour les petits montants. (Défaut : celle-ci.)
3. **Mentions obligatoires ?** Statut juridique, immatriculation, TVA ou exonération, conditions de paiement, validité. (Défaut : acompte de 30 % à la signature, paiement à 30 jours, validité de 30 jours ; identifiants « à compléter ».)
4. **Quel ton ?** Tutoiement ou vouvoiement, formel ou chaleureux, cas où le client montre la proposition à son supérieur. (Défaut : `Moi.md`, vouvoiement et ton formel pour un premier client.)
5. **Quelle longueur ?** (Défaut : 2 à 4 pages ; une page pour un devis simple.)
6. **Qu'est-ce qui fait signer tes clients ?** Cas chiffré, garantie, démarrage rapide, présentation en appel... Demande 1 à 3 études de cas réutilisables. (Défaut : présenter la proposition en appel.)
7. **Format de sortie ?** Proposition, devis, ou les deux. (Défaut : proposition, puis devis après accord du client.)
8. **Où ranger ?** (Défaut : un dossier par client, `Second Cerveau/2 CASQUETTES/<casquette commerciale>/<Client>/`, avec la proposition sous `AAAA-MM-JJ - <Client> - proposition.md` et une note de suivi `<Client>.md`.)

**Exemple réel à demander :** une proposition ou un devis déjà envoyé, collé tel quel, idéalement un qui a été signé.

## Méthode de base (à reprendre dans le skill)

1. **Cadrer avant d'écrire.** Reformuler : le client et la relation, ce qui est inclus et exclu, le prix et sa raison, le format, la langue, les prochaines étapes. Poser les questions manquantes. Rien n'est rédigé avant la validation de ce cadrage.
2. **Relire les propositions passées** pour caler le ton. La densité suit le montant : petite mission, proposition courte.
3. **Contexte et problèmes.** Les mots du client entre guillemets, chacun relié à sa conséquence concrète, puis le blocage principal, chiffré si possible. Une phrase à la première personne sur ce qui pousse l'utilisateur à porter ce projet. Test : avec le nom d'un concurrent, le texte ne tient plus.
4. **Objectifs mesurables.** Chaque objectif dit combien, pour quand, mesuré comment, en scénario prudent. Quand c'est utile, un gain en fourchette basse et haute.
5. **Approche.** Commencer par ce qui n'est pas proposé, et pourquoi. Puis les recommandations, puis les étapes, chacune avec un livrable concret et montrable (« note de 8 pages avec 3 priorités » au lieu de « audit »). N'inclure que ce qui augmente la valeur.
6. **Budget découpé.** Un prix par étape ou par livrable, jamais un forfait global sans détail : le client doit pouvoir retirer une ligne et obtenir un total cohérent. Si un tarif de référence existe, le poser avant le prix et dire la raison de l'écart. Trois options au plus si le client hésite, la recommandée au milieu. Calendrier de facturation.
7. **Preuves.** 1 à 3 cas lisibles en 3 lignes : situation de départ, intervention, résultat chiffré. Anonymisés si besoin.
8. **Prochaines étapes.** 3 à 5 puces, de la discussion jusqu'au démarrage.
9. **Devis** (sur demande ou après accord) : numéro séquentiel, date, validité, coordonnées des deux parties, prix HT par ligne, TVA, totaux HT et TTC, hors périmètre explicite, conditions de paiement, démarrage après l'acompte. Gros montant : paiement en plusieurs fois.
10. **Relecture.** Zéro faute, livrables factuels, aucune formule creuse. Test des 60 secondes : un lecteur pressé comprend le problème, le gain et le prix.
11. **Validation puis remise.** Faire valider le texte complet avant toute mise en page. Conseiller de présenter la proposition en appel comme support de discussion, d'annoncer le prix puis de laisser le client réagir. Après l'envoi, proposer une date de relance.
12. **Note de suivi** dans le dossier du client : contexte, décisions de cadrage, prix retenu et sa raison, prochaines étapes, fichiers produits. Elle existe déjà : la compléter (ce qui a changé seulement), jamais en créer une seconde ni réécrire ce qui reste vrai. Rien n'est écrit avant l'accord de l'utilisateur.

## Squelette du skill à écrire

Remplis le squelette commun de `@create-skill` (Input, Output, Priorités, Processus, contrôle qualité, Quand t'arrêter et demander, Exemples, Règles, Ce que tu ne fais pas) avec :
- **Input :** l'échange avec le client (transcript, notes ou mail) et l'outil où le trouver.
- **Output :** le format de la question 7, rangé selon la question 8.
- **Processus :** les 12 étapes, avec les choix des questions 1 à 6 écrits comme règles « Si..., alors... » (ex. « Si le montant est sous [seuil], alors fais une version d'une page. »).
- **Contrôle qualité :** chaque prix vient des offres ou est marqué « à compléter » ; chaque étape a un livrable ; mentions obligatoires présentes ; test des 60 secondes réussi.
- **Quand t'arrêter et demander :** prix absent, remise, périmètre flou, engagement de délai, clause juridique.
- **Exemples :** la proposition réelle de l'utilisateur, verbatim.
- **Règles :** « Tu n'inventes aucun prix ni aucune information sur le client. Tu n'envoies rien : tu produis un texte que je valide et que j'envoie moi-même. »

## Test

Prends un échange réel récent avec un client ou un prospect. Déroule le skill jusqu'au cadrage validé et au texte complet, sans rien envoyer. Demande : la reformulation est-elle juste ? Les prix et les mentions sont-ils corrects ? Le texte sonne-t-il comme toi ? Corrige la structure, le ton ou les règles de prix selon les réponses.
