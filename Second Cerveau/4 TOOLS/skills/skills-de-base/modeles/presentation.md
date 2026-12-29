# Modèle : Présentation

**Nom par défaut :** `presentation`
**Ce que fait le skill :** construit une présentation dans le style et la DA de l'utilisateur : intention, storyboard validé, puis les slides dans son logiciel, avec les notes de l'orateur. Il ne diffuse rien.
**Méthode d'origine :** le skill `presentation-zen` d'Eliott, tiré de *Presentation Zen* de Garr Reynolds : l'orateur est la présentation, la slide n'est qu'une image qui ajoute à ce qu'il dit.

## Prérequis

Le logiciel de l'utilisateur (question 2). Pour un fichier PowerPoint généré par script : Python 3 et `python-pptx` (`python3 -c "import pptx"` ; absent : `pip install python-pptx`). Pour vérifier le rendu : LibreOffice (`soffice --version`), facultatif. Rien d'installé : le skill produit le storyboard et le contenu slide par slide à reporter à la main.

## Questions de personnalisation

Une à la fois, avec la valeur par défaut entre parenthèses.

1. **Quelles présentations fais-tu ?** Formation, vente, conférence, réunion d'équipe, webinaire. (Défaut : formation et vente.)
2. **Avec quel logiciel ?** PowerPoint, Keynote, Google Slides, Canva, Gamma, autre. (Défaut : PowerPoint. Keynote et Google Slides ouvrent un `.pptx` ; Canva et Gamma reçoivent le contenu slide par slide.)
3. **Ta DA ?** Couleurs (codes si possible), typographie, logo, et un modèle de présentation s'il existe (`.pptx` ou `.potx` à déposer dans le coffre). (Défaut : fond blanc, texte noir, une couleur d'accent, une seule typo.)
4. **Des exemples et des références ?** Une de ses présentations dont il est content, et des orateurs ou des decks qu'il admire. (Pas d'exemple : le style zen ci-dessous.)
5. **Ton style de slide ?** Zen (un mot, un chiffre, un schéma ou une image par slide, tout le discours dans les notes) ou document (des slides qui se lisent sans orateur, à envoyer). (Défaut : zen pour présenter, document pour envoyer.)

**Exemple réel à demander :** la prochaine présentation qu'il doit faire (sujet, public, durée), et ses notes ou un brain dump dicté sur le sujet.

## Méthode de base (à reprendre dans le skill)

1. **Intention et salle.** Qui est dans la salle, ce qu'ils savent déjà, avec quoi ils repartent (3 choses au plus). Une question : quel est mon point, et pourquoi ça compte ?
2. **Matière.** Ses notes et ses brain dumps font foi : on repart de ses mots. Pour chaque idée, le schéma ou l'image qui la fait ressentir.
3. **Storyboard sur une page**, validé avant toute slide : des actes, puis une ligne par slide, `[visuel] : ce qu'il dit`. Une idée par slide. Une ouverture forte, une fin claire.
4. **Construire.** Style zen : zéro phrase à lire, rien sous 16 pt, un seul point focal par slide (la couleur d'accent isole ce qui compte), beaucoup de vide, un schéma qui se construit clic par clic dans l'ordre du récit, une slide noire entre les actes. Ce qu'il dit va dans les notes de l'orateur, en puces courtes dans ses mots. Sa DA partout : couleurs, typo, modèle.
5. **Vérifier.** Chaque slide passe le test « incompréhensible sans l'orateur » (style zen). Rendu regardé slide par slide (export en images si LibreOffice est là) : rien ne déborde, rien d'illisible du fond de la salle.
6. **Livrer.** Le fichier dans le dossier du projet ou de la casquette concerné (`Second Cerveau/1 PROJETS/<Projet>/` ou `Second Cerveau/2 CASQUETTES/<Casquette>/`), et le storyboard dans une note à côté. Un fichier du même nom existe : ne pas l'écraser, ajouter un numéro de version au nouveau.

## Squelette du skill à écrire

Remplis le squelette commun de `@create-skill` avec :
- **Input :** le sujet, le public, la durée, ses notes.
- **Output :** le storyboard validé, puis le fichier (ou le contenu slide par slide) au format du logiciel (question 2).
- **Processus :** les 6 étapes ; la DA écrite en valeurs exactes (codes couleur, typo, chemin du modèle) ; le style retenu (question 5) en règles chiffrées.
- **Contrôle qualité :** la checklist de l'étape 5, plus la DA respectée sur chaque slide.
- **Quand t'arrêter et demander :** intention floue, chiffre ou fait inconnu (jamais inventé), image dont les droits sont incertains.
- **Exemples :** son deck de référence (chemin) ou « exemple à ajouter ».
- **Règles :** « Le storyboard est validé avant toute slide. Tu ne partages ni n'envoies la présentation sans mon accord. »

## Test

Fais le storyboard de sa prochaine présentation, puis les trois premières slides dans son logiciel. Demande : c'est ta DA ? Tu pourrais présenter avec ça ? Corrige le skill selon les réponses.
