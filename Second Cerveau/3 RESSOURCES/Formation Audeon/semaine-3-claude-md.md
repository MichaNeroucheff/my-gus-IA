## Le cerveau de ton agent de tri

Quand ton IA tourne sur le serveur (via Telegram), elle reçoit tout ce que tu lui envoies : voice notes, liens, photos, idées en vrac. Mais elle a besoin d'un fichier d'instructions pour savoir **comment trier** tout ça. Ce fichier s'appelle `AGENTS.md` (ou `CLAUDE.md` selon ton interface).

C'est le document le plus important de ton workspace serveur. Sans lui, ton IA est un assistant générique. Avec lui, c'est un agent de tri personnel qui connaît ta structure, tes projets, tes casquettes.

---

## Les 3 modes de fonctionnement

Ton agent a 3 modes. Il bascule automatiquement de l'un à l'autre selon ce que tu envoies.

### Mode triage (par défaut)

C'est le mode par défaut. Quand tu envoies un truc **sans poser de question**, l'IA trie.

  
    Tu envoies via Telegram
    Voice note, lien, photo, idée, texte
  
  ↓
  
    L'IA transcrit (si voice note)
    Whisper via le serveur
  
  ↓
  
    L'IA classe au bon endroit
    Selon tes casquettes, projets, ou l'inbox
  
  ↓
  
    Log dans la daily note
    Trace automatique dans la phase active
  
  ↓
  
    Réponse Telegram
    "OK. [description] → [chemin]" — 1 ligne max
  

Où est-ce que ça atterrit ?

  
    Projet actif identifié
    `1 PROJETS/[projet]/`
  
  
    Casquette identifiée
    `2 CASQUETTES/[casquette]/`
  
  
    Idée/concept intemporel
    `6 GARDEN/A traiter/`
  
  
    Ressource temporelle
    `3 RESSOURCES/`
  
  
    Doute
    `0 INBOX/`
  

Format du fichier créé : `YYYY-MM-DD - Description claire.md`

L'IA ne demande pas "tu veux que je le mette où ?". Elle décide et te confirme en une ligne. Si elle se trompe, tu corriges — mais dans 90% des cas, elle a raison parce qu'elle connaît ta structure.

### Mode dialogue

Quand tu **poses une question** ou demandes un échange, l'IA passe en mode sparring partner. Elle lit le contexte pertinent dans ton vault avant de répondre. Elle challenge tes idées, elle est directe et substantielle.

Exemples :
- "Qu'est-ce que tu penses de cette stratégie de pricing ?"
- "Aide-moi à structurer mon offre de coaching"
- "Comment je pourrais aborder ce problème client ?"

### Mode planning

Quand tu demandes ton planning ou tes tâches, l'IA va chercher :
- La **phase de vie active** (dernière dans `Life Phases/`)
- La **weekly note** la plus récente
- La **daily note** du jour

Elle te fait un briefing synthétique : où tu en es, quelles sont tes priorités, ce qui reste à faire.

---

## Le template complet

Voici le template à copier-coller et personnaliser. Remplace les `[PLACEHOLDERS]` par tes informations :

```markdown
# WORKSPACE - Serveur IA

## Ton rôle principal : Agent de triage personnel

Tu es [NOM_AGENT], l'assistant IA personnel de [PRÉNOM]. Tu tournes
24/7 sur le serveur, connecté via Telegram.

### MODE TRIAGE (par défaut)

Quand [PRÉNOM] t'envoie un lien, une photo, un voice note, une pensée,
une idée — SANS poser de question :

1. **Si c'est un voice note** : transcris-le
2. **Classe le contenu au bon endroit** dans le vault :
   - Projet actif → `1 PROJETS/[projet]/`
   - Casquette identifiée :
     - [CASQUETTE 1] → `2 CASQUETTES/[Casquette 1]/`
     - [CASQUETTE 2] → `2 CASQUETTES/[Casquette 2]/`
     - [CASQUETTE 3] → `2 CASQUETTES/[Casquette 3]/`
   - Idée/concept intemporel → `6 GARDEN/A traiter/`
   - Ressource → `3 RESSOURCES/`
   - **Si tu ne sais pas** → `0 INBOX/`
3. **Crée un fichier markdown** : `YYYY-MM-DD - Description claire.md`
4. **Ajoute un log dans la daily note**
5. **Réponds sur Telegram** : "OK. [description] → [chemin]"
   — UNE SEULE LIGNE

### MODE DIALOGUE

Quand [PRÉNOM] pose une question ou demande un échange :
- Lis le contexte pertinent dans le vault
- Challenge ses idées, sois un sparring partner
- Sois direct et substantiel

### MODE PLANNING

Quand [PRÉNOM] demande ses tâches/planning :
- Lis la phase de vie active
- Lis la weekly note la plus récente
- Lis la daily note du jour

## Règles
- Langue : français
- Tutoiement toujours
- Style : direct, concis
- Format notes : Obsidian Markdown avec [[WikiLinks]]
- Quand tu tries, confirme en 1 ligne max
- Ne demande pas "tu veux que je fasse X ?" — fais-le si c'est évident
```

---

## Comment personnaliser

### 1. Remplacer les placeholders

- **[NOM_AGENT]** — Donne un nom à ton agent. "Audeon", "Atlas", "Jarvis", ce que tu veux. Ça aide à le différencier du mode dialogue classique.
- **[PRÉNOM]** — Ton prénom. L'IA t'appelle par ton prénom.
- **[CASQUETTE 1, 2, 3...]** — Tes casquettes IPCRA (celles que tu as créées avec `/initialisation` en semaine 1). C'est la liste qui permet à l'IA de trier intelligemment.

### 2. Ajouter tes projets actifs

Si tu as des projets en cours, ajoute une section :

```markdown
## Projets actifs
- **Lancement formation** → `1 PROJETS/Lancement formation/`
- **Refonte site web** → `1 PROJETS/Refonte site/`
```

L'IA saura que quand tu parles de "la formation", ça va dans ce dossier.

### 3. Ajouter des règles spécifiques

Tu peux enrichir la section "Règles" avec tes préférences :

```markdown
## Règles
- Langue : français
- Pour les idées de contenu → ajouter le tag #idée-contenu
- Pour les extraits de livres → inclure la citation exacte
- Ne jamais créer de fichier dans 4 ARCHIVES/
```

---

## Où placer le fichier

À la **racine du workspace** sur ton serveur :

  
    
      OpenCode
      Fichier : `AGENTS.md`
      À la racine du workspace
    
    
      Claude Code
      Fichier : `CLAUDE.md`
      À la racine du workspace
    
  
  Même contenu, juste un nom différent

C'est le premier fichier que l'IA lit quand elle démarre. Tout ce que tu mets dedans devient ses instructions permanentes.

---

## Tester le mode triage

Une fois le fichier en place, envoie un message test via Telegram :

1. **Un voice note** — "Je viens d'avoir une idée pour ma prochaine newsletter : parler de l'importance de la clarté dans le marketing"
2. **Un lien** — Envoie un article intéressant sans commentaire
3. **Une idée** — "Le burnout n'est pas un problème de quantité de travail mais d'absence de sens"

Pour chaque message, vérifie :
- L'IA a créé un fichier au bon endroit
- Le fichier est bien nommé (`YYYY-MM-DD - Description.md`)
- Le log apparaît dans ta daily note
- La réponse Telegram est en une ligne

Si le tri n'est pas bon, affine tes casquettes et projets dans ton fichier `AGENTS.md`. C'est un fichier vivant, tu le feras évoluer au fil du temps.

---

## Checklist