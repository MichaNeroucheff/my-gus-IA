*Vidéo issue de notre formation entreprise : quand tu entends « votre entreprise », « le client » ou « le team member », transpose à ton système personnel, tout s'applique.*

Dans [[semaine-3-contexte-dynamique|Le contexte dynamique]], tu as vu pourquoi tes agents ont besoin d'une base de données à côté de ton vault. Cette leçon te fait la visite complète de NocoDB et te donne la méthode pour construire une base propre : l'architecture, le modèle de données, les bonnes pratiques et les étapes concrètes.

  Avant de te lancer, sois honnête avec toi-même
  Une base de données custom, c'est un chantier de longue haleine. Mal conçue, elle crée de la dette technique et du brouillard : des tables qu'on ne comprend plus, des données dupliquées, un système qu'on abandonne au bout de deux mois. Réserve ce chantier à un vrai besoin : des données structurées que tes agents doivent vraiment croiser.
  La bonne nouvelle : à ton échelle, tu n'as pas besoin de tout construire d'un coup. Commence par une ou deux tables simples, fais-les vivre, et agrandis seulement quand un besoin réel se présente. Tout ce qui suit s'applique dès la première table.

---

## Pourquoi NocoDB

NocoDB, c'est une alternative open source à Airtable. Concrètement :

- **Le prix.** Le forfait business est à 24 dollars là où Airtable l'affiche à 45. En illimité, ça coûte environ 108 euros par mois, très peu cher pour tout ce que tu peux faire dessus. Et Airtable a été racheté récemment par des sociétés peu recommandables.
- **Open source et auto-hébergeable.** Si tu as un serveur, NocoDB tourne dessus et tu ne paies que le serveur. Sinon, la version cloud marche très bien : l'important maintenant, c'est une donnée propre et accessible, pas de gérer de l'infrastructure.
- **Une vraie base de données derrière.** Ce n'est pas juste un tableur amélioré : tu peux la requêter programmatiquement, brancher des interfaces dessus, faire des statistiques et des dashboards.
- **Le MCP.** NocoDB a de très bons MCP : tu connectes ton IA directement à ta base, et elle lit, écrit et filtre toute seule. Tu peux même scoper un token aux tables et permissions que tu veux donner, pratique le jour où tu partages la base avec quelqu'un.
- **Les webhooks vers n8n.** Dès qu'un record change, NocoDB peut déclencher une automatisation. C'est la porte d'entrée de tout ce que tu as vu dans les leçons d'automatisation.

Côté fiabilité, en beaucoup de temps d'utilisation, je n'ai jamais eu de problème. C'est une grosse recommandation que j'ai à te faire.

---

## La visite de l'outil

Le double avantage de NocoDB : tu as une base de données concrète derrière, interrogeable par tes agents, et des interfaces agréables pour toi devant. Sur la même donnée, tu crées plusieurs vues.

| Vue | Ce qu'elle te sert |
|---|---|
| Table | Ta vue de travail : filtres, champs affichés ou cachés, groupement des records par propriété, preview des liens au survol |
| Calendrier | Afficher et placer tes prestations, tes sessions, tes échéances de manière visuelle. Tu peux même embarquer cette vue dans un site |
| Kanban | Un dashboard de pipeline : à contacter, en cours, à relancer, gagné, perdu, en fonction du statut de chaque record |
| Formulaire | Une interface fluide pour qu'une personne pas du tout technique remplisse des données, partageable de manière indépendante |

La vue formulaire mérite un mot. Tu envoies le lien à la personne, elle remplit, et les réponses arrivent directement comme des records dans ta base : questionnaire d'onboarding client, feedback de fin de prestation, demande de renseignement. Tu peux aussi utiliser un formulaire externe (Tally, Typeform) et le connecter à la base par une automatisation n8n.

### Les webhooks, la porte vers les automatisations

L'autre intérêt de NocoDB, c'est que l'intégration des webhooks est très bien faite. Tu vas dans la section webhook et tu dis : dès qu'une prestation passe au statut terminé, ça envoie un mail de merci. Tu mets l'URL du webhook n8n, et l'automatisation se déclenche sur l'événement. Tous tes mails de récap, tes relances, tes notifications peuvent partir d'un changement de record dans la base. Si tu as suivi [[semaine-3-interface-n8n|les leçons sur n8n]], tu sais déjà faire ça.

---

## L'architecture : workspace, base, table, record

Globalement, tu as une architecture en quatre niveaux.

  
    Workspace
    Plusieurs par compte.
  
  
    Base
    Plusieurs par workspace.
  
  
    Table
    L'endroit où tu stockes des objets.
  
  
    Record
    Un objet, une ligne de tableau.
  

Dans une table, chaque ligne a d'abord son identifiant, le row ID : c'est l'identification de l'objet. Ensuite vient la variable principale, l'en-tête, celle qui porte le nom. Et ensuite toutes les autres variables que tu mets autour de l'objet : les fields.

Il y a plusieurs types de fields, et le choix du bon type compte énormément.

| Type de field | Ce qu'il te sert |
|---|---|
| Link, Lookup | Connecter dynamiquement les objets entre eux dans la base, et récupérer une valeur portée par l'objet lié |
| Single line text, Long text | Le texte libre, court ou long |
| Number, Decimal | Les valeurs chiffrées |
| Single select | Les statuts : en cours, terminé, ce genre de choses |
| Multi select | Les propriétés et les tags assignés aux objets |
| Checkbox, Attachment | Les états binaires et les pièces jointes |
| Date, Email, Phone number, URL | Les données factuelles typées |
| Formula | Des valeurs calculées dynamiquement ou concaténées, comme des formules dans un Google Sheet |
| QR code, Barcode, UID, Button | La génération et l'action directement depuis le record |

Les trois types à bien comprendre : **Link et Lookup**, parce que ce sont eux qui font l'interconnexion, toute la puissance de la base ; **les selects**, parce que ce sont eux qui garantissent l'uniformisation ; **Formula**, parce qu'il te permet de calculer sans dupliquer.

---

## Le modèle de données par l'exemple

Concrètement, je vois une base de données comme des unités de base, des objets auxquels on attribue des propriétés et des liens.

Prends un exemple proche de beaucoup d'activités de solopreneur : tu vends des formations ou des accompagnements, en direct ou via des entreprises. Les unités de base de ton activité, ce sont les contacts et les compagnies. Tout est lié à des contacts, tout est lié à des compagnies : ce sont les socles fondamentaux. Dessus, on vient lier le reste.

  
    1
    Contacts et compagnies. Les unités de base. Tous les records de la base finissent connectés à elles.
  
  
    2
    Participations. Le lien entre un contact et une prestation. C'est ce qui inscrit un contact à une session ou à un programme.
  
  
    3
    Prestations et sessions. Tes unités de vente : les modules, les programmes, les sessions qui les regroupent.
  
  
    4
    Meetings. Tes réunions et leurs transcriptions, chacune liée au bon contact.
  
  
    5
    Mémos. Les notes que tu poses sur un contact au fil du temps, liées à lui.
  

L'entièreté des records est connectée aux unités de base, et ensuite tout le reste vient par-dessus. Et là, quand tu demandes à ton agent de sortir tout ce que tu sais sur quelqu'un, il s'appuie sur cette structure d'interconnexion.

  Ce que ton agent remonte en une seule requête sur Marie Dupont
  Est-ce qu'elle a déjà suivi une de tes sessions. Sa compagnie, donc les autres personnes de la même boîte que tu as déjà accompagnées, à réactiver si elle ne répond pas. Ses participations passées. Ses meetings : tu en as fait 4 avec elle, et les transcriptions sont connectées à sa fiche. Elle a 10 objets qui gravitent autour d'elle : 4 meetings, 2 participations, et les mémos que tu as écrits sur elle.

Ça te donne au même endroit une vue centralisée sur tous les éléments de ton activité. Tu pourrais aussi rajouter les factures et le pipeline commercial pour voir le parcours complet de chaque personne. C'est un data system, et c'est le graal : tout est requêtable, compréhensible en une requête par l'IA.

---

## Les six bonnes pratiques pour une base qui tient

### 1. La base doit être le miroir du réel

Les noms de ton activité deviennent des tables : contact, compagnie, prestation, session, participation. Pour une activité e-commerce, ce serait différent : commande, produit, fournisseur, livraison. Les verbes, eux, deviennent des journaux, on y revient juste après. Et tes questions de pilotage deviennent des vues.

  La règle
  On conçoit depuis son activité réelle, et jamais depuis les templates de l'outil.

### 2. Une chose du réel, une ligne, un identifiant unique

L'objectif, c'est que Marie n'existe qu'une seule fois dans le système. Pas les informations de Marie dans ton pipeline, puis les informations de Marie dans ton suivi client, puis les informations de Marie dans ta facturation. Un seul objet contact Marie, connecté à un deal, à un suivi, à des factures. L'information n'existe qu'une fois, à un seul endroit, et des liens permettent à l'IA d'y accéder.

  
    Chaque propriété vit sur l'entité qu'elle décrit
    Le numéro de téléphone et l'email décrivent Marie, donc ils sont stockés sur Marie. Le statut du deal et tes observations de vente décrivent le deal, donc ils sont stockés sur le deal.
  
  
    L'erreur courante
    Commencer la base par un seul usage, et mettre toutes les propriétés de la personne dans une table qui ne devrait pas les contenir. La table deals ne devrait pas contenir le numéro de téléphone.
  

Plus tu dupliques, plus il y a d'informations expirées, de doublons, de clashs entre les versions, et plus ton modèle de données sera mauvais.

### 3. État contre journal

D'un côté, les états : des propriétés posées sur des objets, souvent mises à jour à la main. De l'autre, les journaux : des logs d'événements qui viennent d'une source et décrivent la réalité. Tes chiffres, tes dashboards, ta rentabilité doivent toujours se calculer sur un journal, jamais sur des états saisis à la main.

  L'exemple du deal renégocié
  Dans ton pipeline, tu mets un deal avec son prix. Sauf que le deal a été revu à la baisse plus tard, et que tu as oublié de mettre à jour le prix dans la table. Le compte bancaire, lui, qui voit le virement arriver, ne ment pas. Calcule ton CA sur le journal des paiements, pas sur les prix affichés dans le pipeline.

### 4. La base refuse l'incohérence

Des selects fermés, des types stricts, des champs obligatoires, des propriétés claires. Si tu laisses des champs texte partout, il n'y a aucune uniformisation. Imagine que ton champ statut soit un champ texte et que tu y écrives « signé, mais elle m'a dit d'attendre deux semaines parce qu'elle part en vacances avant le paiement » : plus aucune recherche possible, tu as perdu la puissance d'une base de données.

Mets toujours le type le plus restrictif possible, avec les valeurs les plus strictes et les plus transverses pour décrire tes paramètres. Le statut de la signature en select fermé, et à côté un champ note pour les remarques spécifiques : tu gardes l'uniformisation et la nuance.

### 5. La donnée entre toute seule

Tu ne remplis pas ta base à la main, tu designes le système qui fait entrer la donnée automatiquement. Un formulaire d'intérêt arrive par webhook. Une réservation Calendly arrive comme une réservation et enrichit le bon deal. Tes réunions Fathom arrivent dans la table meetings et sont assignées aux bons contacts. Si tu dois copier-coller, tu arrêteras au bout d'une semaine.

  Le matching reste déterministe
  Mon conseil : garde le matching strictement déterministe, sans IA là-dedans. Du matching direct, par email, par compagnie, par élément explicite dans le titre de la réunion. Sinon, ce sont des automatisations qui vont casser : elles marchent un, deux, trois mois, alors que tu veux que le système tienne quatre ans. Une automatisation avec un modèle dedans peut changer de comportement. Mets le moins de technique possible.

### 6. Le squelette d'abord

Commence vraiment par un squelette, et grandis sur des besoins réels. Les unités de base d'abord : les noms de ton activité deviennent des tables, les verbes deviennent des journaux. Une fois ce socle en place, tu ajoutes des tables supplémentaires uniquement en fonction d'un besoin spécifique. Et ces tables-là, n'hésite pas à les archiver quand elles ne servent plus, pour éviter le bloating dans la base.

---

## Les étapes pour construire ta base

Chaque base est différente, c'est du custom, donc ta roadmap sera unique. Mais les grandes guidelines sont les mêmes.

### Étape 1 : scoper les unités de base de ton activité

Liste les noms qui reviennent tout le temps quand tu décris ce que tu fais. Pour une activité de formation : contact, compagnie, session, prestation, participation. Pour du e-commerce : commande, produit, client, fournisseur. En général, cinq à sept tables maximum. Une fois que tu as ça, ta liste de tables est définie.

### Étape 2 : lister ce qu'il faut leur connecter

Qu'est-ce que tu aimerais que ton agent ait en un clic quand il veut tout savoir sur un contact ? Quasiment tout le temps : les réunions et leurs transcriptions, les mémos, les factures, les informations factuelles. Fais la liste pour tes unités de base.

### Étape 3 : cartographier les interconnexions

Prends Whimsical ou un logiciel de diagramme, et dessine ton modèle de données : les tables, les propriétés qu'elles contiennent, et des flèches entre ce qui est connecté. La table contact sera probablement liée à presque toutes les autres. Ce schéma, c'est ta référence : quels objets, quelles propriétés sur chaque objet, quelles interconnexions, pour une donnée la plus représentative possible de ta réalité.

### Étape 4 : définir les propriétés depuis tes usages réels

Les propriétés d'un objet ne se devinent pas, elles se déduisent de tes process. Prends chaque process qui touche cette donnée et demande-toi : de quelles informations j'ai besoin pour le dérouler ? Si tu envoies des documents de suivi à chaque participation, il te faut des checkbox « envoyé, préparé, relancé » sur la participation. Si tu factures depuis la base, il te faut les informations de facturation. Étape par étape, tu obtiens la clarté sur toutes les propriétés nécessaires. Et pas une de plus : une propriété qu'aucun process n'utilise, c'est du bruit.

### Étape 5 : créer la base avec des données fictives

Crée la structure dans NocoDB : les tables, les fields typés, les liens. Puis remplis-la avec quelques données fictives, très peu, simplement pour illustrer et tester. Tu peux demander à ton IA de générer ces données de test et de les importer. Surtout, ne migre pas toute ta vraie donnée maintenant : tant que la structure n'est pas validée par l'usage, chaque migration est du travail à refaire.

### Étape 6 : itérer en usage réel, puis migrer progressivement

Utilise la base une ou deux semaines sur tes vrais process, avec tes agents branchés dessus via [[semaine-3-configurer-mcp|le MCP ou l'API]]. À chaque friction, ajuste : un field qui manque, un select mal découpé, une table en trop. Quand la structure tient, migre la vraie donnée progressivement, table par table, en commençant par ce qui sert tous les jours. C'est là que tu branches aussi les automatisations d'entrée de données, pour que la base vive sans toi.

---

## Ce qu'il faut retenir

- Une base custom est un chantier de longue haleine : réserve-la à un vrai besoin, et commence par une ou deux tables simples que tu fais vivre avant d'agrandir.
- NocoDB : moins cher qu'Airtable, open source, auto-hébergeable ou cloud, avec de très bons MCP pour tes agents et des webhooks vers n8n. Des vues table, calendrier, kanban et formulaire posées sur une vraie base de données requêtable.
- L'architecture : workspace, base, table, record. Les fields à maîtriser : Link et Lookup pour l'interconnexion, les selects pour l'uniformisation, Formula pour calculer sans dupliquer.
- Le modèle de données part des unités de base, contacts et compagnies dans une activité de service, auxquelles tout le reste se connecte. Le gain se voit en une requête : sur un contact, ton agent remonte les meetings, les participations, les mémos, la compagnie.
- Les six règles : la base est le miroir de ton réel, jamais des templates de l'outil ; une chose du réel n'existe qu'une fois et chaque propriété vit sur l'entité qu'elle décrit ; les chiffres se calculent sur un journal, pas sur des états saisis à la main ; la base refuse l'incohérence avec des selects fermés et des types stricts ; la donnée entre toute seule par des automatisations au matching déterministe, sans IA dedans ; squelette d'abord, et on archive ce qui ne sert plus.
- La séquence : scoper les unités de base, lister ce qu'il faut leur connecter, cartographier sur un diagramme, définir les propriétés depuis tes process réels, créer la base avec des données fictives, puis itérer en usage réel avant de migrer progressivement la vraie donnée.