#!/usr/bin/env python3
"""Contrôle de début et de fin de séance : à lancer AVANT de commencer et AVANT de
conclure une séance de généalogie. Chaque point a déjà donné lieu à une erreur ;
une règle écrite ne suffit pas, ce script la vérifie.

1. Si la boîte est branchée (famille.json → messagerie = branchee) : relevée
   aujourd'hui. Après la relève (connecteur de messagerie, voir
   references/courriers.md), l'enregistrer avec `--boite-relevee`.
2. Registre des demandes : toutes ont un `etat` valide (outils/demarches.py), liste
   des demandes ouvertes et de celles à relancer.
3. Reports journal → arbre.json pour les dates de séance données
   (outils/controle_reports.py).
4. arbre.html reconstruit après la dernière modification d'arbre.json.
5. Fiche de présence (si `moi.json` → agents_paralleles = oui) : rien
   d'oublié depuis plus de 8 h (outils/presence.py).
6. Git : rien d'oublié (modifié non commité, hors outils/suivi.json) et rien de
   non poussé.

Usage : python3 outils/verifier_seance.py [JJ/MM/AAAA ...]   (défaut : aujourd'hui)
        python3 outils/verifier_seance.py --boite-relevee      (note la relève du jour)
Sortie : « OK » ou la liste des points à reprendre (code 1).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import datetime, json, pathlib, subprocess, sys

R = pathlib.Path(__file__).resolve().parent.parent
O = R / "outils"
auj = datetime.date.today()
f = O / "releve_boite.json"
if "--boite-relevee" in sys.argv:
    f.write_text(json.dumps({"derniere_releve": str(auj)}, indent=1) + "\n", encoding="utf-8")
    sys.exit(f"Relève de la boîte notée pour le {auj:%d/%m/%Y}.")
dates = sys.argv[1:] or [f"{auj:%d/%m/%Y}"]
pb = []


def run(*cmd):
    return subprocess.run([*cmd], capture_output=True, text=True, encoding="utf-8", cwd=R)


# 1. Boîte (seulement si branchée)
fam = json.loads((R / "famille.json").read_text(encoding="utf-8"))
d = json.loads(f.read_text(encoding="utf-8")).get("derniere_releve") if f.exists() else None
if fam.get("messagerie") == "branchee" and d != str(auj):
    pb.append(f"Boîte non relevée aujourd'hui (dernière : {d or 'jamais'}) → relever, puis --boite-relevee")

# 2. Registre des demandes
r = run(sys.executable, str(O / "demarches.py"))
print("=== Demandes ouvertes ===\n" + r.stdout.strip())
if r.returncode:
    pb.append("Registre des demandes : démarche(s) sans `etat` valide (voir ci-dessus)")
if "à relancer" in r.stdout:
    pb.append("Demande(s) à relancer : préparer la relance (courriel), accord de la personne avant envoi")

# 3. Reports
r = run(sys.executable, str(O / "controle_reports.py"), *dates)
if r.returncode or not (r.stdout.strip().splitlines() or [""])[-1].startswith("OK :"):
    pb.append("Reports journal → arbre incomplets :\n" + (r.stdout + r.stderr).strip())

# 4. Page reconstruite
if not (R / "arbre.html").exists() or (R / "arbre.html").stat().st_mtime + 1 < (R / "arbre.json").stat().st_mtime:
    pb.append("arbre.html plus ancien qu'arbre.json → python3 outils/construire.py")

# 5. Fiche de présence (seulement avec un autre agent en parallèle)
moi = R / "moi.json"
if moi.exists() and json.loads(moi.read_text(encoding="utf-8")).get("agents_paralleles") == "oui":
    r = run(sys.executable, str(O / "presence.py"), "liste")
    print("\n=== Présence des agents ===\n" + r.stdout.strip())
    if "PÉRIMÉE" in r.stdout:
        pb.append("Présence oubliée (> 8 h) : la rendre → python3 outils/presence.py rendre CLE --qui NOM")

# 6. Git
st = [l for l in run("git", "status", "--porcelain").stdout.splitlines()
      if not l.endswith("outils/suivi.json")]
if st:
    pb.append("Fichiers non commités : " + ", ".join(l[3:] for l in st))
relie = run("git", "remote").stdout.strip()  # sans GitHub, rien à comparer
r = run("git", "fetch", "-q") if relie else None
if r and r.returncode:
    pb.append("GitHub injoignable : impossible de savoir si tout est envoyé ou si un autre a publié → "
              + ((r.stderr.strip().splitlines() or ["git fetch a échoué"])[-1]))
behind = run("git", "rev-list", "--count", "HEAD..@{u}").stdout.strip()
if behind not in ("", "0"):
    pb.append(f"{behind} commit(s) publiés par un autre, pas encore repris → git pull --rebase --autostash")
ahead = run("git", "rev-list", "--count", "@{u}..HEAD").stdout.strip()
if ahead not in ("", "0"):
    pb.append(f"{ahead} commit(s) non poussé(s) → git pull --rebase --autostash && git push")

print("\n=== Contrôle de séance ===")
print("OK" if not pb else "\n".join(f"❌ {p}" for p in pb))
sys.exit(1 if pb else 0)
