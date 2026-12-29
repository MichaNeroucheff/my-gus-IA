"""Capteur Granola : chaque réunion terminée devient une note dans 0 INBOX/.

Utilise l'API publique de Granola (clé personnelle, plan Business ou
Enterprise). Lancé toutes les 15 minutes par la tâche planifiée.

~/.config/second-cerveau/granola.env (droits 600) :
    GRANOLA_API_KEY=ta_clé
    GRANOLA_EMAIL=ton@adresse.fr   # optionnel : ne garde que tes réunions
    TZ=Europe/Paris

Usage : python3 granola.py [--dry-run] [--jours 3]
"""

import sys
import urllib.error

sys.dont_write_bytecode = True  # pas de dossier __pycache__ dans le coffre

from commun import Capteur, options, sous_titres

API = "https://public-api.granola.ai/v1"
ATTENTE_MIN = 20  # Granola peut encore écrire la note : on attend 20 min après sa dernière modification
JOURS = 3  # rattrapage : un ordinateur en veille ne lance rien, on regarde 3 jours en arrière


def lire_note(c, entetes, note_id):
    """Détail d'une note avec son transcript. Trop gros (413) : on le pagine."""
    try:
        return c.get_json(f"{API}/notes/{note_id}", {"include": "transcript"}, entetes)
    except urllib.error.HTTPError as erreur:
        if erreur.code != 413:
            raise
    note = c.get_json(f"{API}/notes/{note_id}", None, entetes)
    note["transcript"], curseur = [], None
    while True:
        params = {"page_size": 100, **({"cursor": curseur} if curseur else {})}
        page = c.get_json(f"{API}/notes/{note_id}/transcript", params, entetes)
        note["transcript"] += page.get("transcript") or []
        if not page.get("hasMore"):
            return note
        curseur = page.get("cursor")


def transcript_lisible(segments):
    """Regroupe les phrases consécutives d'une même personne."""
    blocs = []
    for seg in segments or []:
        texte = (seg.get("text") or "").strip()
        if not texte:
            continue
        orateur = seg.get("speaker") or {}
        qui = orateur.get("name") or ("Moi" if orateur.get("source") == "microphone" else "Interlocuteurs")
        if blocs and blocs[-1][0] == qui:
            blocs[-1][1].append(texte)
        else:
            blocs.append((qui, [texte]))
    return "\n\n".join(f"**{qui}** : {' '.join(phrases)}" for qui, phrases in blocs)


def importer(c, note):
    segments = note.get("transcript") or []
    evenement = note.get("calendar_event") or {}
    debut = c.heure_locale((segments[0].get("start_time") if segments else None)
                           or evenement.get("start_time") or note.get("created_at"))
    participants = []
    for personne in note.get("attendees") or []:
        nom = personne.get("name") or personne.get("email")
        if nom and nom not in participants:
            participants.append(nom)

    resume = sous_titres(note.get("summary_markdown") or note.get("summary_text"))
    titre = (note.get("title") or "Réunion").strip()
    corps = [f"# {titre}", "", "## Résumé Granola", "", resume]
    perso = (note.get("private_notes_markdown") or "").strip()
    if perso:
        corps += ["", "## Mes notes pendant la réunion", "", perso]
    corps += ["", "## Transcript", "", transcript_lisible(segments) or "_Pas de transcript._"]

    c.ecrire_note(note["id"], titre, debut, {
        "type": "reunion", "source_url": note.get("web_url"), "participants": participants,
    }, "\n".join(corps))


def main(c, jours):
    entetes = {"Authorization": "Bearer " + c.exiger("GRANOLA_API_KEY")}
    moi = c.config.get("GRANOLA_EMAIL", "").lower()
    depuis = c.il_y_a(jours=jours).strftime("%Y-%m-%dT%H:%M:%SZ")
    trop_recent = c.il_y_a(minutes=ATTENTE_MIN)
    curseur = None
    while True:
        params = {"created_after": depuis, "page_size": 30, **({"cursor": curseur} if curseur else {})}
        page = c.get_json(f"{API}/notes", params, entetes)
        for apercu in page.get("notes") or []:
            if apercu.get("deleted_at") or c.deja_importe(apercu["id"]):
                continue
            if moi and ((apercu.get("owner") or {}).get("email") or "").lower() != moi:
                continue
            modifiee = c.heure_locale(apercu.get("updated_at"))
            if modifiee and modifiee > trop_recent:
                continue  # encore en cours d'écriture, on la prendra au prochain passage
            note = lire_note(c, entetes, apercu["id"])
            if (note.get("summary_markdown") or note.get("summary_text") or "").strip():
                importer(c, note)
        if not page.get("hasMore"):
            return
        curseur = page.get("cursor")


if __name__ == "__main__":
    parser = options(__doc__)
    parser.add_argument("--jours", type=int, default=JOURS, help="fenêtre de rattrapage")
    args = parser.parse_args()
    capteur = Capteur("granola", args.dry_run)
    capteur.lancer(lambda: main(capteur, args.jours))
