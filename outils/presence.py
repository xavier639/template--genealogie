#!/usr/bin/env python3
"""Fiche de présence des agents : qui travaille sur quoi, pour que deux agents
(deux fenêtres Claude, Claude et Codex ou Cursor, un agent en ligne…) ne fassent
pas le même travail en même temps sur le même arbre.

À utiliser seulement si la personne a dit qu'un autre agent travaille en
parallèle (`moi.json` → `agents_paralleles` = "oui"). Sinon, rien à faire.

Chaque agent PREND son périmètre avant de commencer et le REND à la fin.
- Dépôt relié à GitHub (remote `origin`) : la fiche `presence.json` vit sur la
  branche git `presence` (jamais fusionnée dans main). Le script la lit, la met à
  jour et la pousse. Si le `git push` échoue, le verrou n'est pas pris : le
  message le dit, et la branche locale est remise comme avant.
- Sans remote : la fiche est `travail/presence.json`, sur cet ordinateur
  seulement (valable pour deux agents sur la même machine).

Périmètres (clés) :
  lignee:N              l'ascendance du sosa N (N compris)
  sosa:A-B              les sosa A à B (ex. une série de correspondances
                        MyHeritage : chaque agent sa plage et son propre onglet)
  Les sosa se comptent depuis la personne de départ (`racine` d'arbre.json, sosa 1).
  autre texte           périmètre libre (ex. « archives:AD72 », « demarches »),
                        en conflit seulement avec la même clé
  La clé « myheritage » seule est refusée : elle ne dit pas quelle plage est prise.

Le nom d'agent est obligatoire et ne peut pas être le nom générique « agent »
(`--qui NOM` ou la variable GENEALOGIE_AGENT).

Usage :
  python3 outils/presence.py liste
  python3 outils/presence.py prendre CLE "ce que je fais" --qui NOM
  python3 outils/presence.py rendre CLE --qui NOM
Code 1 si le périmètre est déjà pris, si le nom ou la clé est refusé, ou si le
push échoue : choisir autre chose, ne pas forcer.
Une présence de plus de 8 h est « périmée » : elle peut être reprise (le dire).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import datetime
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

BRANCHE = "presence"
FICHIER = "presence.json"
PERIME_H = 8


def racine():
    force = os.environ.get("GENEALOGIE_DEPOT")
    if force:
        return Path(force).resolve()
    return Path(__file__).resolve().parent.parent


def git(args, input=None, env=None):
    return subprocess.run(
        ["git", *args], cwd=racine(), capture_output=True, text=True, encoding="utf-8", input=input, env=env,
    )


def nom_exige(qui):
    if not qui or qui.strip().lower() == "agent":
        return ("Nom d'agent requis : --qui NOM, ou la variable GENEALOGIE_AGENT. "
                "Le nom générique « agent » est refusé, pour savoir qui tient le périmètre.")
    return None


def cle_refusee(cle):
    if not cle or not cle.strip():
        return "Clé vide."
    if cle.strip().lower() == "myheritage":
        return ("La clé « myheritage » est refusée. "
                "Prends une plage sosa:A-B (sosa comptés depuis la personne de départ).")
    if cle.startswith("sosa:"):
        a, _, b = cle[5:].partition("-")
        if not a.isdigit() or (b and not b.isdigit()):
            return "Une plage sosa s'écrit sosa:A-B, avec A et B des nombres."
        if b and int(b) < int(a):
            return "Dans sosa:A-B, B doit être supérieur ou égal à A."
    return None


def a_un_remote():
    return git(["remote", "get-url", "origin"]).returncode == 0


def fichier_local():
    return racine() / "travail" / FICHIER


def ref_existe(ref):
    r = git(["rev-parse", "--verify", "--quiet", ref])
    return r.stdout.strip() if r.returncode == 0 else None


def recaler():
    """Fetch origin/presence et recale la branche locale dessus avant d'écrire.

    Si origin/presence existe, la branche locale est remise sur ce commit, même
    si elle était en retard : sinon le commit suivant n'est pas un fast-forward
    et le push est refusé. Si la branche distante n'existe pas encore, ou s'il
    n'y a pas de remote, la branche locale (ou son absence) est laissée telle quelle.
    """
    git(["fetch", "-q", "origin", BRANCHE])
    distant = ref_existe(f"refs/remotes/origin/{BRANCHE}")
    if distant:
        git(["update-ref", f"refs/heads/{BRANCHE}", distant])
    return distant


LU = {"sha": None}  # état de la branche au moment de la lecture


def lire():
    if not a_un_remote():
        f = fichier_local()
        return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else []
    LU["sha"] = None
    recaler()
    for ref in (f"refs/remotes/origin/{BRANCHE}", f"refs/heads/{BRANCHE}"):
        sha = ref_existe(ref)
        if not sha:
            continue
        show = git(["show", f"{sha}:{FICHIER}"])
        LU["sha"] = sha
        if show.returncode == 0 and show.stdout.strip():
            return json.loads(show.stdout)
        return []
    ancien = racine() / FICHIER
    if ancien.is_file():
        return json.loads(ancien.read_text(encoding="utf-8"))
    return []


def _commit(contenu, msg, parent):
    blob = git(["hash-object", "-w", "--stdin"], input=contenu)
    if blob.returncode != 0:
        return None, f"hash-object a échoué : {blob.stderr.strip()}"
    fd, nom_index = tempfile.mkstemp(prefix="presence-index-")
    os.close(fd)
    index = Path(nom_index)
    index.unlink()
    env = os.environ.copy()
    env["GIT_INDEX_FILE"] = str(index)
    try:
        if parent:
            lu = git(["read-tree", parent], env=env)
            if lu.returncode != 0:
                return None, f"read-tree a échoué : {lu.stderr.strip()}"
        maj = git(["update-index", "--add", "--cacheinfo", f"100644,{blob.stdout.strip()},{FICHIER}"], env=env)
        if maj.returncode != 0:
            return None, f"update-index a échoué : {maj.stderr.strip()}"
        tree = git(["write-tree"], env=env)
        if tree.returncode != 0:
            return None, f"write-tree a échoué : {tree.stderr.strip()}"
        args = ["commit-tree", tree.stdout.strip(), "-m", msg]
        if parent:
            args += ["-p", parent]
        commit = git(args, env=env)
        if commit.returncode != 0:
            return None, f"commit-tree a échoué : {commit.stderr.strip()}"
        return commit.stdout.strip(), None
    finally:
        if index.exists():
            index.unlink()


def ecrire(entrees, msg):
    """Écrit la fiche sur la branche presence et la pousse. Échoue si le push échoue."""
    contenu = json.dumps(entrees, ensure_ascii=False, indent=1) + "\n"
    if not a_un_remote():
        f = fichier_local()
        f.parent.mkdir(exist_ok=True)
        f.write_text(contenu, encoding="utf-8")
        return True
    recaler()
    parent = ref_existe(f"refs/heads/{BRANCHE}") or ref_existe(f"refs/remotes/origin/{BRANCHE}")
    if parent != LU["sha"]:
        print("Le verrou n'est pas pris : un autre agent vient de modifier la fiche. Relancer la commande.")
        return False
    sha, err = _commit(contenu, msg, parent)
    if err:
        print(f"Le verrou n'est pas pris : {err}")
        return False
    git(["update-ref", f"refs/heads/{BRANCHE}", sha])
    push = git(["push", "-q", "origin", f"{BRANCHE}:{BRANCHE}"])
    if push.returncode != 0:
        if parent:
            git(["update-ref", f"refs/heads/{BRANCHE}", parent])
        else:
            git(["update-ref", "-d", f"refs/heads/{BRANCHE}"])
        detail = (push.stderr or push.stdout).strip()
        print("Le verrou n'est pas pris : git push a échoué "
              f"(code {push.returncode}). Rien n'est enregistré.")
        if detail:
            print(detail)
        return False
    return True


def sosas(cle):
    """Ensemble des sosa d'une clé sosa:A-B, ou None."""
    if cle.startswith("sosa:"):
        a, _, b = cle[5:].partition("-")
        return set(range(int(a), int(b or a) + 1))
    return None


def dans_lignee(m, n):
    while m > n:
        m //= 2
    return m == n


def conflit(c1, c2):
    if c1 == c2:
        return True
    l1 = int(c1[7:]) if c1.startswith("lignee:") else None
    l2 = int(c2[7:]) if c2.startswith("lignee:") else None
    s1, s2 = sosas(c1), sosas(c2)
    if l1 and l2:
        return dans_lignee(l1, l2) or dans_lignee(l2, l1)
    if s1 and s2:
        return bool(s1 & s2)
    if l1 and s2:
        return any(dans_lignee(m, l1) for m in s2)
    if l2 and s1:
        return any(dans_lignee(m, l2) for m in s1)
    return False


def age_h(e):
    return (datetime.datetime.now() - datetime.datetime.fromisoformat(e["depuis"])).total_seconds() / 3600


def perimee(e):
    return age_h(e) > PERIME_H


def afficher(entrees):
    if not entrees:
        print("Personne ne travaille en ce moment.")
    for e in entrees:
        etat = " (PÉRIMÉE : peut être reprise)" if perimee(e) else ""
        print(f"- {e['cle']} : {e['quoi']} — {e['qui']}, depuis {e['depuis'][:16].replace('T', ' ')}{etat}")


def _qui(argv):
    qui = os.environ.get("GENEALOGIE_AGENT", "")
    if "--qui" in argv:
        i = argv.index("--qui")
        qui = argv[i + 1]
        del argv[i:i + 2]
    return qui, argv


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    qui, argv = _qui(argv)
    if not argv or argv[0] == "liste":
        afficher(lire())
        return 0
    if argv[0] not in ("prendre", "rendre") or len(argv) < 2:
        print(__doc__)
        return 2
    refus = nom_exige(qui)
    if refus:
        print(refus)
        return 1
    cmd, cle = argv[0], argv[1]
    refus = cle_refusee(cle)
    if refus:
        print(refus)
        return 1
    entrees = lire()
    if cmd == "prendre":
        pris = [e for e in entrees if conflit(cle, e["cle"]) and not perimee(e)]
        if pris:
            print("Déjà pris, choisir un autre périmètre :")
            afficher(pris)
            return 1
        entrees = [e for e in entrees if not (conflit(cle, e["cle"]) and perimee(e))]
        entrees.append({
            "cle": cle,
            "quoi": " ".join(argv[2:]) or "?",
            "qui": qui,
            "depuis": datetime.datetime.now().isoformat(timespec="seconds"),
        })
        if not ecrire(entrees, f"Présence : {qui} prend {cle}"):
            return 1
        print(f"{cle} pris par {qui}. Penser à le rendre à la fin.")
    else:
        reste = [e for e in entrees if e["cle"] != cle]
        if len(reste) == len(entrees):
            print(f"(rien à rendre pour {cle})")
            return 0
        if not ecrire(reste, f"Présence : {qui} rend {cle}"):
            return 1
        print(f"{cle} rendu.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
