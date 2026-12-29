"""Loup de lune (creature originale), fait par Claude avec ce skill.
blender -b --factory-startup -P scripts/studio.py -- exemples/loup.py sortie"""
import sys, os, bpy
from mathutils import Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import parts

out = sys.argv[sys.argv.index("--") + 1]
os.makedirs(out, exist_ok=True)
parts.reset()
c = parts.Creature({
    "pelage": "#5b86f2", "clair": "#8fb2ff", "nuit": "#28347c", "creme": "#fff3d9", "rose": "#ff7fa6",
    "noir": "#0e1020", "blanc": "#ffffff", "rouge": "#b3213f", "langue": "#ff6f8c", "lune": "#ffc61a", "eclat": "#ffe978",
}, glow=("lune", "eclat"), flat=("noir", "blanc", "rouge", "langue"))


def plat(group, color, centre, taille, rot=(0, 0, 0)):
    o = c.box(group, color, centre, taille, rot=rot, bevel=0)
    o["sans_trait"] = True
    return o


# ---------- corps compact, poitrail releve
c.box("corps", "pelage", (0, .2, 3.8), (4.4, 3.6, 3.4), rot=(-8, 0, 0), top=(.86, .86), bevel=.6)
c.box("corps", "pelage", (0, 2.4, 3.35), (3.7, 2.6, 2.7), top=(.82, .84), bevel=.5)
c.box("corps", "nuit", (0, 1.2, 5.25), (3.0, 3.8, .9), rot=(-10, 0, 0), top=(.7, .85), bevel=.3)       # dos
c.box("corps", "creme", (0, .5, 2.25), (3.2, 4.4, .9), top=(1.1, 1.05), bevel=.3)                     # ventre
# jabot : deux rangs de grosses meches
for x, z in ((-1.55, 4.25), (0, 4.15), (1.55, 4.25)):
    c.spike("corps", "creme", (x, -1.35, z), (x * 1.25, -2.65, z - 2.0), 1.9, bevel=.1)
for x in (-.8, .8):
    c.spike("corps", "creme", (x, -1.65, 3.4), (x * 1.15, -2.45, 1.45), 1.35, bevel=.08)

# ---------- pattes courtes, grosses
for s, side in ((-1, "G"), (1, "D")):
    a = "bras_" + side
    c.box(a, "clair", (s * 2.3, -.55, 3.95), (1.7, 2.3, 2.3), rot=(0, s * 14, 0), top=(.72, .72), bevel=.45)
    c.beam(a, "pelage", (s * 2.25, -.8, 3.7), (s * 2.4, -1.45, 1.0), 1.45, 1.75, bevel=.28)
    for dy in (-.3, .45):
        c.spike(a, "clair", (s * 2.8, -.9 + dy, 2.8), (s * 3.65, -.55 + dy, 1.75), .85, bevel=.05)
    c.box(a, "nuit", (s * 2.45, -1.85, .65), (2.15, 2.5, 1.3), top=(.84, .8), bevel=.32)
    for dx in (-.66, 0, .66):
        c.box(a, "creme", (s * 2.45 + dx, -3.15, .38), (.5, .55, .7), top=(.65, .55), bevel=.12)
    b = "jambe_" + side
    c.box(b, "clair", (s * 2.15, 2.5, 3.0), (1.5, 2.6, 2.6), rot=(14, 0, 0), top=(.8, .8), bevel=.45)
    c.beam(b, "pelage", (s * 2.3, 2.9, 2.3), (s * 2.4, 2.35, .9), 1.25, 1.35, bevel=.22)
    c.box(b, "nuit", (s * 2.45, 1.95, .6), (1.8, 2.3, 1.2), top=(.84, .8), bevel=.28)
    for dx in (-.48, .48):
        c.box(b, "creme", (s * 2.45 + dx, .77, .33), (.46, .45, .6), top=(.65, .55), bevel=.1)

# ---------- tete enorme
c.box("tete", "pelage", (0, -2.45, 6.85), (5.7, 3.7, 4.1), top=(.84, 1), bevel=.7)
Y = -4.32
# museau : long, clair, truffe au bout
c.box("tete", "creme", (0, -4.9, 5.75), (2.5, 2.2, 1.35), top=(.72, .86), bevel=.3)
c.box("tete", "clair", (0, -4.65, 6.45), (1.15, 1.6, .55), top=(.7, .85), bevel=.14)              # chanfrein
c.box("tete", "noir", (0, -6.05, 6.22), (1.2, .7, .72), top=(1.12, 1), bevel=.2)                    # truffe
plat("tete", "blanc", (-.24, -6.42, 6.38), (.26, .05, .16))
for s in (-1, 1):
    # yeux : barre noire + petit carre blanc
    plat("tete", "noir", (s * 1.55, Y, 7.08), (.86, .08, 1.45))
    plat("tete", "blanc", (s * 1.55 + .17, Y - .05, 7.52), (.32, .06, .38))
    # joues creme et grandes meches
    c.box("tete", "creme", (s * 2.0, -3.85, 5.55), (1.8, 1.15, 1.35), top=(.85, .85), bevel=.3)
    c.spike("tete", "creme", (s * 2.45, -3.2, 6.25), (s * 4.45, -3.0, 5.75), 1.45, bevel=.08)
    c.spike("tete", "creme", (s * 2.4, -3.35, 5.55), (s * 4.15, -3.25, 4.35), 1.35, bevel=.08)
    c.spike("tete", "creme", (s * 2.0, -3.55, 5.1), (s * 2.95, -3.6, 3.75), 1.05, bevel=.06)
    # oreilles geantes
    base = Vector((s * 1.95, -2.2, 8.5))
    axe = Vector((s * .36, 0, 1)).normalized()
    haut = base + axe * 2.7
    c.beam("tete", "pelage", base, haut, 2.4, 1.3, bevel=.16)
    c.spike("tete", "nuit", haut - axe * .12, haut + axe * 1.6, 1.36, bevel=.04)
    c.box("tete", "rose", (s * 2.33, -3.1, 9.65), (1.3, .5, 2.25), rot=(-8, s * 20, 0), top=(.08, .6), bevel=.06)
    c.spike("tete", "creme", (s * 1.8, -3.15, 8.75), (s * 2.3, -3.55, 10.1), .7, bevel=.03)
# croissant de lune sur le front, d'une seule piece
import math
from mathutils import Matrix
n = 16
ext = [(.78 * math.cos(math.radians(a)), .78 * math.sin(math.radians(a))) for a in [55 + 250 * k / n for k in range(n + 1)]]
a0, a1 = Vector(ext[0]), Vector(ext[-1])
ctrl = Vector((-.22, .0))
inte = [tuple((1 - t) ** 2 * a1 + 2 * t * (1 - t) * (ctrl * 1.6) + t * t * a0) for t in [k / n for k in range(1, n)]]
pts2 = ext + inte
m = len(pts2)
v = [(x, d, z) for d in (-.07, .07) for x, z in pts2]
f = [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(k, k + m, (k + 1) % m + m, (k + 1) % m) for k in range(m)]
o = c._finish("tete", "lune", v, f, Matrix.Translation((.1, Y - .05, 8.12)) @ Matrix.Rotation(math.radians(28), 4, "Y"), 0)
o["sans_trait"] = True
# toupet
for x, h, w in ((-.9, 1.3, 1.1), (0, 2.1, 1.5), (.9, 1.3, 1.1)):
    c.spike("tete", "nuit", (x, -3.0, 8.7), (x * 1.5, -1.7, 8.7 + h), w, bevel=.08)

# gueule ouverte, crocs
c.box("tete", "rouge", (0, -4.3, 4.78), (2.1, 1.5, .75), bevel=.12)
c.box("machoire", "creme", (0, -4.6, 4.12), (2.15, 2.0, .7), top=(1.08, 1.04), bevel=.22)
c.box("machoire", "langue", (0, -5.0, 4.52), (1.2, 1.35, .24), bevel=.1)
for s in (-1, 1):
    c.spike("tete", "blanc", (s * .85, -5.68, 5.2), (s * .88, -5.82, 4.38), .48)
    c.spike("tete", "blanc", (s * .32, -5.78, 5.15), (s * .32, -5.85, 4.8), .34)
    c.spike("machoire", "blanc", (s * .78, -5.38, 4.4), (s * .8, -5.5, 5.0), .38)

# ---------- criniere sur la nuque et le dos
for i, (y, z, h, w) in enumerate(((-1.4, 8.4, 2.0, 1.8), (-.2, 7.5, 2.1, 1.9), (.7, 5.7, 2.2, 1.7), (2.0, 4.9, 1.8, 1.45), (3.1, 4.5, 1.3, 1.1))):
    c.spike("criniere", "nuit" if i % 2 == 0 else "clair", (0, y, z), (0, y + h * .75, z + h * .7), w, bevel=.08)
for s in (-1, 1):
    c.spike("criniere", "nuit", (s * 2.3, -1.4, 7.7), (s * 4.0, .0, 8.5), 1.55, bevel=.08)
    c.spike("criniere", "clair", (s * 2.3, -1.2, 6.5), (s * 4.1, .1, 6.4), 1.45, bevel=.08)
    # cristaux de lune aux epaules
    c.crystal("cristaux", (s * 1.7, .3, 4.8), (s * 4.9, .5, 8.4), 1.6, "lune", "eclat")
    c.crystal("cristaux", (s * 1.6, 1.5, 4.5), (s * 4.3, 2.4, 6.4), 1.15, "lune", "eclat")

# ---------- queue en panache, releve sur le cote
P = [Vector(p) for p in ((0, 3.2, 3.8), (-1.7, 4.6, 3.9), (-3.7, 5.0, 4.8), (-5.2, 4.9, 6.5), (-5.7, 4.5, 8.6), (-5.3, 4.0, 10.5))]
L = (1.1, 1.8, 2.45, 2.95, 2.9, 2.35)
for i in range(5):
    d = (P[i + 1] - P[i]).normalized() * .3
    c.beam("queue", "clair" if i == 2 else "pelage", P[i] - d, P[i + 1] + d, L[i], L[i + 1], bevel=.6)
c.beam("queue", "creme", (-5.35, 4.05, 10.2), (-4.9, 3.5, 11.5), 2.75, 2.1, bevel=.45)
c.spike("queue", "creme", (-4.95, 3.55, 11.3), (-3.5, 2.5, 13.4), 2.1, bevel=.08)
for a, b, w in (((-5.6, 4.2, 9.6), (-7.5, 4.1, 11.0), 1.5), ((-5.8, 4.6, 7.9), (-8.0, 4.9, 8.5), 1.6),
                ((-5.0, 5.1, 6.1), (-7.0, 5.7, 5.7), 1.5), ((-3.6, 5.2, 4.6), (-4.9, 6.2, 3.3), 1.25)):
    c.spike("queue", "nuit", a, b, w, bevel=.07)
for x in (-1, 1):
    c.spike("queue", "creme", (-5.1 + x * .75, 3.35, 10.5), (-5.0 + x * 1.25, 2.75, 9.1), .95, bevel=.05)
# bracelets de lune aux pattes avant
for s2, side in ((-1, "G"), (1, "D")):
    c.box("bras_" + side, "lune", (s2 * 2.41, -1.5, 1.45), (1.98, 2.0, .46), rot=(-13, 0, 0), bevel=.1)

# ---------- pieds a Z=0, collection "modele", .blend avec la bete seule
bpy.context.view_layer.update()
bas = min((o.matrix_world @ v.co).z for o in c.objs for v in o.data.vertices)
for o in c.objs:
    for v in o.data.vertices:
        v.co.z -= bas
    o.data.update()

parts.render(c, out)
parts.export(c, out, "loup")
