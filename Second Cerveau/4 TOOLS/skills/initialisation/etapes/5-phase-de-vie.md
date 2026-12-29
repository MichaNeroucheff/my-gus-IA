# Bloc 5 : Phase de vie

**Durée annoncée :** environ 15 minutes.
**Livrable :** la phase de vie nommée, son intention remplie, le dossier renommé et les configs Obsidian à jour.

**Rappel des règles** (détail dans `SKILL.md`) : une question à la fois ; reformuler, écrire puis proposer la relecture (aperçu et accord avant, pour les écritures sensibles : renommage et configs ci-dessous) ; ne jamais écraser ni supprimer ; éditer avec l'outil d'édition de fichier, jamais `sed` (le shell sert uniquement au renommage du dossier, selon l'OS de la fiche) ; mettre la fiche à jour avant la question suivante ; un brouillon suffit et s'arrêter est valide.

Marque le bloc 5 `en cours` dans la fiche. Les étapes « Écrire » sont numérotées 1 à 5 : si le bloc est repris, la ligne « Reprise » dit laquelle est faite, et les preuves (`references/suivi.md`) confirment le renommage.

**Carte du bloc.** Au début du bloc, et à la reprise, dis : « Bloc 5 : phase de vie. Tu nommes la période que tu vis et ce que tu veux en faire. Tu repars avec ta phase nommée, son intention écrite et ton journal rangé dans le bon dossier. » Sans durée.

## Avant de commencer

1. Liste les dossiers de `Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/` et leurs fichiers d'intention. Identifie la phase dont l'intention porte `status: active`. S'il n'y a pas exactement une phase active, montre les possibilités et demande laquelle utiliser avant toute écriture. Le numéro le plus élevé est un indice, pas une preuve suffisante.
2. Lis son fichier d'intention réel (par exemple `1 Intention.md` pour la phase initiale, `[N] Intention.md` pour une phase ultérieure), et `Life Phases/Life Phases.md`. Lis aussi la ligne **Journée idéale :** de la section « Vision long-terme » de `Moi.md`, si elle existe.
3. Vérifie séparément le dossier, l'intention, la valeur `folder` de `.obsidian/daily-notes.json`, `weeklyNoteFolder` de `.obsidian/plugins/calendar/data.json` et le lien de l'index. Même si le dossier est déjà nommé, les réglages peuvent être restés à l'ancien chemin après une interruption. Montre ce qui est fait et ce qui reste ; propose de compléter seulement les sous-étapes manquantes, avec aperçu et accord pour toute modification sensible. Si un fichier de réglages manque, signale-le et demande la suite, sans inventer une configuration.

## Explication

Adapte, ne récite pas :

> Dans ton vault, ton journal est organisé par **phases de vie**. Une phase est une période avec un focus particulier : elle peut durer 3 semaines ou 6 mois. Quand ton énergie ou ton focus change (nouveau projet, déménagement, changement de cap), tu ouvres une nouvelle phase avec le skill `new-life-phase`. Chaque phase a son dossier avec une intention, et c'est là que vivent tes notes du jour et de la semaine.
>
> Exemples : « Lancement solo », « Prépa concours », « Transition pro », « Exploration créative ».

## Déroulé

Pose les questions une par une, avec reformulation après chacune :

1. **Nom :** « Donne un nom à ta phase actuelle : un mot ou une expression qui résume cette période. »
2. **Période :** « Quand ça a commencé, et jusqu'à quand estimes-tu que ça durera ? » (une estimation floue suffit)
3. **Intention :** « Qu'est-ce que tu veux accomplir ou vivre pendant cette phase ? »
4. **Journée idéale :**
   - Si `Moi.md` contient déjà une journée idéale (bloc 4 fait) : résume-la en deux phrases et demande « Elle vaut pour cette phase, ou tu l'ajustes ? ». Ne la redemande pas de zéro. Si l'élève l'ajuste, l'ajustement va dans l'intention de la phase ; ne modifie pas `Moi.md`.
   - Sinon (bloc 4 non fait ou passé) : « Décris ta journée idéale pendant cette période, du réveil au coucher. »
5. **Objectifs :** « Quels sont tes 2 ou 3 objectifs principaux ? »
6. **Stratégies :** « Que veux-tu faire quand tu es surchargé ? dispersé ? fatigué ? dans le flow ? » Une ou deux puces par situation ; l'élève peut passer certaines.

Le **nom** doit rester un nom de dossier valide : sans `/ \ : * ? " < > |`. S'il en contient, propose une version nettoyée.

## Écrire, dans cet ordre

**1. L'intention.** Dans le fichier d'intention identifié, remplace les textes entre crochets par le contenu : « Période estimée » (début - fin estimée), « Mon intention », « Ma journée idéale pendant cette période », « Mes objectifs principaux » (une ligne `- [ ] objectif` par objectif, retire la ligne d'exemple), et les quatre situations (« Je suis surchargé », « Je suis dispersé », « Je suis fatigué », « Je suis dans le FLOW »). Garde le frontmatter `status: active` et les titres. Si le contenu existe, applique la règle « contenu déjà présent » ; ne le refais pas à la reprise. Une fois écrit et vérifié (voir « Vérifier chaque écriture »), dis ce qui est enregistré et le chemin du fichier, et propose la relecture (« Tu veux la relire, ou on continue ? »).

**2. Le renommage du dossier, seulement s'il reste nécessaire.** Conserve le numéro actuel `[N]` et vérifie que la destination n'existe pas. Si elle existe, arrête-toi et demande un autre nom, sans fusion ni déplacement dans le dossier existant. Montre les chemins exacts source/destination et les réglages à mettre à jour, puis attends l'accord. Les commandes ci-dessous sont des exemples pour la phase initiale seulement : adapte les chemins observés, jamais un numéro supposé. Si le dossier a déjà le bon nom, saute uniquement le renommage, pas les vérifications suivantes.

- Windows (PowerShell) : `Rename-Item -LiteralPath "Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/1 Phase initiale" -NewName "1 [Nom]"`
- macOS ou Linux : `mv "Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/1 Phase initiale" "Second Cerveau/2 CASQUETTES/Sur ma vie/Life Phases/1 [Nom]"`

Si le renommage échoue, n'effectue pas les étapes 3 et 4. Dis que le dossier est peut-être ouvert ailleurs, propose de fermer Obsidian puis de réessayer, ou de renommer le dossier à la main dans Obsidian (clic droit, renommer), puis reprends à l'étape 3.

**3. Les configs Obsidian.** Après aperçu des valeurs avant/après et accord, fais pointer `folder` dans `Second Cerveau/.obsidian/daily-notes.json` et `weeklyNoteFolder` dans `Second Cerveau/.obsidian/plugins/calendar/data.json` vers le dossier réel de la phase, en chemins relatifs au coffre. Vérifie chaque valeur séparément ; ne change pas celle qui est déjà correcte. Édition ciblée, rien d'autre ne change. Note chaque sous-étape réussie dans « Reprise » avant de continuer.

**4. `Life Phases.md`.** Dans `Life Phases/Life Phases.md`, mets à jour uniquement la ligne de cette phase : nom et période validés, lien vers le fichier d'intention réel. Conserve les lignes historiques. Ne touche pas aux éléments déjà corrects.

**5. Vérifier.** Confirme que l'intention et le dossier attendus existent, que les deux valeurs de configuration et le lien de l'index désignent ce dossier. Borne les contrôles à ces cibles : les instructions du skill, les templates et les archives peuvent conserver `1 Phase initiale`. Corrige les chemins de la colonne « Fichiers produits » de la fiche. Une seule sous-étape en échec laisse le bloc `en cours` avec la reprise précise, même si le renommage a réussi.

Termine par : « Redémarre Obsidian pour que les notes du jour et de la semaine se créent dans le nouveau dossier. »

## Fin de bloc

Fin de bloc. Fichiers produits : l'intention, `Life Phases.md`, les deux configs.
