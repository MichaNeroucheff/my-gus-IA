# Fiche de décision (après un dépannage résolu)

À utiliser quand : le problème est **résolu** et qu'il y a eu une **vraie décision** : un choix entre plusieurs correctifs, un réglage à maintenir, ou une cause qui peut revenir. Un simple « relancé, ça marche » n'en a pas besoin. Pour un dépannage non résolu, c'est `rapport.md` qui s'applique, pas cette fiche.

## Proposer

À la fin de l'étape 6, pose cette question, puis explique en deux phrases maximum à quoi ça sert :

« Veux-tu garder une trace de cette décision ? Dans trois mois, tu ne te souviendras plus pourquoi ce réglage existe ni ce qu'il faut vérifier après une mise à jour : la fiche te le rappelle, et elle évite de refaire le même diagnostic si le problème revient. »

Si la personne refuse, n'insiste pas. Si elle accepte, demande en QCM : **afficher la fiche dans la conversation**, ou **l'écrire dans un fichier**.

## Remplir

Le nom « ADR » est du jargon : appelle ça une **fiche de décision**. Langage simple, une demi-page au plus.

```
Fiche de décision — [sujet en une ligne]
Date : AAAA-MM-JJ · Outil et version : […]

Problème : [le symptôme, tel que la personne l'a vécu]
Cause : [une phrase, avec ce qui l'a confirmée]
Décision : [ce qui a été changé, fichier concerné]

Options écartées
- [Option] — Pour : … / Contre : … / Pourquoi écartée : …

Conséquences et maintenance
- À surveiller : [mise à jour de l'outil, changement de dossier, etc.]
- Pour revenir en arrière : [copie `.avant-depannage-…`, chemin]
- À revoir quand : [déclencheur concret, facultatif]
```

- **Options écartées :** reprends les correctifs proposés à l'étape 5 avec leurs Pour / Contre, sans les réécrire de zéro. Si un seul correctif a été proposé, écris « aucune autre option envisagée ».
- **À revoir quand :** facultatif. Ne l'écris que si le déclencheur est réel et vérifiable (une version, un événement précis). N'invente jamais une échéance.
- Ne mets que ce qui a été observé ou décidé pendant la session. Ce qui est supposé est marqué comme tel.

## Écrire dans un fichier

L'écriture suit toutes les règles du `SKILL.md` : accord explicite avant, nouveau fichier uniquement, jamais la modification d'un fichier existant.

1. Demande **où** le ranger : l'organisation du dossier varie d'une personne à l'autre, tu ne le devines pas.
2. Nom proposé : `Décision dépannage AAAA-MM-JJ - sujet.md`. Vérifie d'abord qu'aucun fichier ne porte déjà ce nom ; sinon ajoute un numéro.
3. Montre le contenu complet, obtiens l'accord, écris, puis relis le fichier pour confirmer.

## Confidentialité

Mêmes règles que le rapport : aucune clé, aucun mot de passe, aucun jeton, même partiel. Ne recopie jamais le contenu de notes personnelles.
