Cette leçon est une leçon d'introduction et **d'arbitrage** : comprendre ce qu'est le contexte dynamique, savoir à quel moment il faut changer un peu de système pour le rendre plus accessible à l'IA, et à quel moment il vaut mieux garder ton système existant et simplement apprendre à l'IA à l'utiliser.

## Le problème du contexte dynamique

Tu as créé tes premiers agents. Ils lisent des fichiers dans ton vault, ils suivent ta méthode, ils produisent des résultats. Mais il y a un problème.

Ton vault Obsidian contient tes notes, tes réflexions, tes process. C'est ton cerveau externalisé. Mais il manque un type de données crucial : **les données structurées qui viennent de l'extérieur**.

Les feedbacks de tes clients. Les réponses à tes questionnaires. Les résumés de tes réunions. Les métriques de ton activité. Les informations de ton équipe.

Ces données ne sont pas dans ton vault. Elles sont dispersées : dans des emails, des formulaires, des appels, des Google Sheets. Et tant qu'elles restent dispersées, tes agents ne peuvent pas y accéder.

Le contexte dynamique, c'est la pièce manquante entre un agent qui travaille avec tes notes locales et un agent qui a une vision complète de ton activité. Et il y a deux étapes : d'abord **donner accès** à ces données à l'IA, ensuite faire en sorte qu'elles soient **organisées** pour qu'elle retrouve ce qu'elle cherche en une ou deux requêtes, sans chercher quatre ans.

### L'exemple qui chiffre le problème : les 5 Excel

Imagine que tu t'organises sur des tableurs : un Excel fournisseurs, un Excel commandes, un Excel devis, un Excel factures, et un Excel de suivi par client. Quand tu demandes à l'IA un point de suivi client, elle doit ouvrir **cinq fichiers**, les lire en entier, les comprendre, puis reconstituer la donnée. Résultat : peut-être **100 000 tokens et 5 minutes** pour une simple réponse de suivi.

La même question sur une donnée centralisée et interconnectée : l'IA va voir la fiche du client, suit les liens vers son devis, son fournisseur, son suivi, lit les trois records. **Deux à cinq requêtes, 30 secondes, 1 000 tokens.** Même question, même réponse, deux mondes. L'objectif : un modèle de données dynamique qui représente parfaitement la réalité de ton business.

---

## La base de données dynamique

La solution, c'est de **centraliser** ces données dans un seul endroit : une base de données dynamique.

Pas un tableur. Pas un Google Sheet. Une vraie base de données structurée, avec des tables, des champs typés, des relations entre les tables, et surtout — une API que tes agents peuvent interroger.

### Pourquoi une base de données et pas le vault ?

  
    
      📝
      Vault Obsidian
      
        Texte libre, non structuré
        Notes, réflexions, process
        Pensée créative
        = Cerveau
      
    
    
      🗄️
      Base de données
      
        Colonnes, types, relations
        Clients, métriques, feedbacks
        Données structurées
        = Mémoire opérationnelle
      
    
  
  Deux outils complémentaires, pas concurrents

Le vault Obsidian est parfait pour les notes, les réflexions, les process. C'est du texte libre, non structuré. Parfait pour la pensée.

Mais pour des données structurées — une liste de clients avec leurs emails, dates d'inscription, réponses à un questionnaire — tu as besoin d'une base de données. Avec des colonnes, des types, des filtres, des vues.

---

## C'est quoi, concrètement, une base de données ?

Si tu n'as jamais utilisé de base de données, pas de panique. C'est beaucoup plus simple que ça en a l'air.

**Une base de données, c'est juste un ensemble d'objets qui ont des propriétés.**

Pense à Google Sheets. Chaque **ligne** est un objet (un client, un produit, une commande). Chaque **colonne** est une propriété de cet objet (nom, email, adresse...).

Exemple — une table `Clients` :

| ID | Nom | Email | Téléphone | Adresse | Code postal |
|----|-----|-------|-----------|---------|-------------|
| 1 | Marie Dupont | marie@example.com | 06 12 34 56 78 | 12 rue des Lilas | 75011 |
| 2 | Thomas Martin | thomas@example.com | 06 98 76 54 32 | 5 avenue Foch | 69006 |
| 3 | Sophie Laurent | sophie@example.com | 07 11 22 33 44 | 8 place Bellecour | 69002 |

C'est un tableau. Rien de plus. Si tu sais utiliser un tableur, tu sais utiliser une base de données.

### La puissance : les interconnexions

Là où une base de données devient vraiment puissante, c'est quand tu **relies les tables entre elles** grâce aux identifiants uniques.

Imagine : tu fais une réunion avec Marie (client #1). La transcription de cette réunion est stockée dans une autre table — `Réunions`. Et cette réunion est liée au client #1 par son identifiant.

| ID | Client | Date | Résumé |
|----|--------|------|--------|
| 101 | #1 (Marie Dupont) | 2026-03-15 | Discussion sur sa stratégie de contenu... |
| 102 | #2 (Thomas Martin) | 2026-03-18 | Point sur son lancement de formation... |
| 103 | #1 (Marie Dupont) | 2026-03-20 | Suivi des actions, feedback positif... |

Quand tu ouvres la fiche de Marie, tu vois **toutes ses réunions**, tous ses feedbacks, tout son historique — parce que tout est connecté par son identifiant unique. Tu n'as rien à chercher, tout est lié.

### Un exemple très concret : cette plateforme

Pour te montrer que c'est réel, pas théorique — la plateforme sur laquelle tu lis cette leçon fonctionne exactement comme ça.

On a une table `Clients` :

| ID | Email | Nom | Mot de passe | Date d'inscription |
|----|-------|-----|-------------|-------------------|
| abc123 | marie@example.com | Marie Dupont | ••••••• | 2026-03-01 |
| def456 | thomas@example.com | Thomas Martin | ••••••• | 2026-03-02 |

Et une table `Enrollments` (inscriptions) :

| ID | Client | Cours | Statut | Mode de paiement |
|----|--------|-------|--------|-----------------|
| enr_001 | #abc123 (Marie) | ia-mars-2026 | active | 1x 997€ |
| enr_002 | #def456 (Thomas) | ia-mars-2026 | active | 3x 333€ |

Quand tu te connectes, la plateforme regarde : "est-ce qu'il y a un enrollment actif pour cet email sur ce cours ?" Si oui, tu as accès. C'est une simple requête dans la base. Deux tables, une relation — et tout le système d'accès fonctionne.

### Pourquoi l'IA adore les bases de données

Une base de données, c'est le terrain de jeu idéal pour une IA. Pourquoi ?

- **C'est structuré** — chaque donnée a un type précis (texte, nombre, date). L'IA n'a pas besoin de deviner le format
- **C'est interrogeable** — l'IA peut chercher "tous les clients inscrits depuis moins de 30 jours" en une seule requête
- **C'est interconnecté** — l'IA peut naviguer de client en réunion, de réunion en feedback, de feedback en action — comme elle suivrait des liens
- **C'est propre** — pas de doublons, pas d'ambiguïté. Chaque information a sa place

Quand ton agent a accès à une base bien structurée, il est **chez lui**. Il sait exactement où trouver l'information, comment la filtrer, et comment la croiser avec d'autres données. C'est pour ça que la combinaison vault (pensée libre) + base de données (données structurées) est si puissante.

### SQL : la langue maternelle de l'IA pour la donnée

Quand l'IA interroge une base de données, elle pose ses questions en **SQL** : un langage de programmation fait exactement pour ça (chercher, filtrer, croiser, sortir des statistiques). Et c'est un langage que l'IA est **native** pour écrire.

Conséquence : plus ta donnée est proche de ce langage, plus tu as de puissance. Une donnée enfermée dans un CRM, un Notion ou un Odoo se consulte à travers leurs API, avec leurs limites. Une donnée dans une **base brute requêtable en SQL** enlève tout intermédiaire entre l'IA et la donnée. C'est pour ça que le graal du contexte dynamique, c'est la base de données.

### Le bonus : construire des applications par-dessus

Les bases de données, c'est ce qui fait le web : Facebook stocke ses posts et ses utilisateurs dans des bases, et la plateforme sur laquelle tu lis cette leçon en est une aussi (toi, ton achat, tes accès, d'où tu viens). Si tes données vivent dans une base, tu peux donc demander à ton IA de **construire des interfaces par-dessus** : un petit outil de suivi de projet qui affiche, pour chaque client, l'avancement, les devis, les factures. Un front-end sur ta base NocoDB, développé en une session.

C'est là que ça devient vraiment puissant : avec l'IA, créer une app est devenu facile, mais créer un back-end propre reste dur. Si ta base est déjà là, ton équipe en interne et tes clients en externe peuvent travailler sur la même donnée, à travers les interfaces que tu crées.

---

Et surtout, tu as besoin d'une base qui :

1. **Est accessible par API** — pour que tes agents puissent la lire et l'écrire
2. **Se remplit automatiquement** — via des automatisations, pas du copier-coller
3. **Peut être partagée** — avec ton équipe, tes collaborateurs
4. **T'appartient** — tu contrôles tes données

---

## Avant de foncer tête baissée : l'auto-diagnostic en 3 questions

Tout ce qui précède donne envie de créer une base. Mais pour la plupart d'entre vous, en réalité, **vous n'avez pas besoin d'aller aussi loin**. Créer une base, c'est prendre la responsabilité de structurer la donnée, de penser toutes les interconnexions, de designer un modèle de données, puis de le maintenir et de faire en sorte que les gens avec qui tu travailles le maintiennent aussi. C'est une vraie transition, qui apporte énormément de puissance, mais qui a ses inconvénients.

Alors avant de te lancer, regarde d'abord les outils que tu utilises déjà (ton CRM, ton outil de facturation, tes Google Sheets). Pose-toi trois questions sur chaque donnée importante de ton activité :

1. **La donnée est-elle accessible à l'IA ?** Une API a minima. Un MCP ou un CLI, c'est encore mieux. Si ton outil actuel n'a aucun accès programmatique, tes agents ne pourront jamais y entrer.
2. **Est-elle bien rangée dans l'outil ?** Tags posés, champs remplis, conventions respectées. Une donnée accessible mais en vrac ne sert à rien : l'IA ne peut pas deviner ce que toi-même tu n'as pas structuré.
3. **Y a-t-il un seul endroit de vérité ?** Si la même information vit dans trois outils avec trois versions différentes, tes agents vont se contredire. Chaque donnée doit avoir une maison, une seule.

L'heuristique qui en découle : **améliore l'usage de l'outil existant avant d'en changer**. Si ton CRM actuel a une API mais que tes fiches sont à moitié vides, le problème n'est pas l'outil, c'est l'usage. Range d'abord (tagging automatique dès qu'un client interagit, champs remplis, conventions), migre ensuite, et seulement si nécessaire.

**La première étape concrète, pour la plupart d'entre vous** : améliorer le rangement dans tes outils actuels, et créer des **skills d'accès aux données**, pour que l'IA sache où vit chaque donnée, comment y accéder, comment elle est taguée et quelles sont les règles. C'est l'objet de la leçon suivante (la vidéo vient de notre formation d'entreprise, le ton est un peu différent, mais tout est valable pour toi). Une fois ces skills en place et ta donnée bien rangée, tu n'as pas forcément besoin de migrer vers une base.

Et si tu veux **100% de la puissance** du contexte dynamique, là oui : direction la base de données custom, avec la leçon [[semaine-3-nocodb|NocoDB de A à Z]]. Si une migration s'impose (outil sans API, données éclatées partout), voici mes recommandations :

| Besoin | Outil recommandé |
|---|---|
| Un CRM (contacts, clients, pipeline) | **Twenty** |
| Une gestion intégrée (facturation, stock, compta, projets) | **Odoo** |
| Une base custom (tout le reste : suivis, feedbacks, collections) | **NocoDB** |

Dans les trois cas, prends les **versions cloud par défaut** : tu pourras toujours auto-héberger plus tard si tu passes en track B, mais l'important maintenant est d'avoir une donnée propre et accessible, pas de gérer de l'infrastructure.

---

## Ma recommandation : NocoDB

Je recommande **NocoDB** — une alternative open-source à Airtable que tu peux auto-héberger sur ton propre serveur.

![NocoDB — interface tableur open-source avec API REST complète](/images/ia-mars-2026/nocodb-homepage.png)

### Pourquoi NocoDB ?

- **Open-source et gratuit** — pas d'abonnement mensuel
- **Auto-hébergé** — tes données restent sur ton serveur, pas chez un tiers
- **Interface tableur** — ça ressemble à Airtable ou Google Sheets, tout le monde sait l'utiliser
- **API REST complète** — tes agents IA (Claude Code ou OpenCode) peuvent lire et écrire dedans
- **MCP disponible** — tu peux connecter ton IA directement via le protocole MCP

NocoDB est déjà installé sur ton serveur (leçon précédente). Concentre-toi sur la logique : quelles données centraliser et comment les organiser.

### L'alternative : Airtable

![Airtable — alternative cloud à NocoDB](/images/ia-mars-2026/airtable-homepage.png)

Si tu ne veux pas auto-héberger, **Airtable** fait le même travail. Interface similaire, API similaire. La différence :

- Airtable est hébergé chez eux (tes données sont chez Airtable)
- Airtable a un plan gratuit limité (1000 lignes par base)
- Airtable est plus polish visuellement

Pour le bootcamp, les deux fonctionnent. Si le contrôle des données est important pour toi, NocoDB. Si tu veux quelque chose de plug-and-play, Airtable.

---

## Quelles données centraliser ?

La question clé : quelles données est-ce que tes agents ont besoin pour bien travailler ?

### Les données clients

Si tu travailles avec des clients (coaching, formation, service), centralise :

- **Profil initial** — nom, email, métier, objectif, problématiques
- **Statut** — où en est-il dans ton programme, date d'inscription, accès
- **Historique** — résumés des sessions, notes internes, feedbacks
- **Satisfaction** — dernière évaluation, difficultés exprimées

Exemple concret : quand je prépare un coaching, mon agent `/preparecoaching` va chercher dans NocoDB le profil du client, ses réponses au questionnaire pré-session, son historique de satisfaction, et les notes de mon équipe. Sans cette base, je devrais ouvrir 5 onglets différents et tout croiser manuellement.

### Les données d'équipe

Si tu travailles en équipe, centralise les comptes-rendus de réunions :

- **Résumés de calls** — qui a dit quoi, décisions prises, actions à faire
- **Notes internes** — observations, signaux faibles, points d'attention
- **Suivi des actions** — ce qui a été fait, ce qui reste à faire

### Les données d'activité

Pour piloter ton activité :

- **Métriques** — CA, nombre de clients, taux de conversion
- **Feedbacks** — avis clients, suggestions, plaintes
- **Pipeline** — prospects, devis en cours, relances à faire

---

## Le principe : tout doit arriver automatiquement

Le point crucial : **tu ne remplis pas la base à la main**. Les données doivent arriver automatiquement via des automatisations.

Tu as déjà installé ton serveur avec **n8n** (plateforme d'automatisation open-source) qui fait le lien entre tes outils et ta base de données. Concentre-toi sur comprendre la logique avant de créer tes automatisations.

Voici comment ça fonctionne dans mon système :

### Exemple 1 : Questionnaire d'inscription

Quand un nouveau client s'inscrit à mon programme, il remplit un questionnaire d'onboarding. Les réponses arrivent **directement** dans NocoDB via un webhook. Je ne fais rien. La base se met à jour toute seule.

### Exemple 2 : Questionnaire pré-coaching

Avant chaque session de coaching, mes clients remplissent un questionnaire (où en sont-ils, difficultés, objectifs). Les réponses vont directement dans NocoDB. Mon agent `/preparecoaching` n'a plus qu'à interroger la base pour préparer le briefing.

### Exemple 3 : Résumés de réunions

![n8n — plateforme d'automatisation open-source pour connecter tes outils](/images/ia-mars-2026/n8n-homepage.png)

J'utilise Fathom pour enregistrer et transcrire mes réunions. Une automatisation n8n prend le résumé de Fathom et le pousse vers NocoDB. Quand mon agent prépare un coaching, il a accès à l'historique complet des échanges avec chaque client — sans que j'aie fait quoi que ce soit.

### Exemple 4 : Feedbacks et satisfaction

Après chaque mois, mes clients remplissent un tableau de suivi (roadmap 90 jours, satisfaction, difficultés). Ça arrive dans NocoDB. Mon agent détecte automatiquement les signaux de décrochage (pas de soumission depuis 30 jours, satisfaction basse) et m'alerte.

### Le pattern commun

Dans chaque cas, le flux est le même :

  
    Événement
    Inscription, formulaire, réunion, feedback
  
  ↓
  
    Automatisation
    Webhook, n8n, Zapier, Make
  
  ↓
  
    Base de données
    NocoDB / Airtable
  
  ↓
  
    Agent IA
    Interroge la base via API ou MCP
  
  L'humain n'intervient à aucun moment dans le remplissage

L'humain n'intervient à aucun moment dans le remplissage de la base. C'est ça qui rend le système viable à long terme. Si tu dois copier-coller des données manuellement, tu arrêteras au bout d'une semaine.

---

## Connecter tes agents à la base

OK, ta base est en place. Comment tes agents vont chercher les données dedans ?

C'est très simple. Il y a deux façons de faire. Imagine ta base de données comme un restaurant :

### Façon 1 : L'API REST (tu passes commande par téléphone)

Ton agent envoie une requête directe à la base. C'est comme appeler le restaurant et dire "je veux la fiche du client qui a cet email".

Dans ta commande, tu écris simplement :

```markdown
## Étape 2 : Récupérer les données client

Interroger la base de données par email :

GET https://ta-base.example.com/api/v2/tables/[TABLE_ID]/records?where=(Email,eq,[email])
Header: xc-token: [TON_TOKEN]
```

L'agent comprend cette instruction et fait la requête tout seul. Tu n'as rien à coder. Tu lui dis "va chercher ça", il le fait.

### Façon 2 : Le MCP (le restaurant livre directement chez toi)

MCP, c'est un protocole qui connecte ton IA (Claude Code ou OpenCode) à des outils externes. Tu l'installes une fois, et après l'IA peut interroger ta base directement, sans que tu aies besoin d'écrire des requêtes dans ta commande.

Pour l'installer, tu ajoutes ces lignes dans `opencode.json` (à la racine de ton projet) ou via `claude mcp add` si tu utilises Claude Code :

```json
{
  "mcpServers": {
    "nocodb": {
      "command": "npx",
      "args": ["-y", "@nocodb/mcp-server"],
      "env": {
        "NOCODB_URL": "https://ta-base.example.com",
        "NOCODB_TOKEN": "ton-token"
      }
    }
  }
}
```

> Si tu utilises Claude Code : édite `.claude/settings.json` avec le même format, ou lance `claude mcp add nocodb -- npx -y @nocodb/mcp-server` avec les variables d'environnement appropriées.

Et c'est tout. Après ça, ton IA sait parler à ta base. Elle peut lire, écrire, filtrer — sans que tu lui expliques comment faire la requête.

### Laquelle choisir ?

  
    
      
        📞
        API REST
      
      
        ✅ Contrôle total sur les requêtes
        ✅ Fonctionne partout
        ⚠️ Plus verbeux à écrire
      
      → Pour le contrôle précis
    
    
      
        🔌
        MCP
      
      
        ✅ Installation une fois, ça marche
        ✅ L'IA sait interroger seule
        ⚠️ Parfois limité sur les filtres
      
      → Pour les débutants
    
  

- **Tu débutes ?** MCP. Tu l'installes une fois, ça marche.
- **Tu veux plus de contrôle ?** API REST. Tu décris exactement quelle requête faire dans ta commande.
- **Les deux ?** Oui, c'est ce que je fais. MCP pour les requêtes simples, API REST quand le MCP a des limitations.

On configurera tout ça dans les prochaines leçons de cette semaine.

---

## Ressources

Pour apprendre à utiliser NocoDB :

- [Documentation officielle NocoDB](https://docs.nocodb.com/)
- [NocoDB sur GitHub](https://github.com/nocodb/nocodb)
- [Tutoriel NocoDB en français (playlist YouTube)](https://www.youtube.com/playlist?list=PLX4zXhec6faodQqO3ARmm7FD5VI_NnxPO)

Pour Airtable :

- [Documentation Airtable](https://support.airtable.com/)
- [Airtable — plan gratuit](https://airtable.com/pricing)

---

## Aller plus loin : construire une vraie base avec NocoDB

Si tu veux passer de la théorie à une base bien construite, la leçon suivante te fait la visite complète de NocoDB, de A à Z : l'interface, le modèle de données (tables, champs typés, relations), les 6 bonnes pratiques et les étapes pour construire la tienne.

→ Voir la leçon **[[semaine-3-nocodb|NocoDB de A à Z : construire sa base de données]]**

---

## L'exercice

### Étape 1 : Identifier tes données

Liste les données structurées dont tes agents auraient besoin :
- Données clients ? Feedbacks ? Métriques ?
- Comptes-rendus de réunions ? Notes d'équipe ?
- Pipeline commercial ? Inventaire ? Planification ?

### Étape 2 : Concevoir ta structure

Pour chaque type de donnée, définis :
- Quels champs ?
- Quel type de donnée ?
- Quelles relations entre les tables ?

### Étape 3 : Choisir ton outil

NocoDB (auto-hébergé, déjà installé sur ton serveur) ou Airtable (cloud, disponible immédiatement).

### Étape 4 : Créer tes tables

Crée au moins une table avec quelques données de test. Vérifie que tu peux y accéder via l'API.

### Étape 5 : Identifier les automatisations

Pour chaque source de données, identifie comment l'automatiser :
- Formulaire → webhook → base de données
- Outil de transcription → n8n → base de données
- Email → automatisation → base de données

On créera ces automatisations dans les prochaines leçons de cette semaine.

---

## Output attendu

- **Une liste** des données à centraliser
- **Une structure de base** conçue (même sur papier)
- **Un choix d'outil** : NocoDB ou Airtable
- **Optionnel** : une première table créée avec des données de test

---

## Checklist