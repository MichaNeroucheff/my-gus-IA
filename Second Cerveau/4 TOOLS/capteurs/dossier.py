"""Capteur dossier de dépôt : tout fichier posé dans ce dossier arrive dans 0 INBOX/.

Le dossier de dépôt est un dossier ordinaire de ton ordinateur, hors du coffre,
idéalement synchronisé avec ton téléphone (iCloud Drive, Google Drive, Dropbox)
pour y envoyer un mémo vocal ou un PDF depuis le partage du téléphone.

- Un .md ou .txt devient une note avec son texte.
- Tout autre fichier (audio, PDF, image) est déplacé dans 0 INBOX/ avec une
  note du même nom qui l'affiche.
- L'original n'est jamais supprimé : il part dans « Déjà importés/ »
  (texte) ou dans 0 INBOX/ (autres fichiers). Un fichier déjà importé (même
  contenu) part dans « Déjà importés/ » sans nouvelle note.

~/.config/second-cerveau/dossier.env (droits 600) :
    DOSSIER_DEPOT=~/Dépôt second cerveau
    TZ=Europe/Paris

Usage : python3 dossier.py [--dry-run]
"""

import hashlib
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True  # pas de dossier __pycache__ dans le coffre

from commun import Capteur, log, nom_de_fichier, options

DEJA = "Déjà importés"
ATTENTE_S = 120  # un fichier modifié il y a moins de 2 min est peut-être encore en cours de copie
TEXTE = {".md", ".txt"}
AUDIO = {".m4a", ".mp3", ".wav", ".ogg", ".opus", ".aac", ".webm"}
IGNORES = {".part", ".crdownload", ".download", ".tmp", ".icloud"}
FICHIERS_SYSTEME = {"desktop.ini", "thumbs.db"}  # Windows, Google Drive


def empreinte(chemin):
    """Même contenu = même empreinte : un fichier redéposé n'est pas réimporté."""
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):  # par blocs : une grosse vidéo passe aussi
            h.update(bloc)
    return h.hexdigest()[:16]


def ranger_original(c, fichier, depot):
    if c.dry_run:
        return
    (depot / DEJA).mkdir(exist_ok=True)
    cible = depot / DEJA / fichier.name
    if cible.exists():
        cible = cible.with_name(f"{fichier.stem} ({int(time.time())}){fichier.suffix}")
    shutil.move(str(fichier), str(cible))


def importer(c, fichier, depot):
    cle = empreinte(fichier)
    if c.deja_importe(cle):
        log(f"déjà importé, rangé dans {DEJA} : {fichier.name}")
        ranger_original(c, fichier, depot)
        return
    quand = datetime.fromtimestamp(fichier.stat().st_mtime, c.tz)
    titre = nom_de_fichier(fichier.stem)
    ext = fichier.suffix.lower()

    if ext in TEXTE:
        c.ecrire_note(cle, titre, quand, {"type": "capture", "fichier": fichier.name},
                      fichier.read_text(encoding="utf-8", errors="replace"))
        ranger_original(c, fichier, depot)
        return

    piece = f"{nom_de_fichier(f'{quand:%Y-%m-%d} {titre}')}{ext}"
    n = 1
    while (c.inbox / piece).exists():  # jamais écraser un fichier déjà dans l'inbox
        n += 1
        piece = f"{nom_de_fichier(f'{quand:%Y-%m-%d} {titre} ({n})')}{ext}"
    if not c.dry_run:
        c.inbox.mkdir(parents=True, exist_ok=True)
        shutil.move(str(fichier), str(c.inbox / piece))
    corps = [f"# {titre}", "", f"![[{piece}]]", ""]
    if ext in AUDIO:
        corps.append("Mémo vocal, pas encore transcrit.")
    c.ecrire_note(cle, titre, quand, {"type": "audio" if ext in AUDIO else "fichier",
                                      "fichier": f"[[{piece}]]"}, "\n".join(corps))


def main(c):
    depot = Path(c.exiger("DOSSIER_DEPOT")).expanduser()
    if not depot.is_dir():
        log(f"dossier de dépôt introuvable : {depot}")
        return
    d, i = depot.resolve(), c.inbox.resolve()
    if d == i or i.parent in d.parents or d in i.parents:
        # dans le coffre, les notes créées seraient réimportées en boucle ;
        # au-dessus, le capteur prendrait des fichiers du coffre ou du workspace
        log(f"le dossier de dépôt doit être hors du coffre : {depot}")
        return
    maintenant = time.time()
    for fichier in sorted(depot.iterdir()):
        try:
            if (not fichier.is_file() or fichier.name.startswith((".", "~$"))
                    or fichier.name.lower() in FICHIERS_SYSTEME
                    or fichier.suffix.lower() in IGNORES
                    or maintenant - fichier.stat().st_mtime < ATTENTE_S):
                continue
            importer(c, fichier, depot)
        except OSError as erreur:  # un fichier illisible ne bloque pas les autres
            log(f"ignoré pour ce passage : {fichier.name} ({erreur})")


if __name__ == "__main__":
    args = options(__doc__).parse_args()
    capteur = Capteur("dossier", args.dry_run)
    capteur.lancer(lambda: main(capteur))
