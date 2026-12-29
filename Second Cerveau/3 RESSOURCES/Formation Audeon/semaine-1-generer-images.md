## Générer des images et des vidéos avec ton IA

Tu veux que ton IA puisse créer des images **et** des vidéos directement depuis ton coffre — pour illustrer une note, mocker un visuel produit, générer un asset LinkedIn, faire la miniature d'une vidéo YouTube, animer une photo de produit, ou produire un clip teaser. La logique est simple : **on lui donne un outil**. Cet outil, c'est **[fal.ai](https://fal.ai)**.

Pourquoi fal.ai et pas X autre provider :

- **Tous les modèles SOTA** en un seul endroit, images comme vidéos
- **Une seule facture** à la consommation, pas d'abonnement fixe
- **MCP officiel hosté** prêt à brancher sur Claude Code, OpenCode, Cursor — l'IA appelle elle-même les modèles, choisit le bon, télécharge les résultats dans ton coffre
- Les nouveaux modèles arrivent généralement chez fal **avant** chez les concurrents

---

## Étape 1 : Créer un compte fal.ai et générer une clé

1. Va sur [fal.ai](https://fal.ai) et crée ton compte (Google ou GitHub)
2. Va dans [Dashboard → Keys](https://fal.ai/dashboard/keys) et génère une API key
3. Mets quelques euros de crédit pour commencer (10 € suffisent pour des centaines d'images ou plusieurs dizaines de secondes de vidéo)
4. Stocke la clé dans Bitwarden ou ton keyring

> **Aucun abonnement.** Tu paies à la consommation, des fractions de centime par image, quelques centimes par seconde de vidéo.

---

## Étape 2 : Laisse ton IA brancher le MCP fal.ai

fal propose un **MCP officiel hosté** (HTTP remote, pas besoin d'installer un package). Le plus simple : tu colles le prompt ci-dessous dans OpenCode (ou Claude Code), ton IA détecte ta config, patche le bon fichier, vérifie que ça marche.

  Prompt à coller dans OpenCode

```
J'aimerais que tu branches le MCP officiel fal.ai sur mon système
pour que tu puisses générer des images et des vidéos.

1. Voici ma clé API fal : YOUR_FAL_KEY
   (récupérée sur https://fal.ai/dashboard/keys, garde-la en sécurité)

2. Détecte mes outils IA installés (OpenCode, Claude Code, Claude Desktop)
   et patche le bon fichier de config pour chacun. Le MCP est en
   transport HTTP remote, à l'URL :
   https://mcp.fal.ai/mcp
   avec header : Authorization: Bearer 

3. Documentation officielle si tu as un doute sur le format :
   https://fal.ai/docs/documentation/setting-up/mcp

4. Une fois patché, indique-moi clairement qu'il faut que je
   redémarre OpenCode / Claude Code pour que le MCP soit pris en compte.

5. Au redémarrage, fais un petit test de génération (par exemple une
   image de chat avec Nano Banana) pour valider que ça marche.

Ne touche pas aux autres MCPs déjà configurés. Si la config existe
déjà, fais juste un merge propre.
```

> Si tu as le skill `/connect-tool` du vault, tu peux aussi lancer simplement `/connect-tool fal-ai` — il fait pareil mais avec son propre workflow.

### Ce que ça donne

Une fois connecté, ton IA a accès à :

- **Search models** : elle explore le catalogue fal pour trouver le modèle adapté à ta demande
- **Check schemas** : elle lit la doc d'un modèle pour appeler les bons paramètres du premier coup
- **Run inference** : elle déclenche la génération (image ou vidéo)
- **Upload files** : pour les modèles image-to-image et image-to-video
- **Browse docs** : elle reste à jour sans que tu doives lui expliquer

Concrètement : tu dis « génère-moi une image de... » ou « anime cette photo en clip 5s », l'IA choisit le modèle pertinent, appelle fal, télécharge le résultat, range-le dans `3 RESSOURCES/Images/` ou la casquette pertinente.

---

## Étape 3 : Découvre les modèles disponibles

Le paysage des modèles bouge **chaque mois**. Plutôt que de te donner une liste qui sera périmée dans 8 semaines, va voir ce qui est dispo aujourd'hui directement à la source :

  [
    Explorer le catalogue fal.ai →
  ](https://fal.ai/explore)

Tu y trouves toujours les derniers modèles SOTA pour :

- **Image text-to-image** : génération à partir d'un prompt texte
- **Image editing / image-to-image** : modifier une image existante (changer le fond, retoucher, styliser)
- **Texte dans l'image** : pour les visuels avec slogan, titre, logo
- **Vidéo text-to-video** : génération de clip à partir d'un prompt
- **Vidéo image-to-video** : animer une photo
- **Lipsync / avatar parlant** : faire parler un visage
- **Audio / musique** : voix off, jingles, ambiances

Tu n'as pas à mémoriser les noms — ton IA explore le catalogue via `search models` et choisit la bonne option. Si tu veux forcer un modèle précis, mentionne-le dans le prompt (« génère avec Ideogram », « utilise Veo 3 »).

---

## Étape 4 : Expérimente et fabrique tes propres skills

L'IA a accès à fal. Tu vas vite identifier 3-5 cas que tu refais souvent : miniature YouTube, asset LinkedIn, mockup produit, illustration de note, clip teaser, animation produit. **Crée un skill par cas.** Tu lances `/miniature-youtube`, l'IA sait exactement quel modèle utiliser, quel ratio, où ranger le résultat.

### Exemple : prompt pour qu'elle te crée un skill

```
J'ai connecté fal.ai. Je veux un skill /miniature-youtube qui :
- Me demande le titre de la vidéo + 2-3 mots-clés visuels
- Va voir sur fal.ai/explore quel est le meilleur modèle SOTA
  pour du texte propre dans une image à l'été 2026
- Génère au format 1280x720, style dynamique
- Range le résultat dans 2 CASQUETTES/Contenus/Youtube/miniatures/
- Renvoie le path final + coût estimé

Crée ce skill dans 4 TOOLS/skills/miniature-youtube/SKILL.md
en suivant la convention de mes autres skills.
```

L'IA crée le skill, tu valides, et la prochaine fois tu lances juste `/miniature-youtube` au lieu de re-spécifier tout.

Autres skills typiques à créer pour toi-même :

- `/asset-linkedin` — visuel carré ou portrait pour post LinkedIn
- `/mockup-produit` — photo produit en lifestyle ou e-commerce
- `/clip-pub` — clip vertical 9:16 de 6-8s pour social
- `/anim-produit` — image-to-video à partir d'une photo
- `/broll-ia` — clips d'illustration courts pour vidéos longues

---

## Cas d'usage typiques

### Image — miniature avec texte

```
Génère une miniature YouTube pour ma vidéo intitulée
"Pourquoi je vide mon coffre Obsidian tous les mois".
Style : dynamique, visage humain au centre, texte court bien lisible.
Choisis le meilleur modèle dispo sur fal pour du texte dans l'image
(genre Ideogram). Range dans Youtube/miniatures/.
```

### Image — édition d'une photo existante

```
J'ai pris une photo de mon nouveau produit dans 5 ATTACHMENTS/photo-produit.jpg
Génère 3 variantes :
- même produit sur un fond blanc épuré (e-commerce)
- même produit en lifestyle dans une cuisine moderne
- même produit en gros plan macro
Utilise un modèle d'édition qui garde le produit identique
(genre FLUX Kontext si toujours dispo, sinon ce que fal recommande).
```

### Vidéo — clip teaser

```
Génère un clip vertical 9:16 de 6 secondes pour annoncer le lancement
de mon coaching. Style authentique, lumière naturelle, plans visage et
mains qui prennent des notes. Choisis le bon rapport qualité/prix sur
fal (Kling, Wan ou équivalent). Range dans 2 CASQUETTES/Marketing/clips/.
Dis-moi le coût exact avant de générer.
```

### Vidéo — animer une photo

```
J'ai une photo de mon produit dans 5 ATTACHMENTS/produit.jpg
Anime-la en image-to-video pour faire un clip de 5s :
rotation lente, fond progressivement net. Format 1:1 pour Instagram.
Prends le meilleur modèle image-to-video dispo sur fal aujourd'hui.
```

---

## Sécurité et coûts

- **Clé API** : dans Bitwarden ou keyring système. Jamais dans un repo public.
- **Fichiers générés** : range-les dans `3 RESSOURCES/` ou la casquette concernée. Ton IA peut le faire automatiquement si tu le précises dans `AGENTS.md`.
- **Coût** : surveille le dashboard fal le 1er mois pour calibrer. La plupart restent sous 20 €/mois en usage perso. Les vidéos (surtout Veo 3) montent vite — demande toujours à l'IA d'estimer le coût avant de lancer une série.
- **Modération** : fal applique les politiques des modèles upstream (visages célèbres, contenu sensible). Certaines générations peuvent être bloquées.

---