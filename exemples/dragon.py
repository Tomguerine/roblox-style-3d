"""Dragon de braise (creature originale), fait par Claude avec ce skill.
blender -b --factory-startup -P scripts/studio.py -- exemples/dragon.py sortie"""
import sys, os, math, bpy
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import parts

out = sys.argv[sys.argv.index("--") + 1]
os.makedirs(out, exist_ok=True)
parts.reset()
c = parts.Creature({
    "rouge": "#f5362c", "sang": "#b3163a", "prune": "#4a1038", "or": "#ffc22e", "creme": "#fff0b8",
    "corne": "#fff3d6", "orange": "#ff7417", "ambre": "#ffab1f", "braise": "#ffe42e", "feu": "#ff8a0a",
    "noir": "#12101a", "blanc": "#ffffff", "gueule": "#5a0a22", "langue": "#ff5f7e",
}, glow=("braise", "feu", "blanc"), flat=("noir", "blanc", "gueule", "langue", "corne"))


def chaine(g, color, pts, widths, bevel=.16, pointe=True):
    """suite de poutres ; la derniere finit en pointe"""
    n = len(pts) - 1
    for i in range(n):
        if pointe and i == n - 1:
            c.spike(g, color, pts[i], pts[i + 1], widths[i], bevel=.05)
        else:
            c.beam(g, color, pts[i], pts[i + 1], widths[i], widths[i + 1], bevel=bevel)


def plaque(g, color, pts, ep=.24):
    """membrane : polygone extrude le long de Y"""
    n = len(pts)
    v = [(x, y - ep / 2, z) for x, y, z in pts] + [(x, y + ep / 2, z) for x, y, z in pts]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(k, k + n, (k + 1) % n + n, (k + 1) % n) for k in range(n)]
    return c._finish(g, color, v, f, Matrix.Identity(4), 0)


# ================= CORPS : poitrail releve, petit arriere-train
c.box("corps", "sang", (0, .5, 4.5), (5.2, 4.2, 4.8), rot=(-12, 0, 0), top=(.82, .84), bevel=.65)
c.box("corps", "sang", (0, 3.0, 3.3), (4.6, 3.6, 3.5), rot=(-10, 0, 0), top=(.82, .85), bevel=.55)
c.box("corps", "rouge", (0, -.2, 7.8), (3.4, 2.9, 4.0), rot=(14, 0, 0), top=(.9, .9), bevel=.4)      # cou
# plastron en ecailles dorees qui se chevauchent
for z, y, w, h in ((8.15, -1.95, 2.6, 1.1), (7.15, -1.8, 3.0, 1.1), (6.05, -1.95, 3.5, 1.05), (5.0, -2.08, 3.9, 1.1), (3.9, -1.9, 3.6, 1.1), (2.85, -1.5, 3.0, 1.05)):
    c.box("corps", "or", (0, y, z), (w, .9, h), rot=(-9, 0, 0), top=(.94, .8), bevel=.22)
    c.box("corps", "creme", (0, y - .42, z - .06), (w * .62, .22, h * .55), rot=(-9, 0, 0), bevel=.08)
# coeur de braise : gros losange qui brille, sertissage d'or
G = Vector((0, -2.6, 5.25))
debut_gemme = len(c.objs)
c.box("corps", "prune", G + Vector((0, .12, .06)), (1.9, .35, 1.9), rot=(0, 45, 0), bevel=.12)
for dx, dz in ((0, 1.25), (0, -1.15), (.95, 0), (-.95, 0)):
    c.spike("corps", "braise" if dz >= 0 else "feu", G, G + Vector((dx, -.2, dz)), 1.15)
c.spike("corps", "braise", G + Vector((0, .1, 0)), G + Vector((0, -.95, 0)), 1.2)
for dx, dz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
    c.beam("corps", "or", G + Vector((dx * 1.15, -.1, dz * .1)), G + Vector((dx * .08, -.1, dz * (1.4 if dz > 0 else 1.3))), .4, .4, bevel=.06)
# gemme agrandie
for o in c.objs[debut_gemme:]:
    o.data.transform(Matrix.Translation((0, -.12, 0)) @ Matrix.Translation(G) @ Matrix.Scale(1.2, 4) @ Matrix.Translation(-G))
# crete du dos : grandes flammes
for y, z, h, w in ((1.2, 6.9, 2.7, 1.7), (2.7, 5.5, 2.2, 1.5), (4.1, 4.5, 1.7, 1.25)):
    c.crystal("corps", (0, y, z - .5), (0, y + h * .65, z + h * .8), w, "feu", "braise")

# ================= PATTES
for s, side in ((-1, "G"), (1, "D")):
    a = "patte_avant_" + side
    c.box(a, "rouge", (s * 2.95, -.45, 4.8), (2.1, 2.5, 2.4), rot=(0, s * 16, 0), top=(.74, .74), bevel=.55)
    c.beam(a, "sang", (s * 3.0, -.7, 4.3), (s * 3.25, -1.5, 2.1), 1.55, 1.75, bevel=.3)
    c.box(a, "rouge", (s * 3.3, -1.65, 1.85), (2.1, 2.2, 1.7), top=(.8, .8), bevel=.34)
    c.box(a, "prune", (s * 3.35, -2.05, .65), (2.5, 2.8, 1.3), top=(.86, .82), bevel=.28)
    for dx in (-.75, 0, .75):
        c.spike(a, "corne", (s * 3.35 + dx, -3.2, .55), (s * 3.35 + dx * 1.15, -4.15, .08), .68, bevel=.04)
    # ecailles d'epaule
    for y, z, l in ((-.9, 5.6, 1.5), (0.15, 5.5, 1.7), (1.1, 5.1, 1.4)):
        c.spike(a, "prune", (s * 3.55, y, z), (s * 4.5, y + .55, z - .2 + l * .25), 1.05, bevel=.07)
    b = "patte_arriere_" + side
    c.box(b, "rouge", (s * 2.8, 2.9, 3.0), (2.2, 3.1, 3.0), rot=(14, s * 8, 0), top=(.8, .78), bevel=.6)
    c.box(b, "sang", (s * 3.05, 2.7, 1.5), (1.6, 1.9, 1.5), bevel=.3)
    c.box(b, "prune", (s * 3.15, 2.2, .6), (2.2, 2.9, 1.2), top=(.86, .8), bevel=.26)
    for dx in (-.65, 0, .65):
        c.spike(b, "corne", (s * 3.15 + dx, .95, .5), (s * 3.15 + dx * 1.15, .1, .08), .58, bevel=.03)
    c.spike(b, "prune", (s * 3.6, 3.2, 3.8), (s * 4.55, 4.0, 4.5), 1.1, bevel=.07)

for s in (-1, 1):
    for i, (y, z) in enumerate(((2.0, 4.2), (3.0, 4.0), (3.9, 3.5))):
        c.spike("corps", "prune", (s * 2.0, y, z), (s * 2.9, y + .8, z + .7), 1.1, bevel=.07)
    for z, x in ((6.9, 1.75), (5.9, 2.25)):                            # meches d'ecailles autour du plastron
        c.spike("corps", "orange", (s * x, -1.35, z), (s * (x + 1.15), -1.9, z - .75), 1.0, bevel=.07)

# ================= QUEUE : s'enroule sur le cote gauche, finit en flamme
Q = [(0, 4.2, 3.0), (-1.3, 6.3, 1.9), (-3.8, 7.2, 1.2), (-6.4, 6.3, 1.1), (-7.8, 4.2, 1.5), (-7.9, 2.3, 2.6)]
W = [2.7, 2.15, 1.7, 1.3, .95, .7]
for i in range(5):
    c.beam("queue", "rouge" if i % 2 else "sang", Q[i], Q[i + 1], W[i], W[i + 1], bevel=.28)
for i in range(1, 5):
    p = Vector(Q[i])
    c.spike("queue", "braise" if i % 2 else "feu", p + Vector((0, 0, W[i] * .3)), p + Vector((-.2, .25, W[i] * .5 + 1.15)), W[i] * .65, bevel=.05)
t = Vector(Q[5])
def flamme(dx, dz, w, col):
    m = t + Vector((dx * 1.0, -.45, dz * .55))
    c.beam("queue", col, t, m, w * .55, w, bevel=.14)
    c.spike("queue", "braise", m, t + Vector((dx * .7, -.9, dz)), w, bevel=.06)
flamme(-.3, 4.9, 1.7, "feu")
flamme(-2.0, 3.0, 1.15, "orange")
flamme(1.5, 3.2, 1.1, "orange")
c.box("queue", "or", t, (1.15, 1.15, .75), bevel=.18)

# ================= AILES : grandes, doigts sombres, membrane festonnee
for s, side in ((-1, "G"), (1, "D")):
    a = "aile_" + side
    P = lambda x, y, z: (s * x, y, z)
    racine, coude, poignet = P(1.9, 1.4, 6.3), P(4.9, 2.0, 10.6), P(8.3, 2.3, 13.0)
    bouts = [P(14.6, 3.9, 13.8), P(13.7, 4.3, 8.5), P(10.2, 3.6, 5.5), P(6.0, 2.5, 4.4)]
    creux = [P(12.2, 3.5, 11.4), P(10.8, 3.4, 8.6), P(7.6, 2.7, 6.9)]
    for i in range(3):
        plaque(a, ("ambre", "orange", "ambre")[i], [poignet, bouts[i], creux[i], bouts[i + 1]])
    for i in range(3):                                              # coeur clair de la membrane
        w0 = Vector(poignet)
        q = [w0.lerp(Vector(v), .56) + Vector((0, -.13, 0)) for v in (bouts[i], creux[i], bouts[i + 1])]
        plaque(a, "braise" if i != 1 else "ambre", [w0 + Vector((0, -.13, 0))] + q, ep=.12)
    plaque(a, "orange", [poignet, bouts[3], P(3.9, 1.9, 5.9), racine, coude])
    chaine(a, "prune", [racine, coude], [1.5, 1.25], pointe=False)
    chaine(a, "prune", [coude, poignet], [1.3, 1.15], pointe=False)
    for i, b in enumerate(bouts):
        av = Vector(poignet) + Vector((0, -.12, 0))
        fin = Vector(b) + Vector((0, -.12, 0))
        mil = av.lerp(fin, .62)
        c.beam(a, "sang", av, mil, .78, .55, bevel=.12)
        c.spike(a, "sang", mil, av.lerp(fin, 1.07), .55, bevel=.04)
    c.box(a, "rouge", Vector(poignet) + Vector((0, -.2, 0)), (1.6, 1.3, 1.6), rot=(0, s * 35, 0), bevel=.35)
    c.spike(a, "corne", P(8.3, 2.1, 13.5), P(7.7, 1.8, 15.6), .95, bevel=.05)     # griffe du pouce

# ================= TETE : enorme
T = "tete"
c.box(T, "rouge", (0, -2.3, 8.9), (6.0, 4.4, 4.3), top=(.86, .96), bevel=.8)
# museau : large, court
c.box(T, "rouge", (0, -5.05, 7.8), (4.3, 2.7, 1.75), top=(.82, .84), bevel=.45)
c.box(T, "sang", (0, -5.0, 8.75), (1.9, 2.3, .55), top=(.7, .8), bevel=.18)                # arete du nez
for s in (-1, 1):
    c.box(T, "sang", (s * 1.25, -5.85, 8.68), (1.05, 1.0, .65), top=(.72, .72), bevel=.2)   # narines bombees
    o = c.box(T, "noir", (s * 1.3, -6.0, 9.02), (.46, .5, .1), rot=(0, s * 8, 0), bevel=.03)
    o["sans_trait"] = True
    # yeux style H : barre noire, petit carre blanc
    for color, x, z, w, h, y in (("noir", s * 1.66, 9.74, .94, 1.56, -4.55), ("blanc", s * 1.66 + .2, 10.2, .36, .4, -4.6)):
        o = c.box(T, color, (x, y, z), (w, .12, h), bevel=0)
        o["sans_trait"] = True
# cornes : grandes, annelees, vers le haut puis l'arriere
for s in (-1, 1):
    p = [(s * 2.0, -1.7, 10.5), (s * 3.55, -1.2, 12.1), (s * 4.25, -.1, 13.8), (s * 3.75, 1.5, 15.7)]
    chaine(T, "corne", p, [1.85, 1.4, .95], bevel=.22)
    for i, w in ((0, 2.0), (1, 1.55)):
        a, b = Vector(p[i]), Vector(p[i + 1])
        c.beam(T, "or", a.lerp(b, .55), a.lerp(b, .82), w * .98, w * .93, bevel=.1)
    # petite corne secondaire
    c.spike(T, "corne", (s * 2.7, -.8, 9.6), (s * 4.7, .9, 10.4), 1.05, bevel=.05)
    # collerette des joues : trois nageoires de flamme
    for (z0, x1, z1, w, col) in ((9.1, 5.1, 9.7, 1.45, "feu"), (8.1, 5.3, 7.9, 1.5, "orange"), (7.2, 4.6, 6.2, 1.25, "feu")):
        c.spike(T, col, (s * 2.7, -2.0, z0), (s * x1, -1.4, z1), w, bevel=.08)
    # arcade au-dessus, en arriere du front (pas un sourcil)
    c.spike(T, "sang", (s * 2.2, -3.3, 10.8), (s * 3.15, -2.3, 11.65), 1.15, bevel=.07)
# houppe de flammes entre les cornes
for y, z, h, w in ((-2.7, 11.0, 1.2, 1.1), (-1.5, 11.0, 2.3, 1.5), (-.15, 10.6, 2.0, 1.4)):
    c.crystal(T, (0, y, z - .3), (0, y + h * .9, z + h), w, "feu", "braise")

for s in (-1, 1):
    c.crystal(T, (s * .55, -2.2, 10.7), (s * 1.75, -.9, 12.8), 1.05, "orange", "braise")

# gueule : interieur sombre, crocs
c.box(T, "gueule", (0, -4.25, 6.45), (3.6, 2.5, 1.15), bevel=.15)
for x, l in ((-1.65, 1.05), (-.95, .55), (-.32, .45), (.32, .45), (.95, .55), (1.65, 1.05)):
    c.spike(T, "blanc", (x, -6.05, 7.05), (x, -6.15, 7.05 - l), .55 if l > .8 else .48)
M = "machoire"
c.box(M, "sang", (0, -4.2, 5.55), (3.9, 3.3, .9), rot=(9, 0, 0), top=(1.06, 1.04), bevel=.3)
c.box(M, "or", (0, -4.1, 5.05), (2.9, 2.7, .5), rot=(9, 0, 0), bevel=.18)
c.box(M, "langue", (0, -4.75, 6.0), (1.9, 2.0, .3), rot=(9, 0, 0), bevel=.12)
for x, l in ((-1.55, .8), (-.55, .45), (.55, .45), (1.55, .8)):
    c.spike(M, "blanc", (x, -5.6, 5.8), (x, -5.72, 5.8 + l), .46)

# tete + machoire : agrandies et relevees
TM = Matrix.Translation((0, -.35, 1.95)) @ Matrix.Translation((0, -1.5, 7.5)) @ Matrix.Scale(1.12, 4) @ Matrix.Translation((0, 1.5, -7.5))
for o in c.objs:
    if o["groupe"] in ("tete", "machoire"):
        o.data.transform(TM)

parts.render(c, out)
parts.export(c, out, "dragon")
