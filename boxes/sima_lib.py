"""SIMA box library helpers: textured materials by Odoo code + real-scale box UVs."""
import bpy, bmesh, json, os

TEX = os.environ.get("SIMA_TEX", "/home/claude/mat/tex")
UV_MM = 100.0  # 1 UV unit = 100 mm on the object

def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def lib():
    return json.load(open(f"{TEX}/materials.json"))

def material(code, slot_name=None):
    """Material for an Odoo code (e.g. ROW-1401B9). slot_name renames it (Exterior/Interior)."""
    info = lib()[code]
    name = slot_name or code
    m = bpy.data.materials.new(name); m.use_nodes = True
    m["odoo_code"] = code; m["sima_name"] = info["name"]
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    leather = info["kind"] == "leather"
    b.inputs["Roughness"].default_value = 0.45 if leather else 0.95
    if not leather:
        b.inputs["Sheen Weight"].default_value = 0.5
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    s = UV_MM / info["tile_mm"]; mp.inputs["Scale"].default_value = (s, s, 1)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    col = nt.nodes.new("ShaderNodeTexImage")
    col.image = bpy.data.images.load(f"{TEX}/{code}_color.jpg", check_existing=True)
    nt.links.new(mp.outputs["Vector"], col.inputs["Vector"])
    nt.links.new(col.outputs["Color"], b.inputs["Base Color"])
    hi = nt.nodes.new("ShaderNodeTexImage")
    hi.image = bpy.data.images.load(f"{TEX}/{code}_height.jpg", check_existing=True)
    hi.image.colorspace_settings.name = "Non-Color"
    nt.links.new(mp.outputs["Vector"], hi.inputs["Vector"])
    bm = nt.nodes.new("ShaderNodeBump")
    bm.inputs["Strength"].default_value = 0.35 if leather else 0.5
    bm.inputs["Distance"].default_value = 0.3
    nt.links.new(hi.outputs["Color"], bm.inputs["Height"])
    nt.links.new(bm.outputs["Normal"], b.inputs["Normal"])
    m.diffuse_color = (*[_lin(c) for c in info["mean_srgb"]], 1)
    return m

def box_uv(ob):
    """Cube-project UVs in object space at real scale (UV_MM per unit)."""
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = f.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for l in f.loops:
            p = l.vert.co
            u, v = [(p.y, p.z), (p.x, p.z), (p.x, p.y)][ax]
            l[uv].uv = (u / UV_MM, v / UV_MM)
    bm.to_mesh(me); bm.free(); me.update()

# ---- metal finishes (Odoo suffix) -------------------------------------------
FINISH = {"S": ("Silver chrome", (0.93, 0.93, 0.95), 0.06),
          "D": ("Gold", (0.95, 0.82, 0.52), 0.08),
          "G": ("Gunmetal", (0.44, 0.44, 0.47), 0.08)}

def metal(f):
    name = f"Metal_{f}"
    if name in bpy.data.materials: return bpy.data.materials[name]
    label, srgb, rough = FINISH[f]
    m = bpy.data.materials.new(name); m.use_nodes = True; m["finish"] = label
    b = m.node_tree.nodes["Principled BSDF"]
    lin = tuple(_lin(c) for c in srgb)
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Metallic"].default_value = 1.0; b.inputs["Roughness"].default_value = rough
    m.diffuse_color = (*lin, 1)
    return m

def _cyl_x(name, x0, x1, y, z, r, mat, verts=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=x1 - x0, location=((x0 + x1) / 2, y, z),
                                        rotation=(0, 1.5707963, 0))
    o = bpy.context.object; o.name = name; o.data.materials.append(mat); return o

def _plate(name, mn, mx, mat):
    (x0, y0, z0), (x1, y1, z1) = mn, mx
    v = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    f = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.data.materials.append(mat); return o

def hinge_1403(finish, x0, y, z, direction=1):
    """ROW-1403 L hinge: barrel Ø4 mm x 24 mm (4 knuckles of 6 mm) along +X from x0 (direction ±1).
    Axis at (y, z). Leaves run down into the body back wall (45 mm) and up into the lid (30 mm).
    Returns (body_parts, lid_parts)."""
    mt = metal(finish); body, lid = [], []
    for i in range(4):
        a = x0 + direction * (i * 6 + 0.2); b = x0 + direction * (i * 6 + 5.8)
        k = _cyl_x(f"ROW-1403{finish}_knuckle{i}", min(a, b), max(a, b), y, z, 2.0, mt)
        (body if i % 2 == 0 else lid).append(k)
    xs = sorted([x0, x0 + direction * 24])
    body.append(_plate(f"ROW-1403{finish}_leaf_body", (xs[0], y - 5.6, z - 45), (xs[0] + 5, y - 4.4, z - 1.5), mt))
    lid.append(_plate(f"ROW-1403{finish}_leaf_lid", (xs[1] - 5, y - 5.6, z + 1.5), (xs[1], y - 4.4, z + 30), mt))
    for o in body + lid: o["odoo_code"] = f"ROW-1403{finish}"
    return body, lid

# ---- ROW-1404 / ROW-1405 two-plate clasp -------------------------------------
CLASP = {"1405": (47.0, 31.0), "1404": (38.0, 25.0)}   # W x H mm, measured with ruler 2026-12-20

def clasp(model, finish, y_face, z_seam):
    """Clasp mounted on a front face (outward = -Y) at y_face; lid/door seam at z_seam.
    Returns (lid_parts, door_parts). Upper plate on the lid; U-frame + lower plate on the door/body."""
    W, H = CLASP[model]; mt = metal(finish); code = f"ROW-{model}{finish}"
    side, bot = 0.085 * W, 0.15 * H          # frame bar widths
    up_h = 0.40 * H                          # upper plate height (on the lid)
    t_frame, t_plate = 2.6, 4.0              # proud of the surface
    z0 = z_seam - (H - up_h)                 # frame bottom
    px = W / 2 - side - 0.6
    door = [
        _plate(f"{code}_frame_L", (-W/2, y_face - t_frame, z0), (-W/2 + side, y_face, z_seam + up_h - 1.0), mt),
        _plate(f"{code}_frame_R", (W/2 - side, y_face - t_frame, z0), (W/2, y_face, z_seam + up_h - 1.0), mt),
        _plate(f"{code}_frame_B", (-W/2 + side, y_face - t_frame, z0), (W/2 - side, y_face, z0 + bot), mt),
        _plate(f"{code}_plate_low", (-px, y_face - t_plate, z0 + bot + 0.6), (px, y_face, z_seam - 0.4), mt),
    ]
    lid = [_plate(f"{code}_plate_up", (-px, y_face - t_plate, z_seam + 0.4), (px, y_face, z_seam + up_h), mt)]
    for o in door + lid:
        o["odoo_code"] = code
        bv = o.modifiers.new("bevel", 'BEVEL'); bv.width = 0.5; bv.segments = 2
    return lid, door

# ---- ROW-1404 / ROW-1405 clasp, working version (2026-12-20) -----------------
# Two pieces, as photographed: (1) BASE piece = cover plate with a hinged rectangular FRAME,
# (2) CATCH plate with a small pin. Closed: the frame lies flat over the seam and surrounds the
# catch plate. Opening: the frame flips outward on its hinge, then the two halves separate.
def _reparent_keep(o, par):
    bpy.context.view_layer.update()
    mw = o.matrix_world.copy(); o.parent = par; o.matrix_world = mw

def clasp2(model, finish, loc, rot_y_deg=0.0):
    """Build at seam origin: local +Z = base-piece side, local -Y = outward.
    Returns (mount_base, mount_catch, frame_hinge). Reparent the mounts (keeping world transform)
    to the moving parts; animate frame_hinge.rotation_euler.x (0 closed -> about -100° open)."""
    import mathutils
    W, H = CLASP[model]; mt = metal(finish); code = f"ROW-{model}{finish}"
    s = 0.085 * W                 # frame bar width
    hc = 0.40 * H                 # cover plate height (base side)
    hf = 0.60 * H                 # frame reach past the seam (catch side)
    fb = 0.15 * H                 # far bar of the frame
    t_cov, t_frame, t_catch = 4.2, 2.6, 3.6
    root = bpy.data.objects.new(f"{code}_root", None); bpy.context.collection.objects.link(root)
    mb = bpy.data.objects.new(f"{code}_mount_base", None); bpy.context.collection.objects.link(mb)
    mc = bpy.data.objects.new(f"{code}_mount_catch", None); bpy.context.collection.objects.link(mc)
    fh = bpy.data.objects.new(f"{code}_frame_hinge", None); bpy.context.collection.objects.link(fh)
    for e in (mb, mc): e.parent = root
    zh = 0.12 * H                 # hinge axis, hidden under the cover plate
    fh.parent = mb; fh.location = (0, -1.4, zh)
    parts = []
    # base piece: thin base plate + raised cover plate
    parts.append((_plate(f"{code}_base", (-W/2 + 0.5, -1.2, 0.6), (W/2 - 0.5, 0, hc), mt), mb))
    parts.append((_plate(f"{code}_cover", (-W/2 + 0.6 * s, -t_cov, 0.5), (W/2 - 0.6 * s, 0, hc - 0.3), mt), mb))
    # frame (rectangular loop), modelled in hinge-local coordinates
    fz0, fz1 = -hf - zh, hc - 2.0 - zh          # bottom (far bar) .. top (under cover)
    fy0, fy1 = -t_frame + 1.4, 1.4               # so it sits flush on the face
    frame = [
        _plate(f"{code}_frame_L", (-W/2, fy0, fz0), (-W/2 + s, fy1, fz1), mt),
        _plate(f"{code}_frame_R", (W/2 - s, fy0, fz0), (W/2, fy1, fz1), mt),
        _plate(f"{code}_frame_far", (-W/2 + s, fy0, fz0), (W/2 - s, fy1, fz0 + fb), mt),
        _plate(f"{code}_frame_near", (-W/2 + s, fy0, fz1 - 3), (W/2 - s, fy1, fz1), mt),
    ]
    for o in frame: parts.append((o, fh))
    # catch plate with pin (inside the frame window)
    cz0, cz1 = -hf + fb + 0.6, -0.4
    parts.append((_plate(f"{code}_catch", (-W/2 + s + 0.6, -t_catch, cz0), (W/2 - s - 0.6, 0, cz1), mt), mc))
    parts.append((_plate(f"{code}_catch_base", (-W/2 + 0.8, -1.0, cz0 - 1.5), (W/2 - 0.8, 0, cz1), mt), mc))
    for o, par in parts:
        o.parent = par; o["odoo_code"] = code
        bv = o.modifiers.new("bevel", 'BEVEL'); bv.width = 0.45; bv.segments = 2
    root.location = loc; root.rotation_euler = (0, math.radians(rot_y_deg), 0)
    bpy.context.view_layer.update()
    return mb, mc, fh

import math
