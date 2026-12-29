"""Sanglier de givre (creature originale).
blender -b --factory-startup -P scripts/studio.py -- exemples/sanglier_givre.py sortie"""
import sys, os, bpy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import parts

out = sys.argv[sys.argv.index("--") + 1]
os.makedirs(out, exist_ok=True)
parts.reset()
c = parts.Creature({
    "neige": "#f8faff", "pelage": "#c3d8fb", "ombre": "#8fb0e8", "bleu": "#3d86ee", "nuit": "#2a4fa8", "sabot": "#232c47",
    "noir": "#10131f", "blanc": "#ffffff", "os": "#ffeec2", "rouge": "#c92a45", "langue": "#ff6f86",
    "glace": "#45d8ff", "givre": "#bdf6ff",
}, glow=("glace", "givre", "blanc"), flat=("noir", "blanc", "rouge", "langue", "os"))

# ---- corps : enorme poitrail incline, petit arriere-train
c.box("corps", "pelage", (0, .1, 5.2), (7.2, 4.6, 5.0), rot=(-8, 0, 0), top=(.82, .8), bevel=.6)
c.box("corps", "ombre", (0, 3.3, 4.0), (4.8, 3.4, 3.4), rot=(-14, 0, 0), top=(.85, .85), bevel=.45)
c.box("corps", "ombre", (0, -.1, 2.8), (5.2, 4.0, 1.2), top=(1.1, 1.05), bevel=.3)      # ventre
c.spike("corps", "neige", (0, 4.7, 4.5), (0, 6.8, 6.0), 1.3)                             # queue

# collerette de fourrure : meches pointues autour du poitrail
for x in (-2.6, -1.3, 0, 1.3, 2.6):
    c.spike("corps", "neige", (x, -2.1, 3.7), (x * 1.12, -2.9, 1.7 + abs(x) * .12), 1.5, bevel=.08)
for s in (-1, 1):
    for i, (y, z) in enumerate(((-1.2, 3.6), (.3, 3.4), (1.7, 3.5))):
        c.spike("corps", "neige", (s * 3.2, y, z), (s * (4.3 - i * .15), y + .5, z - 1.6), 1.4, bevel=.08)

# ---- pattes
for s, side in ((-1, "G"), (1, "D")):
    a = "bras_" + side
    c.box(a, "pelage", (s * 4.15, -.5, 6.0), (2.7, 3.0, 2.7), rot=(0, s * 18, 0), top=(.75, .75), bevel=.55)    # epaule
    c.beam(a, "pelage", (s * 4.3, -.7, 5.4), (s * 4.55, -1.5, 3.0), 1.9, 2.1, bevel=.3)
    c.box(a, "ombre", (s * 4.6, -1.65, 2.2), (2.8, 2.8, 2.1), top=(.8, .8), bevel=.3)                           # avant-bras
    for dx in (-.85, 0, .85):
        c.spike(a, "ombre", (s * 4.6 + dx, -2.7, 2.9), (s * 4.6 + dx * 1.2, -3.35, 1.45), .95, bevel=.05)        # meches
    c.box(a, "sabot", (s * 4.6, -1.9, .65), (3.0, 3.1, 1.3), top=(.88, .88), bevel=.22)
    for dx in (-.72, .72):
        c.box(a, "os", (s * 4.6 + dx, -3.5, .42), (1.0, .55, .75), top=(.7, .6), bevel=.12)                      # ongles
    b = "jambe_" + side
    c.box(b, "ombre", (s * 2.5, 3.6, 2.9), (2.0, 2.4, 2.6), rot=(12, 0, 0), top=(1.1, 1.1), bevel=.3)
    c.box(b, "sabot", (s * 2.6, 3.5, .65), (2.0, 2.3, 1.3), top=(.85, .85), bevel=.2)

# ---- tete : grosse, basse, en avant
c.box("tete", "neige", (0, -3.0, 6.0), (4.9, 3.0, 3.7), top=(.84, .86), bevel=.5)
c.box("tete", "bleu", (0, -4.9, 5.0), (2.9, 1.7, 1.75), top=(.82, .8), bevel=.28)          # groin
c.box("tete", "nuit", (0, -5.85, 5.05), (2.5, .42, 1.45), bevel=.18)                       # nez
for s in (-1, 1):
    c.box("tete", "noir", (s * .58, -6.1, 5.08), (.48, .12, .78), rot=(0, s * 12, 0), bevel=.05)
    # yeux a la Roblox : barre noire plate et petit carre blanc, sans cadre ni sourcils
    c.box("tete", "noir", (s * 1.25, -4.53, 6.5), (.62, .06, 1.12), bevel=0)
    c.box("tete", "blanc", (s * 1.25 + .12, -4.59, 6.84), (.22, .06, .26), bevel=0)
    # oreilles
    c.beam("tete", "neige", (s * 2.1, -2.6, 7.3), (s * 3.55, -2.3, 8.5), 1.5, .8, bevel=.18)
    c.beam("tete", "bleu", (s * 2.55, -3.0, 7.65), (s * 3.3, -2.8, 8.3), .7, .4, bevel=.08)
    # meches des joues
    c.spike("tete", "neige", (s * 2.2, -3.4, 5.6), (s * 3.5, -3.3, 4.6), 1.3, bevel=.06)
    c.spike("tete", "neige", (s * 2.1, -3.3, 4.8), (s * 3.0, -3.3, 3.5), 1.1, bevel=.05)

# gueule ouverte
c.box("tete", "rouge", (0, -4.15, 3.75), (3.0, 1.0, 1.35), bevel=.15)
c.box("machoire", "ombre", (0, -4.35, 2.75), (3.4, 2.1, .95), top=(1.04, 1.02), bevel=.25)
c.box("machoire", "langue", (0, -4.75, 3.3), (1.7, 1.3, .3), bevel=.1)
for x in (-1.05, -.36, .36, 1.05):
    c.spike("tete", "blanc", (x, -4.72, 4.3), (x, -4.82, 3.65), .5)
for x in (-.75, 0, .75):
    c.spike("machoire", "blanc", (x, -5.3, 3.2), (x, -5.35, 3.7), .45)

# defenses : trois segments qui remontent
for s, side in ((-1, "G"), (1, "D")):
    d = "defense_" + side
    p = [(s * 1.55, -4.6, 3.35), (s * 2.85, -5.5, 3.15), (s * 3.45, -5.9, 4.35), (s * 3.3, -5.7, 5.9)]
    c.beam(d, "os", p[0], p[1], 1.0, .95)
    c.beam(d, "os", p[1], p[2], .98, .72)
    c.spike(d, "os", p[2], p[3], .78)
    c.beam(d, "bleu", (s * 1.75, -4.75, 3.32), (s * 2.15, -5.02, 3.26), 1.2, 1.2, bevel=.06)   # bague

# ---- criniere : grandes pointes bleues du front a la croupe
for i, (y, z, h, w) in enumerate(((-3.6, 7.6, 1.9, 1.3), (-2.3, 7.7, 2.9, 1.75), (-.7, 7.6, 3.3, 1.95), (1.0, 7.1, 2.9, 1.8), (2.6, 5.8, 2.4, 1.5), (3.9, 5.2, 1.7, 1.2))):
    c.spike("criniere", "bleu" if i % 2 else "nuit", (0, y, z), (0, y + h * .55, z + h), w, bevel=.08)

# ---- cristaux
for s in (-1, 1):
    c.crystal("cristaux", (s * 2.5, -.2, 7.0), (s * 4.3, .3, 11.4), 1.45, "glace", "givre")
    c.crystal("cristaux", (s * 2.9, .9, 6.6), (s * 5.7, 1.9, 9.0), 1.05, "glace", "givre")
    c.crystal("cristaux", (s * 1.8, 1.6, 6.8), (s * 2.6, 3.2, 9.6), .9, "glace", "givre")

parts.render(c, out)
parts.export(c, out, "sanglier_givre")
