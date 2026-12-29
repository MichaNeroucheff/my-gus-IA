"""Capteur Fathom : chaque réunion enregistrée devient une note dans 0 INBOX/.

Utilise l'API de Fathom (clé personnelle créée dans les réglages de Fathom,
section API). Lancé toutes les 15 minutes par la tâche planifiée.

~/.config/second-cerveau/fathom.env (droits 600) :
    FATHOM_API_KEY=ta_clé
    FATHOM_EMAIL=ton@adresse.fr   # optionnel : ne garde que les réunions que tu as enregistrées
    TZ=Europe/Paris

Usage : python3 fathom.py [--dry-run] [--jours 3]
"""

import sys

sys.dont_write_bytecode = True  # pas de dossier __pycache__ dans le coffre

from commun import Capteur, options, sous_titres

API = "https://api.fathom.ai/external/v1/meetings"
ATTENTE_RESUME_MIN = 120  # transcript sans résumé : on attend le résumé jusqu'à 2 h après la fin
JOURS = 3  # rattrapage : un ordinateur en veille ne lance rien, on regarde 3 jours en arrière


def importer(c, reunion):
    titre = (reunion.get("meeting_title") or reunion.get("title") or "Réunion").strip()
    debut = c.heure_locale(reunion.get("recording_start_time") or reunion.get("created_at"))
    participants = [p.get("name") or p.get("email") for p in reunion.get("calendar_invitees") or []
                    if p.get("name") or p.get("email")]
    resume = sous_titres((reunion.get("default_summary") or {}).get("markdown_formatted"))

    blocs = []  # phrases consécutives d'une même personne regroupées
    for ligne in reunion.get("transcript") or []:
        qui = (ligne.get("speaker") or {}).get("display_name") or "?"
        texte = (ligne.get("text") or "").strip()
        if not texte:
            continue
        if blocs and blocs[-1][0] == qui:
            blocs[-1][2].append(texte)
        else:
            blocs.append((qui, ligne.get("timestamp", ""), [texte]))
    transcript = "\n\n".join(f"**{qui}** ({ts}) : {' '.join(t)}" for qui, ts, t in blocs)

    corps = [f"# {titre}", "", "## Résumé Fathom", "", resume or "_Pas de résumé._",
             "", "## Transcript", "", transcript or "_Pas de transcript._"]
    c.ecrire_note(reunion["recording_id"], titre, debut, {
        "type": "reunion", "source_url": reunion.get("share_url") or reunion.get("url"),
        "participants": participants,
    }, "\n".join(corps))


def main(c, jours):
    entetes = {"X-Api-Key": c.exiger("FATHOM_API_KEY")}
    params = {"created_after": c.il_y_a(jours=jours).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "include_summary": "true", "include_transcript": "true"}
    if c.config.get("FATHOM_EMAIL"):
        params["recorded_by[]"] = [c.config["FATHOM_EMAIL"]]
    while True:
        page = c.get_json(API, params, entetes)
        for reunion in page.get("items") or []:
            if c.deja_importe(reunion["recording_id"]):
                continue
            fin = c.heure_locale(reunion.get("recording_end_time") or reunion.get("created_at"))
            ancienne = fin is not None and fin < c.il_y_a(minutes=ATTENTE_RESUME_MIN)
            if reunion.get("default_summary") or (reunion.get("transcript") and ancienne):
                importer(c, reunion)  # sinon Fathom traite encore : prochain passage
        if not page.get("next_cursor"):
            return
        params["cursor"] = page["next_cursor"]


if __name__ == "__main__":
    parser = options(__doc__)
    parser.add_argument("--jours", type=int, default=JOURS, help="fenêtre de rattrapage")
    args = parser.parse_args()
    capteur = Capteur("fathom", args.dry_run)
    capteur.lancer(lambda: main(capteur, args.jours))
