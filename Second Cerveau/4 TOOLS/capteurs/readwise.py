"""Capteur Readwise : tes nouveaux surlignages arrivent dans 0 INBOX/.

Utilise l'API d'export de Readwise (v2). Elle contient aussi les surlignages
faits dans Reader (articles, PDF, vidéos YouTube). Une note par livre ou
article, avec les surlignages nouveaux depuis le dernier passage. Si tu
continues un livre, une nouvelle note arrive avec la suite : inbox-processor
la fusionne avec la précédente.

~/.config/second-cerveau/readwise.env (droits 600) :
    READWISE_TOKEN=ton_token   # https://readwise.io/access_token
    TZ=Europe/Paris

Usage : python3 readwise.py [--dry-run] [--tout]
Premier passage : seulement les 7 derniers jours, sauf avec --tout.
"""

import sys
from datetime import datetime

sys.dont_write_bytecode = True  # pas de dossier __pycache__ dans le coffre

from commun import Capteur, options

API = "https://readwise.io/api/v2/export/"
PREMIER_PASSAGE_JOURS = 7
FORMAT = "%Y-%m-%dT%H:%M:%SZ"  # date ISO en UTC, comme dans la documentation de Readwise


def importer(c, livre, nouveaux):
    titre = (livre.get("readable_title") or livre.get("title") or "Sans titre").strip()
    lien = livre.get("source_url") or livre.get("readwise_url")
    corps = [f"# {titre}", ""]
    if livre.get("author"):
        corps += [f"Auteur : {livre['author']}", ""]
    if lien:
        corps += [f"[Ouvrir la source]({lien})", ""]
    corps += ["## Surlignages", ""]
    for surlignage in nouveaux:
        corps += ["> " + surlignage["text"].strip().replace("\n", "\n> "), ""]
        if surlignage.get("note"):
            corps += [f"Ma note : {surlignage['note'].strip()}", ""]
        c.etat["importes"][f"surlignage-{surlignage['id']}"] = {"livre": livre["user_book_id"]}
    c.ecrire_note(livre["user_book_id"], f"Surlignages - {titre}", datetime.now(c.tz), {
        "type": "lecture", "source_url": lien, "auteur": livre.get("author"),
        "categorie": livre.get("category"),
    }, "\n".join(corps))


def main(c, tout):
    entetes = {"Authorization": "Token " + c.exiger("READWISE_TOKEN")}
    debut_passage = c.il_y_a(minutes=60)  # marge : les doublons sont filtrés par identifiant
    params = {}
    if c.etat.get("dernier_passage"):
        params["updatedAfter"] = c.etat["dernier_passage"]
    elif not tout:
        params["updatedAfter"] = c.il_y_a(jours=PREMIER_PASSAGE_JOURS).strftime(FORMAT)
    while True:
        page = c.get_json(API, params, entetes)
        for livre in page.get("results") or []:
            if livre.get("is_deleted"):
                continue
            nouveaux = [s for s in livre.get("highlights") or []
                        if not s.get("is_deleted") and not s.get("is_discard") and s.get("text")
                        and not c.deja_importe(f"surlignage-{s['id']}")]
            if nouveaux:
                importer(c, livre, nouveaux)
        if not page.get("nextPageCursor"):
            break
        params["pageCursor"] = page["nextPageCursor"]
    c.etat["dernier_passage"] = debut_passage.strftime(FORMAT)
    c.sauver_etat()


if __name__ == "__main__":
    parser = options(__doc__)
    parser.add_argument("--tout", action="store_true", help="importe tout l'historique au premier passage")
    args = parser.parse_args()
    capteur = Capteur("readwise", args.dry_run)
    capteur.lancer(lambda: main(capteur, args.tout))
