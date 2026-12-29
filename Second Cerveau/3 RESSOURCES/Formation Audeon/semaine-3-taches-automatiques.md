## Ton serveur tourne 24/7

Autant en profiter pour automatiser des tâches récurrentes. Ton IA est sur le serveur, elle a accès à ton vault, et elle peut t'envoyer le résultat où tu veux. Il ne manque plus qu'un **déclencheur automatique** — c'est là que les crons entrent en jeu.

> **Où arrive le résultat ?** Les exemples ci-dessous l'envoient sur Telegram, parce que c'est la notification la plus simple à recevoir sur ton téléphone : il suffit d'un bot créé avec @BotFather (voir [[semaine-3-ia-opencode|OpenCode sur le serveur]], section Telegram). Pas envie de Telegram ? Demande à ton IA d'écrire le brief dans ta daily note : tu le lis dans Obsidian, sur ton téléphone comme sur ton Mac.

---

## C'est quoi un cron ?

Un **cron**, c'est une tâche planifiée. Tu dis au serveur : "exécute cette commande tous les jours à 7h" — et il le fait, sans intervention.

  Comment ça marche
  
    
      Cron
      Déclencheur automatique
      Ex: tous les jours à 7h
    
    &#8594;
    
      Script
      Appelle ton IA
      opencode run "..."
    
    &#8594;
    
      Telegram
      Tu reçois le résultat
      Sur ton téléphone
    
  

La commande `opencode run "..."` permet d'exécuter ton IA en **mode non-interactif** : tu lui passes un prompt, elle répond, et le script récupère la réponse. C'est ce qui rend les crons possibles.

> **Note Claude Code :** L'équivalent existe avec `claude -p "..."`, mais depuis juin 2026 les appels headless de Claude Code (`claude -p`) basculent dans l'enveloppe « Agent SDK » facturée en extra usage. Pour les crons, reste sur `opencode run "..."`.

---

## Exemple : Brief du matin

Imagine recevoir chaque matin à 7h un message Telegram avec :
- Ce que tu as fait hier (lu depuis ta daily note)
- Tes priorités du jour (lu depuis ta weekly note)
- Tes rendez-vous (lu depuis ton calendrier)

Voici comment le créer. Copie ce prompt dans ton IA (Claude Code ou OpenCode) :

```
Crée un cron "brief du matin" sur mon serveur. Voici ce que je veux :

- Tous les jours à 7h (heure de Paris), mon IA lit mon vault et m'envoie un brief sur Telegram
- Le brief doit contenir : ce que j'ai fait hier, mes priorités du jour, et un mot d'encouragement
- Le script doit utiliser opencode run pour générer le brief
- Le résultat est envoyé via l'API Telegram (curl vers https://api.telegram.org/bot[TOKEN]/sendMessage)

Informations :
- IP du serveur : [TON_IP]
- Port SSH : 2222
- Token bot Telegram : [TON_TOKEN]
- Mon chat ID Telegram : [TON_USER_ID]
- Chemin du vault sur le serveur : /opt/workspace/digital-garden
- L'utilisateur sur le serveur : ia

Connecte-toi en SSH (port 2222) et :
1. Crée le script /home/ia/crons/brief-matin.sh
2. Rends-le exécutable
3. Ajoute le cron (7h heure de Paris = pense au fuseau horaire UTC)
4. Teste le script manuellement pour vérifier que je reçois bien le message sur Telegram
```

---

## Exemple : Bilan du dimanche

Même principe, mais hebdomadaire. Chaque dimanche à 18h, tu reçois un bilan de ta semaine :

```
Crée un cron "bilan hebdo" sur mon serveur. Voici ce que je veux :

- Chaque dimanche à 18h (heure de Paris), mon IA lit mon vault et m'envoie un bilan de la semaine
- Le bilan doit contenir : les daily notes de la semaine, les tâches complétées, les apprentissages clés, et les priorités pour la semaine prochaine
- Même principe que le brief du matin : opencode run + envoi Telegram

Informations :
- IP du serveur : [TON_IP]
- Port SSH : 2222
- Token bot Telegram : [TON_TOKEN]
- Mon chat ID Telegram : [TON_USER_ID]
- Chemin du vault : /opt/workspace/digital-garden
- L'utilisateur : ia

Connecte-toi en SSH (port 2222) et :
1. Crée le script /home/ia/crons/bilan-hebdo.sh
2. Rends-le exécutable
3. Ajoute le cron (dimanche 18h heure de Paris)
4. Teste manuellement
```

---

## Comment créer ton propre cron

Le principe est toujours le même :

1. Un **script** qui appelle `opencode run "..."` avec un prompt précis
2. Le résultat est **envoyé sur Telegram** via l'API
3. Un **cron** qui exécute le script à la fréquence voulue

Pour créer un nouveau cron, copie ce prompt dans ton IA :

```
Crée-moi un cron qui [DESCRIPTION DE CE QUE TU VEUX] et m'envoie le résultat sur Telegram tous les [FRÉQUENCE].

Informations :
- IP du serveur : [TON_IP]
- Port SSH : 2222
- Token bot Telegram : [TON_TOKEN]
- Mon chat ID Telegram : [TON_USER_ID]
- Chemin du vault : /opt/workspace/[coffre]
- L'utilisateur : ia

Connecte-toi en SSH (port 2222), crée le script, ajoute le cron, et teste.
```

**Quelques idées :**
- Rappel de tes habitudes tous les soirs à 21h
- Résumé des notes ajoutées cette semaine (vendredi 17h)
- Vérification que la sync vault fonctionne (toutes les heures, alerte si échec)
- Rappel de tes objectifs mensuels le 1er de chaque mois
- Météo + brief combiné le matin

---

## Le format cron en bref

Tu n'as pas besoin de retenir ça — ton IA gère. Mais pour ta culture :

  minute heure jour mois jour-semaine commande
  
    `0 7 * * *` — Tous les jours à 7h
    `0 18 * * 0` — Dimanche à 18h
    `{"*/30 * * * *"}` — Toutes les 30 min
    `0 9 1 * *` — Le 1er du mois à 9h
  

> **Attention au fuseau horaire.** Les serveurs sont généralement en UTC. Si tu es à Paris (UTC+1 en hiver, UTC+2 en été), 7h Paris = 5h ou 6h UTC selon la saison. Ton IA gérera ça automatiquement si tu lui précises ton fuseau.

---

## Checklist