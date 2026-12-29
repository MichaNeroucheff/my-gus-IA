# Bloc 1 : Configuration

**Durée annoncée :** environ 25 minutes.
**Livrable :** l'élève sait comment son second cerveau est organisé, l'IA a un nom et un style, elle sait à qui elle parle, et l'élève choisit : continuer ou s'arrêter.

Ce fichier contient le démarrage (première session seulement), le prélude, les étapes 1a, 1b, 1c et la sortie du bloc 1. Exécute-les dans l'ordre, sans revenir à l'orchestrateur entre deux étapes et sans proposer de pause avant la fin du bloc.

**Rappel des règles** (détail dans `SKILL.md`) : une question à la fois ; reformuler, écrire puis proposer la relecture (aperçu et accord avant, pour les écritures sensibles seulement) ; ne jamais écraser ni supprimer, vérifier l'existence avant de créer ; éditer avec l'outil d'édition de fichier, jamais `sed` ; mettre la fiche à jour (fin d'étape) avant la question suivante ; un brouillon suffit et s'arrêter est valide.

**Reprise.** Marque le bloc 1 `en cours` dans la fiche. Lis la ligne « Reprise » et applique les preuves de `references/suivi.md` : une étape dont la preuve existe est déjà faite, passe à la suivante. Si l'en-tête `prelude` de la fiche vaut `non`, exécute d'abord le prélude, même quand la section « Démarrage » ne s'est pas exécutée.

**Carte du bloc.** Au début du bloc, et à la reprise, avant le prélude, dis : « Bloc 1 : configuration. Je t'explique comment c'est rangé, puis on choisit nos noms et mon style, et je découvre qui tu es. Tu repars avec une IA qui te parle comme tu veux et qui sait à qui elle parle. » Sans durée.

---

## Démarrage

Cette section s'exécute quand aucune fiche de suivi n'a été trouvée. Une fiche absente ne veut pas dire « nouvel élève » : le projet a pu être archivé ou déplacé, ou l'élève a pu avancer sans fiche.

### 1. Vérifier la structure

Cherche `AGENTS.md` à la racine du workspace et le dossier `Second Cerveau/`. Si `Second Cerveau/` est introuvable, arrête-toi et dis : « Je ne trouve pas le dossier Second Cerveau d'ici. Ouvre le dossier parent qui le contient (le workspace), puis relance le skill initialisation. » Ne crée rien.

### 2. Voir ce qui existe déjà

Charge `references/suivi.md` et applique les preuves pour chaque étape, sans relire les fichiers en entier. Ne crée pas de projet Bootcamp par défaut : les supports de formation sont des références dans `Second Cerveau/3 RESSOURCES/Formation Audeon/` lorsqu'ils sont fournis.

- **Aucune preuve trouvée :** c'est un nouvel élève. Passe à l'étape 3.
- **Des preuves trouvées :** dis : « Je ne retrouve pas ma fiche de suivi, mais je vois que [liste des étapes avec preuve]. J'en déduis que tu en es là : [étapes]. C'est juste ? » Corrige selon la réponse. Tu créeras la fiche à l'étape 5 avec ces statuts.

### 3. Où placer la fiche

Pour une nouvelle fiche : `Second Cerveau/2 CASQUETTES/Sur ma vie/Suivi initialisation.md`, et dis-le à l'élève en une phrase. Une fiche retrouvée ailleurs, notamment dans un ancien projet Bootcamp, reste à son emplacement : reprends-la sans la déplacer ni en créer une seconde.

### 4. Environnement

- **OS :** déduis-le de l'environnement (Windows, macOS ou Linux). Si tu n'es pas sûr, demande.
- **Outil :** demande « Quel outil utilises-tu pour me parler ? (OpenCode, Claude Code, autre) ».
- **Modèle :** demande « Quel modèle utilises-tu ? ». « Je ne sais pas » est une réponse valide.

Note les trois valeurs comme déclarées par l'élève.

### 5. Créer la fiche

Crée la fiche avec le modèle de `references/suivi.md`, la date du jour, l'environnement déclaré, et les statuts déduits à l'étape 2 (tous `à faire` pour un nouvel élève). Vérifie ensuite qu'elle existe et qu'elle n'est pas vide. Si la vérification échoue, retente une fois. Si elle échoue encore, dis : « Je n'ai pas réussi à enregistrer ta fiche. On peut s'arrêter pour résoudre l'écriture, ou continuer en brouillon dans cette conversation, sans sauvegarde ni garantie de reprise. Que préfères-tu ? » Attends son choix. En mode brouillon, affiche les éléments à conserver ; n'annonce aucune fiche prête, étape enregistrée ou bloc terminé sans vérification. Ne tente pas de contourner un refus explicite de permission.

### 6. Message d'accueil

Adapte le ton, ne récite pas mot pour mot. Si l'avertissement de l'étape 5 a été donné, retire la puce « Chaque étape est enregistrée dès qu'elle est terminée… » :

> Bienvenue. On met en place ton second cerveau, en petites étapes.
>
> - Le premier bloc dure environ 25 minutes, dont quelques minutes pour comprendre comment ton second cerveau est organisé. À sa sortie, ton vault est utilisable, et tu peux t'arrêter là.
> - Chaque étape est enregistrée dès qu'elle est terminée. Tu peux fermer, revenir demain ou dans une semaine : relance le skill `initialisation` et je reprends depuis la fiche enregistrée.
> - S'arrêter tôt est une décision valide. Un brouillon vaut mieux que rien, et tout se corrige plus tard.
> - Tu peux répondre à l'écrit ou à la voix.
> - Modèle : cette initialisation fonctionne mieux avec un modèle récent et performant. Le modèle conseillé est indiqué dans la leçon de la plateforme sur l'initialisation et rappelé en live : il change d'une édition à l'autre. Ce n'est pas obligatoire : avec un autre modèle, ça marche, avec plus de risques d'oublis ou de lenteurs. Si je me perds, dis-le-moi, ou relance le skill `initialisation` dans une nouvelle conversation.

Ajoute une phrase sur le principe : « On amplifie ce que tu fais déjà, on ne remplace rien. Plus je connais ton contexte, plus mes réponses sont à ta mesure. »

### 7. Lancer ou reporter

Demande : « On commence par le bloc 1 maintenant (environ 25 minutes) ? » Choix : oui, pas maintenant. Si « pas maintenant », annonce la fiche prête seulement si son enregistrement a été vérifié, puis indique comment relancer `initialisation`. En mode brouillon, rappelle que rien n'est sauvegardé et affiche le point de reprise à conserver. Puis arrête-toi.

Si oui, enchaîne avec le prélude (le fichier est déjà chargé).

---

## Prélude : comment c'est organisé

**Durée annoncée :** 3 à 5 minutes.
**Livrable :** l'élève sait où il se trouve, pourquoi le contexte compte, et comment les dossiers sont rangés.

Ce prélude s'exécute une seule fois : à la suite du « Démarrage », ou en début de reprise si l'en-tête `prelude` de la fiche vaut `non`. Si l'élève dit qu'il connaît déjà ces notions, passe-le.

Vérifie par recherche quels dossiers numérotés existent dans `Second Cerveau/` et n'annonce que ceux-là. Adapte le ton, ne récite pas, évite le jargon technique. Un seul message court en trois parties :

> **Où on est.** Tu travailles dans un dossier qui contient ton second cerveau (`Second Cerveau/`) et un fichier `AGENTS.md`, qui me dit qui je suis pour toi. Ce dossier parent pourra accueillir d'autres choses plus tard (un site, une application, un dossier client), et je les verrai depuis le même endroit. Aujourd'hui, on s'occupe seulement du second cerveau.
>
> **Pourquoi un second cerveau.** Sans contexte, une IA donne des réponses génériques et repart de zéro à chaque conversation. Avec ton contexte (tes rôles, tes projets, ta façon de travailler), elle répond à ta mesure. Le modèle, tu le choisis une fois. Le contexte, on le construit ensemble.
>
> **Comment c'est rangé.** On range par utilité (« à quoi ça sert ? »), pas par thème (« de quoi ça parle ? »). Tu vois tout de suite ce qui est actionnable et ce qui dort. Six dossiers numérotés :
>
> - `0 INBOX` : tout ce qui arrive, avant tri.
> - `1 PROJETS` : ce sur quoi tu travailles et qui a une fin.
> - `2 CASQUETTES` : tes rôles permanents (parent, santé, directeur de ton entreprise), sans date de fin.
> - `3 RESSOURCES` : les références utiles mais inactives.
> - `4 TOOLS` : modèles de notes, process, skills.
> - `5 ARCHIVE` : ce qui est terminé ou inactif, mais reste accessible.
>
> Aujourd'hui on remplit surtout `2 CASQUETTES` et `1 PROJETS`. Le reste se remplit avec l'usage.

Termine par : « Des questions avant qu'on commence ? » Réponds brièvement. Ne détaille pas la différence casquette / projet : elle est expliquée au bloc 2, au moment d'en avoir besoin.

Fin d'étape : passe `prelude` à `oui` dans l'en-tête de la fiche, note dans « Reprise » « prélude fait, reste 1a », mets `derniere_activite` à jour. Puis enchaîne avec l'étape 1a.

---

## Étape 1a : Noms

**Livrable :** l'IA se présente sous le nom choisi et appelle l'élève par son prénom.

### Avant de commencer

Cherche dans `AGENTS.md` (racine du workspace) les textes `[Nom IA]` et `[Prénom]`.

- **Présents :** déroulé normal ci-dessous.
- **Absents :** les noms ont déjà été posés. Lis la première ligne (« Tu es [nom], l'assistant personnel de [prénom] ») et demande : « Je vois que tu m'as appelé [nom] et que je t'appelle [prénom]. On garde ? » Si oui, passe à l'étape 1b sans rien écrire. Si non, redemande les noms et remplace les anciens noms (édition ciblée de la première ligne et des autres occurrences) à la section « Valider et écrire ».

### Déroulé

Pose les deux questions, une par une, en faisant précéder la première de son but (« Pour que je sache comment t'appeler et que tu choisisses mon nom, deux questions. ») :

1. « Comment veux-tu que je t'appelle ? Un prénom ou un surnom, je l'utiliserai tout le temps. »
2. « Et moi, comment veux-tu que je m'appelle ? C'est le nom que tu donnes à ton IA. Si tu n'as pas d'idée, on peut mettre un nom simple et tu le changeras quand tu veux, il suffit de me le demander. »

### Valider et écrire

Un seul message, qui fusionne la reformulation et l'aperçu de l'écriture sensible : « Donc je t'appelle [prénom] et tu m'appelles [nom IA]. Voilà ce que j'écris dans `AGENTS.md` : je remplace `[Nom IA]` par [nom IA] et `[Prénom]` par [prénom]. Cette étape personnalise les noms dans AGENTS.md. Ça te va ? » Si les mêmes placeholders existent dans `Second Cerveau/AGENTS.md`, mentionne aussi ce fichier dans l'aperçu. Attends l'accord : un seul accord couvre les noms et les fichiers annoncés.

Puis, avec l'outil d'édition de fichier (jamais `sed`) :

1. Dans `AGENTS.md` à la racine du workspace : remplace **toutes** les occurrences de `[Nom IA]` par le nom de l'IA et de `[Prénom]` par le prénom (le texte apparaît plusieurs fois : utilise l'option de remplacement de toutes les occurrences, ou répète l'édition jusqu'à ce qu'il n'en reste aucune).
2. Dans `Second Cerveau/AGENTS.md` : cherche les mêmes textes. S'il y en a, remplace-les de la même façon. Il n'y en a normalement aucun.
3. Vérifie par recherche qu'il ne reste plus ni `[Nom IA]` ni `[Prénom]` dans ces deux fichiers.

Ne mets jamais le nom de l'IA dans `Moi.md` : il vit dans `AGENTS.md`.

Dis : « C'est fait. À partir de maintenant, je suis [nom IA] et je t'appelle [prénom]. » Utilise ces noms dès ce message.

Fin d'étape (fichier produit : `AGENTS.md`).

---

## Étape 1b : Style de l'IA

**Livrable :** l'IA parle à l'élève comme il le souhaite, dès maintenant et dans les skills qui lisent `Moi.md`.

### Avant de commencer

Cherche `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md`. S'il n'existe pas, dis-le à l'élève et propose de le créer avec ces sections vides : « Qui je suis », « Style de communication IA », « MBTI », « Valeurs et principes », « Comment je travaille » (frontmatter `type: context`, `status: active`).

Si la section « Style de communication IA » contient déjà du texte, applique la règle « contenu déjà présent » de `SKILL.md`.

### Déroulé

Pose quatre questions à choix, une par une, en faisant précéder la première de son but (« Pour que mes réponses sonnent comme tu le veux à chaque conversation : quatre questions rapides, chacune avec une valeur par défaut. »). Chaque question propose des options et une valeur par défaut : l'élève peut répondre « le défaut » ou un numéro. Dis qu'il n'y a pas de mauvaise réponse et que tout se change plus tard.

1. **Tutoiement ou vouvoiement ?** Défaut : tutoiement.
2. **Ton ?** a) direct et concis, b) chaleureux et détaillé, c) neutre et factuel. Défaut : a.
3. **Quand tu me demandes quelque chose, que dois-je faire si je vois un risque ou une meilleure idée ?** a) j'exécute sans commenter, b) je te le signale puis j'exécute, c) je te challenge avant d'agir. Défaut : b.
4. **Langue ?** Défaut : français.

Reformule le résultat en une phrase : « Donc je te tutoie, je suis direct et concis, je te signale les risques puis j'exécute, en français. C'est bien ça ? »

### Écrire

Écris d'abord, annonce ensuite : la liste de style va dans la section « Style de communication IA » de `Moi.md`.

Dans `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md`, remplace le commentaire de la section « Style de communication IA » par une liste à puces claire, par exemple :

```markdown
- Tutoiement
- Ton : direct et concis
- Quand je vois un risque ou une meilleure idée : je le signale, puis j'exécute
- Langue : français
```

Garde les autres sections intactes.

À partir de maintenant, applique ce style dans cette conversation.

Une fois écrit et vérifié (voir « Vérifier chaque écriture »), dis comment tu parleras désormais à l'élève (exemple : « Désormais je te tutoie, je suis direct et je te signale les risques avant d'agir. »), puis le chemin du fichier, et propose la relecture (« Tu veux le relire, ou on continue ? »). Dis ensuite : « Ton style est enregistré dans `Moi.md`. Si un jour je ne le respecte pas, demande-moi de relire ce fichier. »

Fin d'étape (fichier produit : `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md`).

---

## Étape 1c : Qui je suis (minimal)

**Livrable :** l'IA sait à qui elle parle, en quelques phrases.

Ouvre `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md`. Si la section « Qui je suis » contient déjà du texte, applique la règle « contenu déjà présent » de `SKILL.md`.

### Déroulé

Une seule question, précédée de son but : « Pour que je sache à qui je parle avant de te répondre : 2 ou 3 phrases suffisent. » Dis qu'un brouillon suffit et qu'il peut dicter :

> Présente-toi en 2 ou 3 phrases : ce que tu fais, ce qui te passionne, ce qui compte pour toi en ce moment. Pas besoin de dates ni de chiffres, on pourra raconter ton parcours en détail plus tard si tu le souhaites.

S'il est bloqué, propose un point de départ : « Complète : Je suis [métier ou situation], je m'intéresse à [sujets], en ce moment je cherche à [objectif]. »

Reformule en 2 ou 3 phrases à la troisième personne ou à la première (au choix de l'élève, première par défaut) et demande : « C'est juste ? Quelque chose à ajouter ou corriger ? »

Ne pose pas de questions sur les forces, faiblesses, passions ou le MBTI : c'est le bloc 3 (Approfondir).

### Écrire

Écris d'abord, annonce ensuite : remplace le commentaire de la section « Qui je suis » de `Moi.md` par le texte validé. Ne touche pas aux autres sections. Le prénom n'a pas de champ dans `Moi.md` : il est dans `AGENTS.md`. Une fois écrit et vérifié (voir « Vérifier chaque écriture »), dis ce que tu sais désormais de l'élève (exemple : « Je sais maintenant à qui je parle : [une phrase]. »), puis le chemin du fichier, et propose la relecture (« Tu veux le relire, ou on continue ? »).

Fin d'étape (fichier produit : `Moi.md`).

---

## Sortie du bloc 1

### 1. Récap du bloc 1

Reformule en quelques lignes : « Voilà ce qui est en place : je suis [nom IA], je t'appelle [prénom], je te parle comme tu l'as choisi, et j'ai une première idée de qui tu es. »

### 2. Dire que le vault est utilisable

- Cherche les leçons dans `Second Cerveau/3 RESSOURCES/Formation Audeon/`. Annonce leur présence seulement si des leçons lisibles y sont trouvées, pas sur la seule présence du dossier ou d'un index. Si elles sont absentes, dis-le et poursuis l'initialisation ; ne crée ni projet Bootcamp ni faux supports.
- Vérifie le dossier indiqué dans `Second Cerveau/.obsidian/daily-notes.json` avant de décrire où Obsidian range les notes du jour. N'annonce pas qu'elles se créent automatiquement sans vérification de ce comportement.
- Tu peux déjà utiliser les skills présents dans le vault. Exemples : `daily-review` pour ta note du jour, `done` à la fin d'une session de travail. Indique leur lancement selon l'outil, comme précisé dans `SKILL.md`.

Ne cite pas de skill qui n'est pas dans `Second Cerveau/4 TOOLS/skills/`.

### 3. Le choix

Annonce : « Le bloc 2 sert à poser tes casquettes (tes rôles permanents) et, si tu veux, des projets. Il compte environ 15 minutes de tri, puis 10 à 15 minutes par note. Tu peux t'arrêter ici : ton vault fonctionne déjà. »

Pose la question avec trois choix :
- Continuer avec le bloc 2.
- M'arrêter pour aujourd'hui (je reprends quand je veux avec le skill `initialisation`).
- Ne pas continuer l'initialisation.

Après le choix, applique la fin de bloc (bloc 1 `fait`, fichiers produits : `AGENTS.md` et `Moi.md`), puis :

- Si « continuer » : retourne à l'orchestrateur.
- Si « m'arrêter pour aujourd'hui » : dis comment reprendre (relancer le skill `initialisation`), laisse le statut en-tête à `en cours`, arrête-toi.
- Si « ne pas continuer » : mets `statut: sorti`, dis que le skill `initialisation` pourra être relancé, arrête-toi. Dans les deux cas, si l'enregistrement a échoué, rappelle l'absence de reprise garantie et affiche le point de reprise à conserver.
