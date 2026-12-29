> **Leçon bonus.** Ce workflow fonctionne même si tu n'as jamais touché à du code. Tu as besoin de Claude Code (ou OpenCode), d'un compte GitHub, et d'un compte Cloudflare.

---

## Créer un site pro en 3 prompts

Voici le workflow qu'on utilise chez Perspectives pour créer toutes nos pages de vente, y compris ce site. Le principe : concevoir visuellement dans un outil IA dédié au design, exporter le HTML, puis le convertir en site Astro déployé sur Cloudflare. Résultat : beau, rapide, gratuit à héberger, et maintenable par l'IA.

La démo complète en vidéo :

  
[Vidéo : Créer un site avec l'IA : workflow Aura + Astro + Cloudflare](https://www.loom.com/embed/1c439000cfc94322b57dfcecc7864038)

---

## L'architecture en 3 étapes

  
    Étape 1 : Design
    Aura Builder
    Tu choisis un template, tu parles à l'IA, tu obtiens une V1 belle en 3 prompts
  
  ↓ Export HTML
  
    Étape 2 : Conversion
    Claude Code
    Tu lui donnes le HTML, elle convertit en Astro et configure le déploiement Cloudflare
  
  ↓ Git push
  
    Étape 3 : Hébergement
    Cloudflare Pages
    Déploiement automatique à chaque push. CDN mondial. Gratuit.
  

---

## Étape 1 : Créer le design avec Aura Builder

[Aura Builder](https://aura.build) est un outil de création de sites web qui utilise l'IA pour générer du code propre à partir de tes descriptions. C'est différent des builders visuels classiques (Wix, Webflow) : ici, l'IA génère du vrai HTML/CSS que tu peux exporter et modifier librement.

**Pourquoi Aura et pas autre chose ?**

Le point le plus important dans la création d'un site, c'est d'avoir un **design système cohérent** dès le départ. Aura résout ça automatiquement : quand tu pars d'un template, toutes les pages que tu créeras ensuite reprennent automatiquement les mêmes couleurs, typographies, espacements. Tu n'as jamais à réfléchir à la cohérence visuelle.

### Le workflow dans Aura

1. Va sur [aura.build](https://aura.build) et crée un compte
2. Choisis un template qui correspond à la direction artistique que tu veux
3. Donne tes specs à l'IA en décrivant ta page :

```
Crée une page de vente pour [nom de ton produit/service].
Voici les sections que je veux :
- Hero avec titre accrocheur et sous-titre
- 3 problèmes que mon client rencontre
- Ma solution et comment ça marche
- Témoignages
- CTA final avec prix

Voici le contenu détaillé : [ton contenu]
```

4. L'IA génère une V1. Affine en 2-3 prompts supplémentaires.
5. Quand tu es satisfait : **Download HTML** (bouton en haut à droite)

> **Le secret :** ne passe pas des heures à peaufiner dans Aura. L'objectif c'est d'avoir un HTML propre avec ton design système. Le vrai affinement se fait dans Claude Code ensuite.

---

## Étape 2 : Convertir en Astro avec Claude Code

Tu as ton fichier HTML. Maintenant tu vas demander à Claude Code de le transformer en site Astro, un framework moderne, ultra-rapide, et idéal pour les sites statiques.

**Pourquoi Astro ?** C'est le framework le plus rapide pour les sites orientés contenu. Zéro JavaScript côté client par défaut, déploiement instantané, et surtout : Claude Code le connaît très bien et peut créer de nouvelles pages en respectant ton design système existant.

### Le prompt à donner à Claude Code

Lance Claude Code dans un nouveau dossier vide et donne-lui ce prompt :

```
J'ai un site HTML exporté depuis Aura Builder.
Je veux que tu le convertisses en site Astro et que tu configures
le déploiement sur Cloudflare Pages.

Voici ce que je veux :
1. Crée un projet Astro dans ce dossier
2. Convertis le fichier HTML joint en composants Astro
   (header, footer, sections réutilisables)
3. Configure le repo GitHub (initialise git, crée le .gitignore)
4. Configure Cloudflare Pages pour un déploiement automatique
   à chaque git push
5. Documente le design système (couleurs, polices, espacements)
   dans un fichier DESIGN-SYSTEM.md pour que je puisse créer
   de nouvelles pages cohérentes

Voici le contenu du fichier HTML :
[colle le contenu de ton fichier HTML ici]
```

L'IA va :
- Créer la structure du projet Astro
- Extraire les composants réutilisables
- Configurer `wrangler.toml` pour Cloudflare
- Te guider pour connecter GitHub à Cloudflare Pages

---

## Étape 3 : Déploiement sur Cloudflare Pages

Cloudflare Pages est la solution d'hébergement la plus rapide et la moins chère qui existe : c'est gratuit pour un usage normal.

**Pourquoi Cloudflare ?** C'est le CDN (réseau de distribution de contenu) utilisé par une grande partie d'internet. Ton site sera servi depuis un datacenter proche de chaque visiteur. Résultat : vitesse maximale, coût zéro.

### Configuration une fois pour toutes

1. Crée un compte sur [cloudflare.com](https://cloudflare.com)
2. Va dans **Pages** → **Create a project** → **Connect to Git**
3. Connecte ton repo GitHub
4. Configure le build :
   - **Framework preset :** Astro
   - **Build command :** `npm run build`
   - **Build output directory :** `dist`
5. Clique sur **Save and Deploy**

C'est tout. À partir de maintenant, chaque `git push` déclenche un déploiement automatique en ~30 secondes.

---

## Créer de nouvelles pages ensuite

C'est là que le système devient vraiment puissant. Une fois le design système en place, ton IA peut créer n'importe quelle nouvelle page en quelques prompts, en respectant automatiquement le design.

```
Crée une nouvelle page /[nom-page] pour mon site Astro.
Le design système est documenté dans DESIGN-SYSTEM.md.

Voici ce que je veux sur cette page :
[décris ta page]
```

L'IA lit ton design système, crée la page dans le bon format Astro, et la page est en ligne après le prochain `git push`.

  Exemple concret chez Perspectives
  
    ✓ Page de vente principale : créée avec Aura en 3 prompts
    ✓ Page d'accès bootcamp pour membres Académie : créée par Claude Code en 1 prompt à partir du design système
    ✓ Pages de landing pour chaque offre : même workflow, 15 minutes chacune
  

---

## Récapitulatif

  
    🎨
    Aura Builder
    Design + export HTML
Gratuit pour commencer
    [aura.build](https://aura.build)
  
  
    ⚡
    Astro
    Framework ultra-rapide
Parfait pour sites statiques
    [astro.build](https://astro.build)
  
  
    ☁️
    Cloudflare Pages
    Hébergement gratuit
CDN mondial, déploiement auto
    [pages.cloudflare.com](https://pages.cloudflare.com)
  

---