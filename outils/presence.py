#!/usr/bin/env python3
"""Fiche de présence des agents : qui travaille sur quoi, pour que deux sessions
(ou deux agents) ne fassent pas le même travail en même temps.

Chaque agent PREND son périmètre avant de commencer et le REND à la fin.
Le fichier presence.json est commité et poussé à chaque changement, donc visible
des autres sessions, même sur une autre machine.

Périmètres (clés) :
  sosa:A-B              les sosa A à B (séries de correspondances MyHeritage :
                        plusieurs agents en parallèle, chacun sa plage et SON onglet
                        MyHeritage ; la limite quotidienne du site est commune)
  Les sosa se comptent depuis la personne de départ (`depart` d'arbre.json, sosa 1),
  jamais depuis un autre point de l'arbre.
  lignee:N              l'ascendance du sosa N (N compris)
  autre texte           périmètre libre (ex. « archives:AD72 », « demarches »),
                        en conflit seulement avec la même clé

Deux lignées différentes, ou une lignée et des archives d'un autre département,
peuvent tourner en parallèle : c'est voulu, pour aller plus vite.

Usage :
  python3 outils/presence.py liste
  python3 outils/presence.py prendre CLE "ce que je fais" [--qui NOM]
  python3 outils/presence.py rendre CLE [--qui NOM]
Code 1 si le périmètre est déjà pris : choisir autre chose, ne pas forcer.
Une présence de plus de 8 h est « périmée » : elle peut être reprise (le dire).
"""
import datetime, json, os, pathlib, subprocess, sys

R = pathlib.Path(__file__).resolve().parent.parent
F = R / "presence.json"
PERIME_H = 8


def git(*a):
    return subprocess.run(["git", *a], cwd=R, capture_output=True, text=True)


def lire():
    return json.loads(F.read_text()) if F.exists() else []


def ecrire(l, msg):
    F.write_text(json.dumps(l, ensure_ascii=False, indent=1) + "\n")
    git("add", "presence.json")
    git("commit", "-q", "-m", msg, "--", "presence.json")
    git("pull", "-q", "--rebase", "--autostash")
    git("push", "-q")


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


def afficher(l):
    if not l:
        print("Personne ne travaille en ce moment.")
    for e in l:
        etat = " (PÉRIMÉE : peut être reprise)" if perimee(e) else ""
        print(f"- {e['cle']} : {e['quoi']} — {e['qui']}, depuis {e['depuis'][:16].replace('T', ' ')}{etat}")


def main():
    a = sys.argv[1:]
    qui = os.environ.get("GENEALOGIE_AGENT", "agent")
    if "--qui" in a:
        i = a.index("--qui")
        qui = a[i + 1]
        del a[i:i + 2]
    git("pull", "-q", "--rebase", "--autostash")
    l = lire()
    if not a or a[0] == "liste":
        afficher(l)
        return 0
    cmd, cle = a[0], a[1]
    if cmd == "prendre":
        pris = [e for e in l if conflit(cle, e["cle"]) and not perimee(e)]
        if pris:
            print(f"❌ Déjà pris, choisir un autre périmètre :")
            afficher(pris)
            return 1
        l = [e for e in l if not (conflit(cle, e["cle"]) and perimee(e))]
        l.append({"cle": cle, "quoi": " ".join(a[2:]) or "?", "qui": qui,
                  "depuis": datetime.datetime.now().isoformat(timespec="seconds")})
        ecrire(l, f"Présence : {qui} prend {cle}")
        print(f"✅ {cle} pris par {qui}. Penser à le rendre à la fin.")
    elif cmd == "rendre":
        reste = [e for e in l if e["cle"] != cle]
        if len(reste) == len(l):
            print(f"(rien à rendre pour {cle})")
            return 0
        ecrire(reste, f"Présence : {qui} rend {cle}")
        print(f"✅ {cle} rendu.")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
