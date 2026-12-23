"""BX-03 SIMA lid-up leather box for the Al Dar incense burner (derived from the BX-01 cabinet builder (FAD_8874 / FAD_8875) — opening model.
Units: mm. Front = -Y. Lid hinges at back-top, front door drops down from bottom-front,
drawer slides out. Dimensions are estimated from the photos (edit the constants)."""
import bpy, math, sys

_a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = _a[0] if _a else "/home/claude/box/out"
EXT = _a[1] if len(_a) > 1 else "ROW-1401B9"   # exterior leather (Odoo code)
INT = _a[2] if len(_a) > 2 else "ROW-1402C"    # interior lining (Odoo code)
NAME = _a[3] if len(_a) > 3 else "SIMA_Cabinet_Box"
FIN = _a[4] if len(_a) > 4 else "D"            # hardware finish S/D/G
CLASP_MODEL = _a[5] if len(_a) > 5 else "1405"  # 1405 large / 1404 small
sys.path.insert(0, "/home/claude/bx01"); import sima_lib

# ---- dimensions (mm) -------------------------------------------------------
W, D = 145, 145          # outer width (X) and depth (Y)  -- Dar burner box 14.5x14.5x13
HB, HL = 95, 35          # body height, lid height (total 130)
T = 8                    # wall thickness (wood)
L = 2                    # velvet liner thickness
hx, hy = W / 2, D / 2

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'
sc.unit_settings.scale_length = 0.001
sc.unit_settings.length_unit = 'MILLIMETERS'

# ---- materials -------------------------------------------------------------
def mat(name, color, rough, metal=0.0, bump=0.0, sheen=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
    if bump:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexVoronoi"); n.inputs["Scale"].default_value = 0.35
        n.feature = 'DISTANCE_TO_EDGE'
        bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = bump
        bm.inputs["Distance"].default_value = 0.4
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        nt.links.new(n.outputs["Distance"], bm.inputs["Height"])
        nt.links.new(bm.outputs["Normal"], b.inputs["Normal"])
    m.diffuse_color = (*color, 1)
    return m

LEATHER = sima_lib.material(EXT, "Exterior")
VELVET = sima_lib.material(INT, "Interior")
GOLD = sima_lib.metal(FIN)
STITCH = mat("Stitch", (0.06, 0.06, 0.065), 0.8)

# ---- helpers ---------------------------------------------------------------
def box(name, mn, mx, material, bevel=0.0):
    (x0, y0, z0), (x1, y1, z1) = mn, mx
    v = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    f = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    ob.data.materials.append(material)
    if bevel:
        md = ob.modifiers.new("bevel", 'BEVEL'); md.width = bevel; md.segments = 8 if bevel >= 4 else 3; md.profile = 0.62 if bevel >= 4 else 0.5
        md.limit_method = 'ANGLE'
    return ob

def cyl(name, center, r, depth, material, axis='Z', verts=96):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=center)
    ob = bpy.context.object; ob.name = name
    if axis == 'X': ob.rotation_euler = (0, math.radians(90), 0)
    if axis == 'Y': ob.rotation_euler = (math.radians(90), 0, 0)
    ob.data.materials.append(material)
    return ob

import numpy as np, manifold3d as mf, bmesh
def _to_mf(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg); tm = ev.to_mesh()
    bm = bmesh.new(); bm.from_mesh(tm); bm.transform(ob.matrix_world); ev.to_mesh_clear()
    bmesh.ops.triangulate(bm, faces=bm.faces)
    v = np.array([x.co[:] for x in bm.verts], dtype=np.float32)
    f = np.array([[x.index for x in fa.verts] for fa in bm.faces], dtype=np.uint32)
    bm.free()
    return mf.Manifold(mf.Mesh(vert_properties=v, tri_verts=f))

def cut(target, cutter, op='DIFFERENCE'):
    bpy.context.view_layer.update()
    a, b = _to_mf(target), _to_mf(cutter)
    r = a - b if op == 'DIFFERENCE' else a + b
    m = r.to_mesh(); v = np.array(m.vert_properties)[:, :3]; f = np.array(m.tri_verts)
    inv = target.matrix_world.inverted()
    me = target.data; me.clear_geometry()
    bm = bmesh.new()
    vs = [bm.verts.new(inv @ __import__("mathutils").Vector(p)) for p in v]
    for t in f:
        try: bm.faces.new([vs[i] for i in t])
        except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.dissolve_limit(bm, angle_limit=0.01, verts=bm.verts, edges=bm.edges)
    bm.to_mesh(me); bm.free(); me.update()
    for md in list(target.modifiers): target.modifiers.remove(md)
    bpy.data.objects.remove(cutter, do_unlink=True)

def shell(name, outer, inner, material, bevel=0.0):
    o = box(name, *outer, material, bevel)
    c = box(name + "_cut", *inner, material)
    cut(o, c); return o

def empty(name, loc):
    e = bpy.data.objects.new(name, None); e.location = loc
    e.empty_display_type = 'ARROWS'; e.empty_display_size = 30
    bpy.context.collection.objects.link(e); return e

def parent(child, par):
    bpy.context.view_layer.update()
    child.parent = par
    child.matrix_parent_inverse = par.matrix_world.inverted()

# ---- BODY: open-top leather shell with suede liner --------------------------
body = shell("Body", ((-hx, -hy, 0), (hx, hy, HB)),
             ((-hx + T, -hy + T, T), (hx - T, hy - T, HB + 1)), LEATHER, bevel=5.0)
body_liner = shell("Body_Liner_Velvet", ((-hx + T + 0.2, -hy + T + 0.2, T), (hx - T - 0.2, hy - T - 0.2, HB + 2.5)),
             ((-hx + T + L, -hy + T + L, T + L), (hx - T - L, hy - T - L, HB + 4)), VELVET)
for md in []: pass
ix0, ix1 = -hx + T + L, hx - T - L
iy0, iy1 = -hy + T + L, hy - T - L
iz0 = T + L
# floor insert with a round seat sized to the burner base
plate = box("Insert_Round_Plate", (ix0, iy0, iz0), (ix1, iy1, iz0 + 15), VELVET, bevel=1.0)
RCX = 0.0
cut(plate, cyl("c", (RCX, 0, iz0 + 15), 44, 20, VELVET))
# clasp: catch on the body front, base piece + frame on the lid
cl_base, cl_catch, cl_fh = sima_lib.clasp2(CLASP_MODEL, FIN, (0, -hy, HB))

# ---- LID (hinge at back top) ------------------------------------------------
# leather hinge spine along the back seam: the lid and body read as one piece of leather when open
spine_l = cyl("Lid_Spine", (0, hy - 5, HB + 0.4), 5, W - 12, LEATHER, axis='X', verts=48)
spine_lf = box("Lid_Spine_Fill", (-hx + 6, hy - T - 4, HB - 5), (hx - 6, hy - 5, HB + 5), LEATHER)
HY = hy - 0.5
lid_h = empty("Lid_Hinge", (0, HY, HB))
lid = shell("Lid", ((-hx, -hy, HB + 0.8), (hx, hy, HB + HL)),
            ((-hx + T, -hy + T, HB - 1), (hx - T, hy - T, HB + HL - T)), LEATHER, bevel=5.0)
lid_liner = shell("Lid_Liner_Velvet",
            ((-hx + T, -hy + T, HB), (hx - T, hy - T, HB + HL - T)),
            ((-hx + T + L, -hy + T + L, HB - 1), (hx - T - L, hy - T - L, HB + HL - T - L)), VELVET)
# triangular pocket in the back-right corner of the lid (as in the photo)
zt = HB + HL - T - L
px, py = hx - T - L, hy - T - L
pv = [(px, py, zt), (px - 60, py, zt), (px, py - 60, zt),
      (px, py, zt - 3), (px - 60, py, zt - 3), (px, py - 60, zt - 3)]
pf = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
pme = bpy.data.meshes.new("Lid_Corner_Pocket"); pme.from_pydata(pv, [], pf); pme.update()
pocket = bpy.data.objects.new("Lid_Corner_Pocket", pme); bpy.context.collection.objects.link(pocket)
pocket.data.materials.append(VELVET)
for o in [lid, lid_liner, pocket]: parent(o, lid_h)
sima_lib._reparent_keep(cl_base, lid_h)
# no visible hinges on this box

# ---- smooth shading for bevels ---------------------------------------------
for o in bpy.data.objects:
    if o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = False
        sima_lib.box_uv(o)

# ---- animation: 1 closed -> 40 lid -> 70 door -> 95 drawer out -------------
sc.frame_start, sc.frame_end = 1, 100
def key(ob, path, frame, val):
    setattr(ob, path, val); ob.keyframe_insert(path, frame=frame)
key(cl_fh, "rotation_euler", 1, (0, 0, 0)); key(cl_fh, "rotation_euler", 15, (math.radians(-100), 0, 0))
key(lid_h, "rotation_euler", 1, (0, 0, 0)); key(lid_h, "rotation_euler", 15, (0, 0, 0))
key(lid_h, "rotation_euler", 55, (math.radians(-105), 0, 0))

# ---- Dar incense burner: sits in the round recess, rises after opening ----
with bpy.data.libraries.load("/home/claude/dar/burner_baked.blend") as (src, dst):
    dst.objects = ["Burner", "Burner_Bowl"]
bur, bowl = dst.objects
for o in (bur, bowl): bpy.context.collection.objects.link(o)
bur.location = (RCX, 0.0, iz0 + 5); bowl.location = bur.location
parent(bowl, bur)
z0 = bur.location.z
key(bur, "location", 1, (bur.location.x, bur.location.y, z0)); key(bur, "location", 58, (bur.location.x, bur.location.y, z0))
key(bur, "location", 95, (bur.location.x, bur.location.y, z0 + 88))

# ---- ground, lights, camera -------------------------------------------------
gm = mat("Floor_White", (0.9, 0.9, 0.9), 0.25)
bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, -5)); bpy.context.object.name = "Floor"
bpy.context.object.data.materials.append(gm)
wd = bpy.data.worlds.new("W"); sc.world = wd; wd.use_nodes = True
wd.node_tree.nodes["Background"].inputs["Color"].default_value = (0.85, 0.85, 0.87, 1)
wd.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.8
for nm, loc, e, s in (("Key", (-500, -700, 900), 1.6e6, 500), ("Fill", (700, -300, 500), 6e5, 600), ("Top", (0, 200, 1200), 8e5, 800)):
    ld = bpy.data.lights.new(nm, 'AREA'); ld.energy = e; ld.size = s
    lo = bpy.data.objects.new(nm, ld); lo.location = loc; bpy.context.collection.objects.link(lo)
    tr = lo.constraints.new('TRACK_TO'); tr.target = body
cam_d = bpy.data.cameras.new("Cam"); cam_d.lens = 50; cam_d.clip_start = 1; cam_d.clip_end = 20000
cam = bpy.data.objects.new("Camera", cam_d); bpy.context.collection.objects.link(cam); sc.camera = cam
tgt = empty("Cam_Target", (0, 0, 65))
tr = cam.constraints.new('TRACK_TO'); tr.target = tgt

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 48
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1200, 800
sc.view_settings.view_transform = 'AgX'

sc["exterior"] = EXT; sc["interior"] = INT
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/{NAME}.blend")
for o in list(bpy.data.objects):
    if o.type in ('LIGHT','CAMERA') or o.name in ('Floor','Cam_Target'): o.select_set(False); o.hide_set(True)
for o in bpy.data.objects:
    o.select_set(o.type not in ('LIGHT','CAMERA') and o.name not in ('Floor','Cam_Target'))
bpy.ops.export_scene.gltf(filepath=f"{OUT}/{NAME}.glb", export_format='GLB', use_selection=True, export_animations=True, export_yup=True, export_vertex_color='ACTIVE')
print("saved")
