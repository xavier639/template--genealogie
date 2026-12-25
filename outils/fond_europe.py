#!/usr/bin/env python3
"""Fabrique le fond « Europe de l'Ouest » de la carte : python3 outils/fond_europe.py <ne_50m_admin_0_countries.geojson>

Source : Natural Earth, pays au 1/50 000 000 (domaine public,
https://github.com/nvkelso/natural-earth-vector). Les contours sont projetés avec
la même projection que fond_france.json (départements), pour que les deux
couches se superposent, puis simplifiés. Résultat : outils/fond_europe.json
{"proj", "cadre": [x, y, l, h] du cadre Europe de l'Ouest, "pays": [[code, nom, chemin, [x, y] étiquette]]}.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
PROJ = json.loads((ICI / "fond_france.json").read_text(encoding="utf-8"))["proj"]
# Emprise gardée : de l'Irlande à la Pologne, de la Scandinavie du Sud au Maroc.
LON0, LON1, LAT0, LAT1 = -13.0, 20.0, 30.0, 60.0
# Cadre d'ouverture « Europe de l'Ouest ».
CADRE = (-11.0, 17.0, 41.0, 57.0)
TOL = 1.2  # tolérance de simplification, en unités de la carte (~1 px plein écran)


def proj(lon, lat):
    return ((lon - PROJ["lon0"]) * PROJ["c"] * PROJ["k"], (PROJ["lat0"] - lat) * PROJ["k"])


def simplifier(pts, tol):
    """Douglas-Peucker itératif."""
    if len(pts) < 4:
        return pts
    garde = [False] * len(pts)
    garde[0] = garde[-1] = True
    pile = [(0, len(pts) - 1)]
    while pile:
        a, b = pile.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy) or 1e-9
        dmax, imax = 0, None
        for i in range(a + 1, b):
            x, y = pts[i]
            dist = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / n
            if dist > dmax:
                dmax, imax = dist, i
        if imax is not None and dmax > tol:
            garde[imax] = True
            pile += [(a, imax), (imax, b)]
    return [p for p, g in zip(pts, garde) if g]


def dans_emprise(anneau):
    return any(LON0 <= lon <= LON1 and LAT0 <= lat <= LAT1 for lon, lat in anneau)


def chemin(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    morceaux = []
    for poly in polys:
        for anneau in poly[:1]:  # contour extérieur seulement (les lacs n'apportent rien ici)
            if not dans_emprise(anneau):
                continue
            brut = [proj(lon, lat) for lon, lat in anneau]
            m = len(brut) // 2  # anneau fermé : on simplifie les deux moitiés séparément
            pts = simplifier(brut[:m + 1], TOL)[:-1] + simplifier(brut[m:], TOL)
            if len(pts) < 4:
                continue
            morceaux.append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z")
    return "".join(morceaux)


def main():
    src = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    pays = []
    for f in src["features"]:
        p = f["properties"]
        c = chemin(f["geometry"])
        if not c:
            continue
        lx, ly = p.get("LABEL_X"), p.get("LABEL_Y")
        etiq = [round(v) for v in proj(lx, ly)] if lx is not None and LON0 <= lx <= LON1 and LAT0 <= ly <= LAT1 else None
        pays.append([p.get("ADM0_A3") or p.get("ISO_A3"), p.get("NAME_FR") or p.get("NAME"), c, etiq])
    (x0, y1), (x1, y0) = proj(CADRE[0], CADRE[2]), proj(CADRE[1], CADRE[3])
    out = {"proj": PROJ, "cadre": [round(x0), round(y0), round(x1 - x0), round(y1 - y0)], "pays": pays}
    (ICI / "fond_europe.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(pays)} pays, {len(json.dumps(out)) // 1024} Ko")


if __name__ == "__main__":
    main()
