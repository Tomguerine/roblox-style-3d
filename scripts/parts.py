"""Moteur "creature Roblox a grosses pieces" pour Blender 4.5.
Quelques grosses pieces (boites biseautees, piques, cristaux) + texture a studs.
Z en haut, la creature regarde vers -Y. 1 unite = 1 stud."""
import bpy, bmesh, math, os, random, json
from mathutils import Vector, Matrix, Euler

PX = 64          # taille d'une case de stud
STUD = .5        # un stud tous les 0,5


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def _rgb(h):
    h = h.lstrip("#")
    return [int(h[a:a + 2], 16) / 255 for a in (0, 2, 4)]


def _stud_image(name, hexa, studs=True):
    img = bpy.data.images.new("stud_" + name, PX, PX, alpha=True)
    base, px = _rgb(hexa), []
    c, r = PX / 2, PX * .27
    for y in range(PX):
        for x in range(PX):
            f, lift = 1.0, 0.0
            if studs:
                d = math.hypot(x + .5 - c, y + .5 - c)
                side = ((c - x) + (y - c)) / (d * 1.414 + 1e-6)     # +1 en haut a gauche
                if d <= r - 3:
                    f = 1.035
                elif d <= r:
                    f = 1.0 + .10 * side                              # bord du stud
                    lift = max(0, side) * .10
                elif d <= r + 4 and side < 0:
                    f = 1.0 + .20 * side                              # ombre portee
            col = [min(1, v * f + lift) for v in base]
            px.extend(col + [1])
    img.pixels = px
    img.filepath_raw = img.name + ".png"            # un nom par texture, sinon le FBX les confond
    img.pack()
    return img


class Creature:
    def __init__(self, palette, glow=(), flat=(), seed=4):
        self.pal, self.glow, self.flat = palette, set(glow), set(flat)
        self.rng = random.Random(seed)
        self.mats, self.objs = {}, []

    def mat(self, color):
        if color in self.mats:
            return self.mats[color]
        m = bpy.data.materials.new(color)
        m.use_nodes = True
        nt = m.node_tree
        bsdf = nt.nodes["Principled BSDF"]
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = _stud_image(color, self.pal[color], color not in self.flat)
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = .62
        bsdf.inputs["Specular IOR Level"].default_value = .2
        if color in self.glow:
            nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = .45
        self.mats[color] = m
        return m

    # ---------- pieces ----------
    def _finish(self, group, color, verts, faces, matrix, bevel):
        bm = bmesh.new()
        bv = [bm.verts.new(v) for v in verts]
        for f in faces:
            bm.faces.new([bv[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        if bevel:
            bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=1, affect="EDGES", profile=.5, clamp_overlap=True)
        bm.transform(matrix)
        bm.normal_update()
        uv = bm.loops.layers.uv.new("UVMap")
        for f in bm.faces:                       # projection boite : studs a taille constante
            n = f.normal
            a = max(range(3), key=lambda i: abs(n[i]))
            i, j = [k for k in range(3) if k != a]
            for loop in f.loops:
                loop[uv].uv = (loop.vert.co[i] / STUD, loop.vert.co[j] / STUD)
        me = bpy.data.meshes.new(group)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(self.mat(color))
        ob = bpy.data.objects.new(group, me)
        ob["groupe"] = group
        bpy.context.collection.objects.link(ob)
        self.objs.append(ob)
        return ob

    def box(self, group, color, center, size, rot=(0, 0, 0), top=(1, 1), shift=(0, 0), bevel=.12):
        """boite ; top = retrecissement du dessus (x, y), shift = decalage du dessus"""
        x, y, z = [s / 2 for s in size]
        v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z)]
        v += [(a * top[0] + shift[0], b * top[1] + shift[1], z) for a, b, _ in v]
        f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        M = Matrix.Translation(center) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
        return self._finish(group, color, v, f, M, min(bevel, min(size) * .22))

    def beam(self, group, color, a, b, wa, wb, bevel=.1):
        """poutre carree de a vers b, largeur wa -> wb"""
        a, b = Vector(a), Vector(b)
        d = b - a
        h = d.length / 2
        v = [(x * wa / 2, y * wa / 2, -h) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        v += [(x * wb / 2, y * wb / 2, h) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        M = Matrix.Translation((a + b) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        return self._finish(group, color, v, f, M, min(bevel, min(wa, wb) * .2))

    def spike(self, group, color, a, b, width, bevel=0):
        a, b = Vector(a), Vector(b)
        d = b - a
        w = width / 2
        v = [(-w, -w, 0), (w, -w, 0), (w, w, 0), (-w, w, 0), (0, 0, d.length)]
        f = [(0, 3, 2, 1), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]
        M = Matrix.Translation(a) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        return self._finish(group, color, v, f, M, bevel)

    def crystal(self, group, a, b, width, body, tip):
        a, b = Vector(a), Vector(b)
        mid = a.lerp(b, .66)
        self.beam(group, body, a, mid, width * .8, width, bevel=.06)
        self.spike(group, tip, mid, b, width)

    def tris(self):
        out = {}
        for o in self.objs:
            out[o["groupe"]] = out.get(o["groupe"], 0) + sum(len(p.vertices) - 2 for p in o.data.polygons)
        return out


def render(cr, out):
    """Le rendu se fait avec scripts/studio.py, qui recupere la creature passee ici."""


def export(cr, out, name):
    """un mesh par groupe, limite Roblox de 20 000 triangles, GLB + FBX"""
    groups = {}
    for o in cr.objs:
        groups.setdefault(o["groupe"], []).append(o)
    report, joined = cr.tris(), []
    for g, objs in groups.items():
        bpy.ops.object.select_all(action="DESELECT")
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        if len(objs) > 1:
            bpy.ops.object.join()
        objs[0].name = g
        joined.append(objs[0])
    bpy.ops.object.select_all(action="DESELECT")
    for o in joined:
        o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(out, name + ".glb"), use_selection=True, export_format="GLB")
    bpy.ops.export_scene.fbx(filepath=os.path.join(out, name + ".fbx"), use_selection=True, path_mode="COPY", embed_textures=True)
    with open(os.path.join(out, "triangles.json"), "w") as f:
        json.dump(report, f, indent=1)
    print("TRIANGLES", report, "TOTAL", sum(report.values()), "TROP" if max(report.values()) > 20000 else "OK")
