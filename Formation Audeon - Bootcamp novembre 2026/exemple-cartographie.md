## Exemple de cartographie : ma cartographie réelle

Voici ma cartographie de process telle qu'elle existe dans mon vault. C'est un fichier markdown dans `4 TOOLS/Process/Cartographie des process.md`. Chaque `[[Process - ...]]` est un lien vers le skill correspondant (ou une fiche pour les process non encore transformés en skill).

Tu peux t'en inspirer pour créer la tienne. L'important, c'est de tout lister sans se censurer, puis de prioriser.

---

## Daily
- [[Process - Morning sync]] — Sync git + briefing contextuel + rappel de la mémoire inter-sessions. Skill `/welcome`.
- [[Process - Inbox processing]] — Scan de l'inbox, routage dans les bons projets et casquettes. Skill `/inbox-processor`.
- [[Process - Daily review]] — Réflexion fin de journée : accompli, insights, blocages, focus demain. Skill `/daily-review`.
- [[Process - Fin de session]] — Log de session dans la note du jour + mise à jour des contextes. Skill `/done`.

## Weekly
- [[Process - Newsletter]] — Deep dive hebdo + news perso. Scoping interactif du sujet + recherche web + rédaction long-form. Skill `/newsletter`.
- [[Process - Weekly synthesis]] — Synthèse : thèmes, progression par projet, énergie, intentions semaine suivante. Skill `/weekly-synthesis`.
- [[Process - Préparation coaching]] — Briefing avant sessions : questions pré-coaching, contexte membre, transcripts récents, satisfaction. Skill `/preparecoaching`.

## On Trigger
- Ajout des réunions à l'inbox (automatisation n8n : transcription → inbox)

## Mensuel
- [[Process - Sync compta]] — Export du rapport bancaire → enrichissement IA → push vers le tableur de compta. Split entre associés. Skill `/sync-compta`.

## Manuel
- [[Process - Création vidéo YouTube]] — De l'idéation à la publication. Hook, structure, narration, titre, miniature, tournage, montage. Skill partiel `/youtube`.
- [[Process - Création présentation]] — Création slides professionnelles. Skill `/gamma`.
- [[Process - Thinking partner]] — Exploration collaborative d'idées complexes. Questions, connexions, pas de solutions prématurées. Skill `/thinking-partner`.
- [[Process - Recherche approfondie]] — Recherche multi-source dans le vault + web. Synthèse structurée avec insights. Skill `/research-assistant`.
- [[Process - Documentation process]] — Documenter un process récurrent : 9 questions, décision IA, création fiche + agent. Skill `/new-process`.
- [[Process - Création automatisation]] — Concevoir et créer un workflow n8n : trigger, actions, erreurs, documentation. Skill `/new-automation`.
- [[Process - MAJ MOC]] — Scanner les notes liées à une Map of Content, catégoriser, régénérer la structure. Skill `/moc-update`.
- [[Process - Transition phase de vie]] — Bilan phase actuelle + création nouvelle phase + mise à jour des configs. Skill `/new-life-phase`.
- [[Process - Atomisation Zettelkasten]] — Transformer une note littéraire en notes permanentes atomiques avec liens. Skill `/notes-permanentes`.

---

## Automatisations infra (toujours actives)

| Automatisation          | Trigger           | Stack                                    |
| ----------------------- | ----------------- | ---------------------------------------- |
| Git auto-sync (local)   | Toutes les 5 min  | Script shell                             |
| Git auto-sync (serveur) | Toutes les 5 min  | Script shell serveur                     |
| Bot Telegram            | Message reçu      | Telegram API + IA                        |
| CI/CD deploys           | Git push          | GitLab CI → Docker → Cloudron            |
| Distribution compta     | On trigger        | Workflow n8n                             |

---

## Synthèse : Décisions IA

### Flowchart de décision

  
    Process / Étape
  
  ↓
  
    Trigger automatique ?
  
  
    
      Oui
      ↓
      
        Intervention humaine ?
      
      
        
          Non
          ↓
          
            AUTOMATISATION
            n8n
          
        
        
          Oui
          ↓
          
            AUTO + VALIDATION
            n8n + humain
          
        
      
    
    
      Non (manuel)
      ↓
      
        SKILL
        OpenCode / Claude Code
      
    
  

### État actuel

  
    17
    Process documentés
  
  
    16
    Skills fonctionnels
  
  
    6
    Automatisations actives
  
  
    17
    SKILL.md documentés
  

### Priorités

**Quick wins** (les plus utiles à transformer en skill) :
1. [[Process - Inbox processing]] — Process quotidien avec arbre de décision
2. [[Process - Préparation coaching]] — Intégration base de données + vault
3. [[Process - Morning sync]] — Rituel de démarrage

---

## Ce qu'il faut retenir de cet exemple

**1. Tout est listé.** Même les process que je n'ai pas encore transformés en skill. La cartographie est exhaustive, c'est le sommaire complet.

**2. Chaque process a son skill.** La plupart des lignes mentionnent une commande slash. Chaque process finit par avoir son SKILL.md dans `4 TOOLS/skills/`.

**3. Les automatisations infra sont séparées.** Ce sont des choses qui tournent en arrière-plan, sans intervention. Pas des "process" au sens habituel, c'est de l'infrastructure.

**4. L'état actuel est honnête.** 17 skills sur ~20 process listés. C'est un travail en cours. Tu n'as pas besoin de tout transformer d'un coup. Commence par les priorités.