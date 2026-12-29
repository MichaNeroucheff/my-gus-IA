"""Outils communs aux capteurs du second cerveau.

Un capteur est un petit script qui tourne sur ton ordinateur, récupère ce qui
est nouveau dans une source (réunions, surlignages, fichiers) et le dépose en
note Markdown dans 0 INBOX/. Aucune IA ici : capter, c'est du code. L'IA trie
ensuite, avec inbox-processor.

Trois règles, appliquées par ce module :
- Importé une fois, jamais recréé. La liste de ce qui a déjà été importé vit
  hors du coffre, dans ~/.local/state/second-cerveau/<source>.json. Une note
  rangée, renommée ou supprimée ne revient jamais.
- Les secrets vivent hors du coffre, dans ~/.config/second-cerveau/<source>.env
  (droits 600). Le script ne les affiche jamais.
- --dry-run montre ce qui serait créé, sans rien écrire (ni note, ni état).
- Le capteur n'écrit dans le coffre que dans 0 INBOX/ (ou INBOX_DIR). Chaque
  script coupe le cache Python (__pycache__) pour ne rien laisser à côté.

Python 3.9 ou plus, bibliothèque standard uniquement.
"""

import argparse
import http.client
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

CONFIG_DIR = Path.home() / ".config" / "second-cerveau"
ETAT_DIR = Path.home() / ".local" / "state" / "second-cerveau"
# Le coffre se déduit de l'emplacement du script : Second Cerveau/4 TOOLS/capteurs/
COFFRE = Path(__file__).resolve().parents[2]


class ConnexionRefusee(Exception):
    """La source refuse la clé (401 ou 403) : il faut la refaire."""


JOURNAL = None  # fichier de log du capteur, fixé par Capteur (hors dry-run)


def log(*morceaux):
    """Affiche la ligne (si un terminal la lit) et l'ajoute au journal du capteur,
    ~/.local/state/second-cerveau/<source>.log, sur tous les systèmes."""
    ligne = " ".join([datetime.now().strftime("%Y-%m-%d %H:%M:%S")] + [str(m) for m in morceaux])
    if sys.stdout:  # sous Windows, pythonw n'a pas de sortie
        print(ligne, flush=True)
    if JOURNAL:
        if JOURNAL.exists() and JOURNAL.stat().st_size > 1_000_000:
            JOURNAL.replace(JOURNAL.with_suffix(".log.1"))  # on garde un seul ancien journal
        with JOURNAL.open("a", encoding="utf-8") as f:
            f.write(ligne + "\n")


def options(description):
    """Options communes à tous les capteurs. Chaque script peut en ajouter."""
    parser = argparse.ArgumentParser(
        description=description, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true",
                        help="montre ce qui serait importé, n'écrit rien")
    return parser


def lire_env(chemin):
    """Lit un fichier CLE=valeur. Les tâches planifiées ne voient pas les
    variables du terminal (.zshrc, .bashrc) : tout passe par ce fichier."""
    config = {}
    if chemin.exists():
        for ligne in chemin.read_text(encoding="utf-8").splitlines():
            ligne = ligne.strip()
            if ligne and not ligne.startswith("#") and "=" in ligne:
                cle, valeur = ligne.split("=", 1)
                valeur = re.sub(r"\s+#.*$", "", valeur)  # commentaire en fin de ligne
                config[cle.strip()] = valeur.strip().strip('"').strip("'")
    return config


def nom_de_fichier(texte):
    """Nom sûr sur Mac, Windows et Linux, normalisé NFC (sinon un « é » tapé
    sur Mac et le même « é » venu d'une API donnent deux fichiers différents)."""
    texte = unicodedata.normalize("NFC", texte or "")
    texte = re.sub(r'[\\/:*?"<>|#^\[\]]', " ", texte)
    texte = re.sub(r"\s+", " ", texte).strip(" .")
    return texte[:110] or "Sans titre"


def yaml(valeur):
    """Valeur de frontmatter : les dates et les mots simples restent nus,
    le reste est mis entre guillemets."""
    if isinstance(valeur, (int, float)):
        return str(valeur)
    valeur = str(valeur)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}|[a-z_]+", valeur):
        return valeur
    return '"' + valeur.replace("\\", "\\\\").replace('"', '\\"') + '"'


def sous_titres(markdown):
    """Descend les titres d'un résumé de deux niveaux (# devient ###), pour
    qu'ils se rangent sous le « ## Résumé » de la note."""
    return re.sub(r"^(#{1,4}) ", lambda m: m.group(1) + "## ", (markdown or "").strip(), flags=re.M)


def frontmatter(champs):
    lignes = ["---"]
    for cle, valeur in champs.items():
        if valeur in (None, "", []):
            continue
        if isinstance(valeur, list):
            lignes.append(f"{cle}: [" + ", ".join(yaml(v) for v in valeur) + "]")
        else:
            lignes.append(f"{cle}: {yaml(valeur)}")
    return "\n".join(lignes + ["---", ""])


class Capteur:
    def __init__(self, source, dry_run=False):
        self.source = source
        self.dry_run = dry_run
        self.fichier_env = CONFIG_DIR / f"{source}.env"
        self.config = lire_env(self.fichier_env)
        global JOURNAL
        if not dry_run:
            ETAT_DIR.mkdir(parents=True, exist_ok=True)
            JOURNAL = ETAT_DIR / f"{source}.log"
        try:
            self.tz = ZoneInfo(self.config.get("TZ") or "Europe/Paris")
        except (ZoneInfoNotFoundError, ValueError):
            # Windows sans le paquet tzdata, ou TZ mal écrit : heure locale de l'ordinateur
            self.tz = datetime.now().astimezone().tzinfo
        if self.config.get("INBOX_DIR"):
            self.inbox = Path(self.config["INBOX_DIR"]).expanduser()
            coffre_trouve = self.inbox.parent.is_dir()
        else:
            self.inbox = COFFRE / "0 INBOX"
            coffre_trouve = (COFFRE / "4 TOOLS").is_dir()
        if not coffre_trouve:
            # scripts copiés hors du coffre sans INBOX_DIR, ou chemin mal écrit :
            # on n'écrit pas au hasard sur le disque
            log(f"coffre introuvable pour {self.inbox} : mets le chemin complet de "
                f"l'inbox dans INBOX_DIR (~/.config/second-cerveau/{source}.env)")
            sys.exit(2)
        self.fichier_etat = ETAT_DIR / f"{source}.json"
        self.etat = {"importes": {}}
        if self.fichier_etat.exists():
            self.etat = json.loads(self.fichier_etat.read_text(encoding="utf-8"))
        self.crees = 0

    # ---------- configuration ----------

    def exiger(self, cle):
        valeur = self.config.get(cle)
        if not valeur:
            log(f"{cle} manquant dans ~/.config/second-cerveau/{self.source}.env")
            sys.exit(2)
        return valeur

    # ---------- état « importé une fois » ----------

    def deja_importe(self, source_id):
        return str(source_id) in self.etat["importes"]

    def marquer(self, source_id, fichier=""):
        self.etat["importes"][str(source_id)] = {
            "fichier": fichier, "le": datetime.now().isoformat(timespec="seconds")}
        self.sauver_etat()

    def sauver_etat(self):
        if self.dry_run:
            return
        ETAT_DIR.mkdir(parents=True, exist_ok=True)
        tmp = self.fichier_etat.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.etat, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(self.fichier_etat)

    # ---------- dates ----------

    def heure_locale(self, iso):
        """« 2026-12-14T09:30:00Z » vers un datetime dans le fuseau du .env."""
        if not iso:
            return None
        iso = iso.strip().replace("Z", "+00:00")
        # Python 3.9 et 3.10 n'acceptent que 3 ou 6 chiffres après la seconde
        iso = re.sub(r"\.(\d+)", lambda m: "." + (m.group(1) + "000000")[:6], iso)
        quand = datetime.fromisoformat(iso)
        if quand.tzinfo is None:
            quand = quand.replace(tzinfo=timezone.utc)
        return quand.astimezone(self.tz)

    @staticmethod
    def il_y_a(jours=0, minutes=0):
        return datetime.now(timezone.utc) - timedelta(days=jours, minutes=minutes)

    # ---------- réseau ----------

    def get_json(self, url, params=None, entetes=None):
        """GET avec nouvel essai sur 429 et 5xx. 401/403 : ConnexionRefusee."""
        if params:
            url += "?" + urllib.parse.urlencode(params, doseq=True)
        for essai in range(5):
            requete = urllib.request.Request(url, headers={
                "Accept": "application/json", "User-Agent": "second-cerveau-capteur/1.0",
                **(entetes or {})})
            try:
                with urllib.request.urlopen(requete, timeout=120) as reponse:
                    return json.load(reponse)
            except urllib.error.HTTPError as erreur:
                if erreur.code in (401, 403):
                    raise ConnexionRefusee(erreur.code) from None
                if erreur.code in (429, 500, 502, 503, 504) and essai < 4:
                    try:
                        attente = int(float(erreur.headers.get("Retry-After")))
                    except (TypeError, ValueError):
                        attente = 10 * (essai + 1)
                    time.sleep(max(1, min(attente, 120)))
                    continue
                raise

    # ---------- écriture ----------

    def ecrire_note(self, source_id, titre, quand, champs, corps):
        """Crée la note dans 0 INBOX/ et la marque comme importée.
        champs : frontmatter en plus de type, source, source_id, date, heure."""
        base = nom_de_fichier(f"{quand:%Y-%m-%d} {titre}" if quand else titre)
        chemin = self.inbox / f"{base}.md"
        if chemin.exists() and quand:
            chemin = self.inbox / f"{base} ({quand:%Hh%M}).md"
        if chemin.exists():
            chemin = self.inbox / f"{base} ({nom_de_fichier(str(source_id))[:20]}).md"
        entete = {"type": champs.pop("type", "capture"), "source": self.source,
                  "source_id": str(source_id)}
        if quand:
            entete.update({"date": f"{quand:%Y-%m-%d}", "heure": f"{quand:%H:%M}"})
        entete.update(champs)
        contenu = frontmatter(entete) + "\n" + corps.strip() + "\n"
        if self.dry_run:
            log(f"[dry-run] créerait {chemin.name} ({len(contenu)} caractères)")
            self.crees += 1
            return chemin
        self.inbox.mkdir(parents=True, exist_ok=True)
        tmp = chemin.with_name("." + chemin.name + ".tmp")
        tmp.write_text(contenu, encoding="utf-8")
        tmp.replace(chemin)  # écriture atomique : jamais de note à moitié écrite
        self.marquer(source_id, chemin.name)
        self.crees += 1
        log(f"créée : {chemin.name}")
        return chemin

    def alerte_connexion(self):
        """Une seule note d'alerte, jamais une par passage."""
        nom = self.source.capitalize()
        chemin = self.inbox / f"{nom} - connexion à refaire.md"
        log(f"{nom} refuse la clé (401/403). Alerte : {chemin.name}")
        if self.dry_run or chemin.exists():
            return
        self.inbox.mkdir(parents=True, exist_ok=True)
        chemin.write_text(
            frontmatter({"type": "alerte", "source": self.source,
                         "date": datetime.now(self.tz).strftime("%Y-%m-%d")})
            + f"\n# {nom} : connexion à refaire\n\n"
            f"Le capteur {self.source} n'arrive plus à se connecter : la clé a expiré "
            "ou a été révoquée. Plus rien n'arrive de cette source jusqu'à la réparation.\n\n"
            f"Pour réparer : lance le skill initialisation-capture et dis « répare {self.source} ». "
            "Supprime cette note une fois réparé.\n", encoding="utf-8")

    def lancer(self, fonction):
        """Point d'entrée : gère les erreurs et le bilan du passage."""
        try:
            fonction()
        except ConnexionRefusee:
            self.alerte_connexion()
            sys.exit(1)
        except urllib.error.HTTPError as erreur:
            log(f"la source répond {erreur.code}, nouvel essai au prochain passage")
            sys.exit(1)
        except urllib.error.URLError as erreur:
            log(f"réseau indisponible ({erreur.reason}), nouvel essai au prochain passage")
            sys.exit(1)
        except (TimeoutError, ConnectionError, http.client.HTTPException, json.JSONDecodeError) as erreur:
            log(f"la source ne répond pas correctement ({type(erreur).__name__}), "
                "nouvel essai au prochain passage")
            sys.exit(1)
        except Exception as erreur:
            # tout le reste (dont « Operation not permitted » sur Mac) va aussi au journal
            log(f"erreur : {type(erreur).__name__}: {erreur}")
            raise
        verbe = "à créer" if self.dry_run else "créée(s)"
        log(f"{self.source} : {self.crees} note(s) {verbe}")
