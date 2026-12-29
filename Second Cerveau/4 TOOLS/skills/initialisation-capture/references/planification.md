# Planifier les capteurs

Un capteur tourne toutes les 15 minutes, en tâche de fond, même quand Obsidian est fermé. Une tâche planifiée ne voit ni le PATH ni les variables du terminal : utilise toujours des chemins absolus (Python, script, coffre). Les capteurs lisent leurs réglages dans leur fichier `.env` et écrivent leur journal dans `~/.local/state/second-cerveau/<source>.log`.

Dans les modèles, remplace :
- `SOURCE` : `granola`, `fathom`, `readwise` ou `dossier` ;
- `PYTHON` : le chemin absolu de Python, noté avec `sources.md` (« Pour un script capteur ») ;
- `COFFRE` : le chemin absolu du dossier `Second Cerveau` ;
- `MAISON` : le dossier personnel (Mac : `/Users/<nom>`, Linux : `/home/<nom>`).

Un ordinateur en veille ne lance rien. Aucune perte pour autant : chaque capteur regarde 3 jours en arrière et rattrape au réveil.

## Mac : LaunchAgent

Fichier `~/Library/LaunchAgents/fr.secondcerveau.SOURCE.plist`. launchd ne comprend pas `~` : chemins complets. Dans un chemin, un `&` s'écrit `&amp;`.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>fr.secondcerveau.SOURCE</string>
  <key>ProgramArguments</key>
  <array>
    <string>PYTHON</string>
    <string>COFFRE/4 TOOLS/capteurs/SOURCE.py</string>
  </array>
  <key>StartInterval</key>
  <integer>900</integer>
  <key>RunAtLoad</key>
  <true/>
  <key>StandardErrorPath</key>
  <string>MAISON/.local/state/second-cerveau/SOURCE.erreurs.log</string>
</dict>
</plist>
```

```bash
mkdir -p ~/.local/state/second-cerveau
plutil -lint ~/Library/LaunchAgents/fr.secondcerveau.SOURCE.plist
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/fr.secondcerveau.SOURCE.plist
```

- **Tester :** `launchctl kickstart gui/$(id -u)/fr.secondcerveau.SOURCE`, puis `tail -5 ~/.local/state/second-cerveau/SOURCE.log`.
- **Lister :** `launchctl list | grep secondcerveau`.
- **Modifier :** `launchctl bootout gui/$(id -u)/fr.secondcerveau.SOURCE`, corrige le fichier, puis `bootstrap` à nouveau.
- **Retirer :** `bootout`, puis supprime le fichier `.plist`.

`SOURCE.erreurs.log` reçoit seulement les plantages de Python. Un fichier vide est bon signe.

## Linux : timer systemd utilisateur

Deux fichiers dans `~/.config/systemd/user/`. Les guillemets protègent les espaces des chemins.

`second-cerveau-SOURCE.service` :

```ini
[Unit]
Description=Capteur second cerveau : SOURCE

[Service]
Type=oneshot
ExecStart=PYTHON "COFFRE/4 TOOLS/capteurs/SOURCE.py"
```

`second-cerveau-SOURCE.timer` :

```ini
[Unit]
Description=Capteur second cerveau : SOURCE, toutes les 15 minutes

[Timer]
OnCalendar=*:0/15
Persistent=true

[Install]
WantedBy=timers.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now second-cerveau-SOURCE.timer
```

- **Tester :** `systemctl --user start second-cerveau-SOURCE.service`, puis `tail -5 ~/.local/state/second-cerveau/SOURCE.log`.
- **Lister :** `systemctl --user list-timers | grep second-cerveau`.
- **Retirer :** `systemctl --user disable --now second-cerveau-SOURCE.timer`, puis supprime les deux fichiers.
- **Serveur sans session ouverte** (NAS, VPS) : `loginctl enable-linger $USER`, sinon les tâches s'arrêtent à la déconnexion.

## Windows : Planificateur de tâches

Prends `pythonw.exe` (dans le même dossier que `python.exe`) : il tourne sans ouvrir de fenêtre. Dans PowerShell :

```powershell
$python = "C:\chemin\vers\pythonw.exe"
$script = "COFFRE\4 TOOLS\capteurs\SOURCE.py"
$action = New-ScheduledTaskAction -Execute $python -Argument "`"$script`""
$declencheur = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 15)
$reglages = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
Register-ScheduledTask -TaskName "Second cerveau - SOURCE" -Action $action -Trigger $declencheur -Settings $reglages
```

Sans `-AllowStartIfOnBatteries`, un portable sur batterie ne lance rien.

- **Tester :** `Start-ScheduledTask -TaskName "Second cerveau - SOURCE"`, puis `Get-Content "$HOME\.local\state\second-cerveau\SOURCE.log" -Tail 5`.
- **Lister :** `Get-ScheduledTask -TaskName "Second cerveau*" | Get-ScheduledTaskInfo` (colonnes LastRunTime et LastTaskResult : 0 = réussi).
- **Retirer :** `Unregister-ScheduledTask -TaskName "Second cerveau - SOURCE" -Confirm:$false`.

Python sous Windows n'a pas toujours la base des fuseaux horaires : les capteurs prennent alors l'heure de l'ordinateur. Pour respecter `TZ` à la lettre : `py -m pip install tzdata`.

## Le tri du soir : inbox-processor via OpenCode

Une fois par jour, à 21 h, OpenCode lit le skill inbox-processor et l'applique en mode programmé. La consigne, identique partout :

```
Lis Second Cerveau/4 TOOLS/skills/inbox-processor/SKILL.md et applique-le en mode programmé. Inbox vide : ne réponds rien.
```

Une routine de capture (option 3 du skill) se place au début de cette consigne : voir `sources.md`, « Routine de l'IA ».

`WORKSPACE` = le dossier qui contient `AGENTS.md` et `Second Cerveau/`. `OPENCODE` = le chemin absolu d'OpenCode (`command -v opencode`, sous Windows `(Get-Command opencode).Source`).

**Avant de planifier :** lance la commande une fois dans un terminal, depuis le workspace : `opencode run "<la consigne>"`. Elle doit se terminer seule. Si OpenCode s'arrête pour demander une autorisation, la tâche planifiée resterait bloquée : autorise l'écriture dans le coffre dans la configuration d'OpenCode du workspace, puis réessaie. Pour un modèle moins cher sur cette tâche, ajoute `--model` avec un identifiant donné par `opencode models`.

### Mac

Fichier `~/Library/LaunchAgents/fr.secondcerveau.tri-inbox.plist` :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>fr.secondcerveau.tri-inbox</string>
  <key>ProgramArguments</key>
  <array>
    <string>OPENCODE</string>
    <string>run</string>
    <string>Lis Second Cerveau/4 TOOLS/skills/inbox-processor/SKILL.md et applique-le en mode programmé. Inbox vide : ne réponds rien.</string>
  </array>
  <key>WorkingDirectory</key>
  <string>WORKSPACE</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key>
    <string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
  </dict>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key>
    <integer>21</integer>
    <key>Minute</key>
    <integer>0</integer>
  </dict>
  <key>StandardOutPath</key>
  <string>MAISON/.local/state/second-cerveau/tri-inbox.log</string>
  <key>StandardErrorPath</key>
  <string>MAISON/.local/state/second-cerveau/tri-inbox.log</string>
</dict>
</plist>
```

Chargement et test : comme pour un capteur, avec `fr.secondcerveau.tri-inbox`. Un Mac en veille à 21 h lance le tri au réveil.

### Linux

`second-cerveau-tri-inbox.service` :

```ini
[Unit]
Description=Tri du soir de l'inbox

[Service]
Type=oneshot
WorkingDirectory=WORKSPACE
ExecStart=OPENCODE run "Lis Second Cerveau/4 TOOLS/skills/inbox-processor/SKILL.md et applique-le en mode programmé. Inbox vide : ne réponds rien."
```

`second-cerveau-tri-inbox.timer` : comme celui d'un capteur, avec `OnCalendar=*-*-* 21:00:00`.

### Windows

```powershell
$consigne = "Lis Second Cerveau/4 TOOLS/skills/inbox-processor/SKILL.md et applique-le en mode programmé. Inbox vide : ne réponds rien."
$action = New-ScheduledTaskAction -Execute "OPENCODE" -Argument "run `"$consigne`"" -WorkingDirectory "WORKSPACE"
$declencheur = New-ScheduledTaskTrigger -Daily -At 21:00
$reglages = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
Register-ScheduledTask -TaskName "Second cerveau - tri inbox" -Action $action -Trigger $declencheur -Settings $reglages
```

Une fenêtre s'ouvre le temps du tri. C'est normal.

### Au démarrage plutôt que le soir

Pour un ordinateur souvent éteint à 21 h : Mac, remplace `StartCalendarInterval` par `RunAtLoad` à `true` (lancement à l'ouverture de session) ; Linux, `OnBootSec=10min` à la place de `OnCalendar` ; Windows, `New-ScheduledTaskTrigger -AtLogOn`.
