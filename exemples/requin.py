"""Requin d'orage (creature originale), fait par Claude avec ce skill.
blender -b --factory-startup -P scripts/studio.py -- exemples/requin.py sortie"""
import sys, os, bpy
from mathutils import Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import parts

out = sys.argv[sys.argv.index("--") + 1]
os.makedirs(out, exist_ok=True)
parts.reset()
c = parts.Creature({
    "bleu": "#1f8ff0", "ciel": "#55c4ff", "nuit": "#203a96", "abysse": "#141f52",
    "ventre": "#f2f8ff", "ombre": "#bcd6f5", "noir": "#0b0e1a", "blanc": "#ffffff",
    "gueule": "#a51535", "langue": "#ff5f86", "eclair": "#ffd018", "or": "#fff08a",
}, glow=("eclair", "or"), flat=("noir", "blanc", "gueule", "langue"))


def plaque(groupe, couleur, pts, ep, bevel=.18):
    """plaque epaisse (nageoire) : contour 3D plan, extrude de part et d'autre"""
    pts = [Vector(p) for p in pts]
    n = len(pts)
    nor = Vector()
    for i in range(n):
        nor += pts[i].cross(pts[(i + 1) % n])
    nor.normalize()
    v = [p - nor * ep / 2 for p in pts] + [p + nor * ep / 2 for p in pts]
    f = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    from mathutils import Matrix
    return c._finish(groupe, couleur, v, f, Matrix.Identity(4), bevel)


def profil(groupe, couleur, yz, ep, x=0, bevel=.18):
    return plaque(groupe, couleur, [(x, y, z) for y, z in yz], ep, bevel)


# ====== TETE : enorme ======
c.box("tete", "bleu", (0, -1.7, 6.0), (7.8, 5.2, 3.5), bevel=.85)                      # crane
c.box("tete", "nuit", (0, -1.15, 7.75), (7.0, 4.4, .65), top=(.72, .75), bevel=.3)        # calotte sombre
# museau pointu qui depasse de la gueule
c.box("tete", "ciel", (0, -4.75, 5.15), (6.3, 2.0, 1.55), top=(.8, .62), shift=(0, .3), bevel=.45)
c.box("tete", "ciel", (0, -5.95, 5.0), (4.0, 1.1, 1.15), top=(.75, .6), shift=(0, .15), bevel=.36)
for s in (-1, 1):
    c.box("tete", "abysse", (s * .9, -6.5, 5.1), (.42, .14, .34), rot=(0, -s * 18, 0), bevel=.06)   # narines
    # yeux style H : barre noire, petit carre blanc, sans cadre
    for col, x, y, z, w, h in (("noir", s * 2.35, -4.33, 6.65, .98, 1.65), ("blanc", s * 2.35 + .2, -4.37, 7.1, .4, .46)):
        o = c.box("tete", col, (x, y, z), (w, .08, h), bevel=0)
        o["sans_trait"] = True
    # joues et coins de la gueule
    c.box("tete", "ventre", (s * 3.55, -1.6, 4.45), (.95, 3.9, 1.0), bevel=.3)
    c.box("tete", "bleu", (s * 3.5, -.2, 3.3), (1.15, 2.2, 2.5), bevel=.35)
    for i in range(3):                                                                   # branchies
        c.box("tete", "abysse", (s * 3.93, -.55 + i * .68, 5.9 - i * .05), (.14, .3, 1.7 - i * .2), rot=(-16, 0, 0), bevel=.05)
    # eclair sur le flanc du crane
    p = [(s * 3.98, -3.9, 5.55), (s * 3.98, -2.9, 6.55), (s * 3.98, -2.55, 5.9), (s * 3.98, -1.35, 7.0)]
    for i in range(3):
        c.beam("tete", "eclair", p[i], p[i + 1], .34 - i * .03, .34 - i * .06, bevel=.05)

# gueule : large et grande ouverte
c.box("tete", "gueule", (0, -2.55, 3.25), (6.7, 3.5, 2.4), bevel=.2)
c.box("machoire", "ventre", (0, -3.05, 1.45), (7.4, 4.6, 1.35), rot=(9, 0, 0), top=(1.03, 1.02), bevel=.55)
c.box("machoire", "ombre", (0, -2.6, .65), (5.6, 3.6, .8), rot=(9, 0, 0), top=(1.2, 1.14), bevel=.3)
c.box("machoire", "langue", (0, -3.8, 2.15), (3.2, 2.8, .46), rot=(9, 0, 0), bevel=.18)
# dents du haut : grosses, les crocs des coins plus longs
for x, h, w in ((-2.8, 1.8, 1.25), (-1.65, 1.1, 1.05), (-.55, .9, 1.0), (.55, .9, 1.0), (1.65, 1.1, 1.05), (2.8, 1.8, 1.25)):
    c.spike("tete", "blanc", (x, -4.6, 4.55), (x, -4.82, 4.55 - h), w, bevel=.05)
for s in (-1, 1):
    for y, h in ((-3.5, 1.0), (-2.4, .8)):
        c.spike("tete", "blanc", (s * 3.3, y, 4.45), (s * 3.45, y, 4.45 - h), .9, bevel=.04)
    for y, h in ((-4.0, 1.0), (-2.85, .8)):
        c.spike("machoire", "blanc", (s * 3.25, y, 1.9 - (-3 - y) * .15), (s * 3.38, y, 1.95 + h), .9, bevel=.04)
# dents du bas
for x, h, w in ((-2.3, 1.45, 1.1), (-1.1, .9, .95), (0, .8, .95), (1.1, .9, .95), (2.3, 1.45, 1.1)):
    c.spike("machoire", "blanc", (x, -5.05, 1.55), (x, -5.22, 1.6 + h), w, bevel=.05)

# ====== CORPS : court, puis queue qui remonte ======
c.box("corps", "bleu", (0, 2.0, 5.1), (6.4, 3.6, 4.4), top=(.78, .9), bevel=.8)
c.box("corps", "ventre", (0, 1.7, 2.8), (5.6, 3.8, 1.9), rot=(-10, 0, 0), top=(1.08, 1.02), bevel=.55)
c.box("corps", "bleu", (0, 4.6, 4.7), (4.0, 3.0, 3.1), rot=(14, 0, 0), top=(.8, .9), bevel=.6)
c.box("corps", "ombre", (0, 4.55, 3.25), (3.3, 2.7, 1.1), rot=(14, 0, 0), bevel=.35)
c.beam("queue", "ciel", (0, 5.4, 4.9), (0, 7.9, 5.9), 2.7, 1.5, bevel=.3)
# nageoire caudale en croissant
profil("queue", "nuit", ((7.0, 6.0), (8.6, 8.4), (10.9, 10.6), (10.2, 8.1), (9.1, 6.2), (8.2, 5.2)), .95)
profil("queue", "nuit", ((7.0, 5.7), (8.3, 5.4), (9.2, 4.4), (9.9, 2.4), (8.3, 3.1), (7.3, 4.6)), .85)
profil("queue", "eclair", ((9.7, 9.55), (10.9, 10.6), (10.55, 9.15)), 1.1, bevel=.08)
profil("queue", "eclair", ((9.45, 3.35), (9.9, 2.4), (8.95, 2.85)), 1.0, bevel=.06)

# aileron dorsal : le trait enorme
profil("aileron", "nuit", ((-1.9, 7.8), (-.7, 10.3), (.9, 12.0), (3.6, 13.2), (3.0, 11.3), (3.0, 9.2), (3.7, 7.0), (1.0, 7.4)), 1.5, bevel=.4)
profil("aileron", "eclair", ((1.35, 12.2), (3.6, 13.2), (3.1, 11.65), (2.5, 11.9), (2.35, 11.25)), 1.68, bevel=.1)
for a, b in (((-1.9, 7.8), (-.7, 10.3)), ((-.7, 10.3), (.9, 12.0))):
    c.beam("aileron", "ciel", (0, a[0] - .05, a[1]), (0, b[0] - .05, b[1]), .62, .55, bevel=.12)
for s in (-1, 1):
    q = [(s * .82, -.55, 8.5), (s * .82, .75, 9.9), (s * .82, 1.1, 9.15), (s * .82, 2.3, 10.5)]
    for i in range(3):
        c.beam("aileron", "eclair", q[i], q[i + 1], .36 - i * .03, .36 - i * .07, bevel=.05)
    # cristaux d'orage au pied de l'aileron
    c.crystal("cristaux", (s * 2.3, .9, 7.1), (s * 4.6, 1.9, 10.4), 1.45, "eclair", "or")
    c.crystal("cristaux", (s * 2.5, 2.5, 6.4), (s * 5.0, 3.8, 8.0), 1.05, "eclair", "or")
# petites pointes sur le dos de la queue
for y, z, h in ((3.6, 6.7, 1.5), (4.9, 6.25, 1.15), (6.2, 6.0, .85)):
    c.spike("corps" if y < 5 else "queue", "nuit", (0, y, z - .35), (0, y + h * .75, z + h * .75), h * .85, bevel=.05)

# ====== NAGEOIRES PECTORALES : il s'appuie dessus comme sur des bras ======
for s, side in ((-1, "G"), (1, "D")):
    g = "nageoire_" + side
    c.box(g, "bleu", (s * 3.7, .9, 3.5), (1.7, 2.6, 2.0), rot=(0, -s * 28, 0), bevel=.5)        # epaule
    plaque(g, "nuit", ((s * 3.6, .3, 4.8), (s * 5.9, -.55, 3.9), (s * 7.4, -1.05, 2.0), (s * 8.0, -1.2, -.2),
                       (s * 6.3, -.65, .15), (s * 4.9, -.1, 1.3), (s * 3.6, .5, 2.2)), .95, bevel=.25)
    plaque(g, "ciel", ((s * 3.7, -.3, 4.05), (s * 5.6, -1.05, 3.25), (s * 6.7, -1.45, 1.9), (s * 5.0, -.85, 2.05), (s * 3.7, -.2, 2.8)), .3, bevel=.08)
    plaque(g, "eclair", ((s * 7.33, -1.02, 1.6), (s * 8.05, -1.2, -.23), (s * 6.4, -.67, .12), (s * 6.75, -.8, .85)), 1.15, bevel=.1)
    # petite nageoire arriere
    plaque("corps", "nuit", ((s * 1.9, 3.5, 3.5), (s * 3.8, 4.8, 1.8), (s * 3.3, 5.6, 1.9), (s * 1.7, 5.2, 3.5)), .5, bevel=.12)

parts.render(c, out)
parts.export(c, out, "requin")
