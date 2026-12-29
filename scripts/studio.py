"""Rendu en vraie scene 3D : sol a studs, ombres portees, objectif photo, pas de retouche d'image.
blender -b --factory-startup -P studio.py -- <modele.py> <dossier> [idle]"""
import sys, os, math, runpy, bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parts

modele, out = sys.argv[sys.argv.index("--") + 1:][:2]
REPOS = "idle" in sys.argv                             # boucle de repos de 3 s
out = os.path.abspath(out)
modele = os.path.abspath(modele)
os.makedirs(out, exist_ok=True)

pris = {}
parts.render = lambda cr, *a, **k: pris.setdefault("cr", cr)
export = parts.export
parts.export = lambda cr, o, nom: pris.setdefault("nom", nom)
sys.argv = [modele, "--", out]
runpy.run_path(modele, run_name="__main__")
cr = pris["cr"]

sc = bpy.context.scene
try:
    sc.render.engine = "BLENDER_EEVEE_NEXT"          # Blender 4.2 a 4.5
except TypeError:
    sc.render.engine = "BLENDER_EEVEE"               # Blender 5 et plus
sc.render.resolution_x = int(os.environ.get("LARGEUR", 1100))
sc.render.resolution_y = int(os.environ.get("HAUTEUR", 1100))
sc.view_settings.view_transform = "Standard"
sc.eevee.use_raytracing = True                       # ombres de contact entre les pieces
sc.eevee.taa_render_samples = 96

for m in cr.mats.values():                           # plastique un peu brillant
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = .42
    b.inputs["Specular IOR Level"].default_value = .35

pts = [o.matrix_world @ Vector(c) for o in cr.objs for c in o.bound_box]
lo = Vector([min(p[a] for p in pts) for a in range(3)])
hi = Vector([max(p[a] for p in pts) for a in range(3)])
milieu, rayon = (lo + hi) / 2, (hi - lo).length / 2

# sol d'herbe a studs
sol = parts.Creature({"herbe": "#57c93a"})
sol.box("sol", "herbe", (0, 0, lo.z - 1.0), (600, 600, 2.0), bevel=0)

w = bpy.data.worlds.new("ciel")
sc.world = w
w.use_nodes = True
nt = w.node_tree
coord = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
rampe = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(coord.outputs["Generated"], sep.inputs[0])
nt.links.new(sep.outputs["Z"], rampe.inputs[0])
rampe.color_ramp.elements[0].position, rampe.color_ramp.elements[0].color = 0.0, (.55, .76, .95, 1)
rampe.color_ramp.elements[1].position, rampe.color_ramp.elements[1].color = .35, (.13, .38, .85, 1)
nt.links.new(rampe.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = .75

for nom, force, rot, couleur, angle in (("soleil", 3.0, (48, 0, -52), (1, .93, .82), .04), ("contre", 1.3, (60, 0, 135), (.6, .78, 1), .3)):
    li = bpy.data.lights.new(nom, "SUN")
    li.energy, li.color, li.angle = force, couleur, angle
    o = bpy.data.objects.new(nom, li)
    o.rotation_euler = [math.radians(a) for a in rot]
    sc.collection.objects.link(o)

cam = bpy.data.cameras.new("cam")
cam.lens = 55
co = bpy.data.objects.new("cam", cam)
sc.collection.objects.link(co)
sc.camera = co
az, el = math.radians(float(os.environ.get("AZIMUT", -32))), math.radians(float(os.environ.get("ELEVATION", 14)))
dist = rayon / math.sin(cam.angle / 2) * float(os.environ.get("RECUL", .98))
pos = milieu + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist
co.location = pos
co.rotation_euler = (milieu - pos).to_track_quat("-Z", "Y").to_euler()
cam.dof.use_dof = True                               # leger flou au loin : donne la profondeur
cam.dof.focus_distance = dist - rayon * .35
cam.dof.aperture_fstop = .18
if not REPOS:
    sc.render.filepath = os.path.join(out, "rendu.png")
    bpy.ops.render.render(write_still=True)
    export(cr, out, pris.get("nom", "modele"))            # GLB + FBX
    sys.exit()

# repos : lent et discret, pattes au sol ; le corps respire, la tete suit avec du retard
def pivot(pos, parent=None):
    e = bpy.data.objects.new("pivot", None)
    sc.collection.objects.link(e)
    e.location = Vector(pos)
    if parent:
        e.parent = parent
        e.matrix_parent_inverse = parent.matrix_world.inverted()
    bpy.context.view_layer.update()
    return e


corps = pivot((0, .5, 3.0))
tete = pivot((0, -2.0, 5.4), corps)
haut = {"corps": corps, "criniere": corps, "cristaux": corps, "tete": tete, "machoire": tete, "defense_G": tete, "defense_D": tete}
for o in cr.objs:
    p = haut.get(o["groupe"])
    if p:
        o.parent = p
        o.matrix_parent_inverse = p.matrix_world.inverted()
N = 72
zc, zt = corps.location.z, tete.location.z
for f in range(N):
    t = 2 * math.pi * f / N
    corps.location.z = zc + .13 * math.sin(t)
    corps.scale = (1, 1, 1 + .012 * math.sin(t))
    tete.location.z = zt + .16 * math.sin(t - 1.0)
    tete.rotation_euler.x = math.radians(4.0 * math.sin(t - 1.0))
    for e in (corps, tete):
        for chemin in ("location", "rotation_euler", "scale"):
            e.keyframe_insert(chemin, frame=f)
sc.frame_start, sc.frame_end = 0, N - 1
sc.render.fps = 24
sc.render.resolution_x = sc.render.resolution_y = 800
sc.eevee.taa_render_samples = 48
sc.render.filepath = os.path.join(out, "i_")
bpy.ops.render.render(animation=True)
