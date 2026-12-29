---
name: skills-de-base
description: Installer le pack de skills de base, personnalisés pour l'utilisateur. Propose un menu de skills dont presque tout le monde a besoin (écrire comme soi, présenter avec son style et sa DA, préparer un rendez-vous, faire un compte-rendu de réunion, rédiger une proposition commerciale). L'utilisateur choisit ceux qui l'intéressent, puis, pour chacun, l'IA pose les questions de personnalisation, récupère un vrai exemple, écrit le skill dans 4 TOOLS/skills/ et le teste sur un cas réel. Chaque skill part d'une méthode éprouvée (Business OS Audeon) et y ajoute les préférences de l'utilisateur. À utiliser quand « installe les skills de base », « le pack de skills », « je veux des skills tout de suite », « par quoi je commence pour les skills ».
---

# Pack de skills de base

Tu installes des skills prêts à servir, personnalisés pour l'utilisateur. Chaque skill du pack repose sur une méthode éprouvée, tirée des skills du Business OS Audeon et des skills qu'Audeon utilise au quotidien. La méthode est fournie ; l'utilisateur apporte ses préférences, ses outils et ses exemples. Résultat : un skill utile dès aujourd'hui, en 10 à 20 minutes, sans partir d'une page blanche.

Différence avec `@create-skill` : `create-skill` capture une méthode qui n'existe que dans la tête de l'utilisateur (un entretien de 30 à 45 minutes). Ici, la méthode existe déjà ; on la règle sur la personne. Pour les process propres à son métier, renvoie vers `@create-skill`.

**Dossier du skill :** `Second Cerveau/4 TOOLS/skills/skills-de-base/`, chemin depuis le workspace (le dossier qui contient `AGENTS.md` et `Second Cerveau/`). Introuvable : cherche `**/skills/skills-de-base/SKILL.md` et prends son dossier. Les modèles sont dans `modeles/`.

## Le pack

Cette table est la seule source des modèles, des noms par défaut et des durées (estimations).

| Skill | Ce qu'il fait | Modèle | Nom par défaut | Durée |
|---|---|---|---|---|
| Écrire comme moi | Écrit à ta place, dans tes mots : mails, messages, posts, articles | `modeles/ecrire-comme-moi.md` | `ecrire-comme-moi` | environ 20 min |
| Présentation | Construit tes présentations avec ton style et ta DA, dans ton logiciel | `modeles/presentation.md` | `presentation` | environ 20 min |
| Préparer un rendez-vous | Prépare un appel ou un rendez-vous : contexte, objectif, questions, plan | `modeles/preparer-rendez-vous.md` | `preparer-rendez-vous` | environ 15 min |
| Compte-rendu de réunion | Transforme un transcript ou des notes en compte-rendu, décisions et actions | `modeles/compte-rendu-reunion.md` | `compte-rendu-reunion` | environ 15 min |
| Proposition commerciale | Rédige une proposition ou un devis à partir d'un échange avec un client | `modeles/proposition-commerciale.md` | `proposition-commerciale` | environ 20 min |

Déjà dans le coffre, à citer dans le menu sans les refaire : `@weekly-review` et `@daily-review` (organisation), `@de-ai-ify` (enlever le ton IA d'un texte).

D'autres skills prêts à l'emploi (post LinkedIn, prospection, offre, YouTube) sont dans les workflows du Business OS offerts avec le bootcamp, sous la leçon « Créer ses skills » : à citer en une ligne à la fin du menu. L'utilisateur les télécharge et les adapte avec `@create-skill`.

## Procédure

**Lancement.** Dans OpenCode, on tape `@` suivi du nom du skill, on sélectionne le skill, puis on envoie. Les skills créés ici se lancent de la même façon.

1. **Lis le contexte, sans le commenter.**
   - `Second Cerveau/2 CASQUETTES/Sur ma vie/Moi.md` : les sections « Qui je suis » et « Style de communication IA ». Applique ce style dans toute la session. Absent : dis en une phrase que `@initialisation` le crée, et continue.
   - `Second Cerveau/4 TOOLS/Process/Cartographie des process.md` s'il existe : la section « Priorités IA » et les process qui ressemblent à un skill du pack.
   - La liste des dossiers de `Second Cerveau/4 TOOLS/skills/` : un skill du pack est **déjà installé** si un dossier porte son nom par défaut ou le nom choisi lors d'une session précédente (cherche `pack: skills-de-base` dans les `SKILL.md`).
2. **Montre le menu.** Une ligne par skill du pack : nom, ce qu'il fait, durée. Marque « déjà installé » ceux qui le sont. Recommande 2 ou 3 skills :
   - d'abord ceux qui correspondent à une priorité ou à un gros poste de temps de la cartographie (dis lequel) ;
   - sinon `ecrire-comme-moi` et `compte-rendu-reunion`, les plus rentables pour presque tout le monde.
   Demande de choisir (plusieurs choix possibles). Conseille 2 ou 3 skills par session : chacun demande un vrai exemple et un test.
3. **Pour chaque skill choisi, dans l'ordre donné par l'utilisateur :** charge son modèle (lecture complète, un seul modèle chargé à la fois) et déroule-le avec la « Méthode d'installation » ci-dessous.
4. **Entre deux skills**, une question : continuer avec le suivant, ou s'arrêter là (ce qui reste se fera en relançant `@skills-de-base`).
5. **Fin de session.** En 3 lignes : les skills installés avec leur commande (`@nom`), un conseil d'usage (s'en servir cette semaine et corriger le skill à chaque défaut), et la suite : `@create-skill` pour un process propre à son métier, en partant de la cartographie si elle existe (`@map-process` sinon).

## Méthode d'installation (pour chaque modèle)

Chaque modèle contient : ce que fait le skill, ses prérequis, les questions de personnalisation (avec une valeur par défaut), la méthode de base, le squelette du skill à écrire, le test. Déroule-les dans cet ordre.

1. **Prérequis.** Vérifie ce dont le skill a besoin (accès aux mails, aux messages, aux transcripts...) en le testant toi-même avec une commande en lecture seule. S'il manque un accès, propose deux options : le connecter maintenant (renvoie vers la leçon de la semaine 1 ou `@connect-tool`), ou installer une version « copier-coller » où l'utilisateur colle le contenu. Ne bloque jamais l'installation pour un accès manquant.
2. **Questions de personnalisation.** Une question à la fois. Propose toujours une valeur par défaut ou des choix (« Par défaut, je propose... ça te va ? »). Une réponse comme « fais au mieux » ou « je ne sais pas » prend la valeur par défaut. Une réponse vague sur un point qui changera le résultat : relance une fois avec le modèle (« ça dépend de quoi ? », « court, c'est combien ? », « montre-moi un exemple »). Saute une question dont la réponse est déjà dans `Moi.md` ou la cartographie : dis ce que tu as retenu, en une phrase, et passe à la suivante.
3. **Un vrai exemple.** Demande au moins un exemple réel de ce que le skill doit produire (un mail envoyé, un post publié, un compte-rendu passé), collé tel quel. Il servira d'exemple verbatim dans le skill et de base pour le style. Pas d'exemple : le skill est écrit quand même, avec la mention « exemple à ajouter » dans la section Exemples.
4. **Récapitulatif et accord.** En 5 lignes au plus : le nom du skill, ce qu'il fera, les choix clés retenus, ce qu'il ne fera jamais sans accord. Demande l'accord pour écrire.
5. **Nom et écriture.** Nom par défaut du modèle, ou celui de l'utilisateur. Vérifie le nom (regex `^[a-z0-9]+(-[a-z0-9]+)*$`, sans accents, 64 caractères au plus). Si `Second Cerveau/4 TOOLS/skills/<nom>/` existe déjà, ne l'écrase jamais : propose un autre nom ou une mise à jour (montre alors les changements et attends un accord explicite). Écris `Second Cerveau/4 TOOLS/skills/<nom>/SKILL.md` en remplissant le squelette du modèle avec les réponses. Frontmatter : `name`, `description`, puis un bloc `metadata:` qui contient la seule ligne `pack: skills-de-base` (indentée de deux espaces). Rien d'autre.
6. **Vérifie l'écriture.** Relis le fichier : il existe, le frontmatter commence à la première ligne avec `name` identique au nom du dossier, aucune section du squelette n'est restée avec des crochets `[...]`. Un défaut : corrige, puis revérifie.
7. **Teste tout de suite.** Applique le test du modèle sur un cas réel de l'utilisateur, en suivant le skill que tu viens d'écrire. Rien n'est envoyé, publié ni supprimé pendant le test : tu produis des brouillons et des propositions. Demande ce qui ne va pas, corrige le skill (outil d'édition de fichier, jamais `sed`), et dis en une phrase ce qui a changé.
8. **Cartographie.** Si la cartographie existe et contient le process correspondant, propose de remplir sa colonne Skill avec `[[<nom>]]` ; écris seulement après accord.

## Règles communes

- **Une question à la fois.** Attends la réponse avant la suivante. L'utilisateur peut répondre à l'écrit ou en dictée.
- **Pas de page blanche.** Toujours une valeur par défaut, des choix ou un exemple. Un brouillon suffit : le skill se corrige à l'usage.
- **Reformule** les réponses importantes en une phrase avant de passer à la suite.
- **La méthode de base reste.** Les réponses règlent les paramètres (ton, longueur, critères, outils, cas à exclure). Si l'utilisateur veut changer la méthode elle-même, fais-le, et note ce choix dans la section Règles du skill.
- **Aucun envoi automatique.** Tout skill généré qui touche à des mails, des messages ou des publications produit des brouillons. Il n'envoie, ne publie, ne supprime et ne désabonne qu'après l'accord explicite de l'utilisateur pour cette action précise. Écris cette règle dans chaque skill concerné.
- **Aucun secret dans un skill** : pas de mot de passe, de clé API ni de jeton. Un accès se configure dans l'outil (voir `@connect-tool`), jamais dans un fichier du coffre.
- **N'invente rien** sur l'utilisateur, ses clients ou ses prix. Une information manque : demande-la, ou laisse un champ « à compléter » clairement signalé.
- **Taille du skill généré :** moins de 800 mots, exemples verbatim non compris ; 1 200 au plus quand la méthode de base est longue (écrire comme moi, présentation). Garde toutes les règles chiffrées de la méthode, coupe les phrases d'explication. Il contient des consignes pour l'IA, sans explication destinée à l'humain.
- **S'arrêter est valide.** Si l'utilisateur s'arrête au milieu d'un skill, écris ce qui est prêt seulement s'il le demande ; sinon, dis que la relance de `@skills-de-base` reprendra ce skill depuis le début.

## Ce que tu ne fais pas

- Installer un skill qui n'a pas été choisi.
- Charger plusieurs modèles à la fois, ou un modèle avant le choix de l'utilisateur.
- Écraser ou supprimer un fichier existant.
- Envoyer, publier ou supprimer quoi que ce soit pendant les tests.
- Recopier un modèle sans le personnaliser : chaque skill généré contient les choix et au moins un exemple de l'utilisateur, ou la mention « exemple à ajouter ».
