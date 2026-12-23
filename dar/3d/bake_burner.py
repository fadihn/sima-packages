"""Split the Al Dar burner into body + metal bowl, bake AO into body vertex colours (antique look)."""
import bpy, bmesh, numpy as np, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.wm.stl_import(filepath="/home/claude/dar/dar_lo.stl")
ob = bpy.context.selected_objects[0]; ob.name = "Burner"
me = ob.data
co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
c = (co[:, :2].min(0) + co[:, :2].max(0)) / 2
# centre on XY origin, base at z=0
for v in me.vertices: v.co.x -= c[0]; v.co.y -= c[1]
bm = bmesh.new(); bm.from_mesh(me)
for f in bm.faces:
    p = f.calc_center_median(); f.select = (p.x ** 2 + p.y ** 2) ** .5 < 31.5 and p.z > 44
bm.to_mesh(me); bm.free()
bpy.context.view_layer.objects.active = ob; ob.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
bowl = [o for o in bpy.context.selected_objects if o != ob][0]; bowl.name = "Burner_Bowl"
for o in (ob, bowl):
    for p in o.data.polygons: p.use_smooth = True
# AO bake to vertex colours on the body
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64
w = bpy.data.worlds.new("W"); sc.world = w; w.light_settings.distance = 5.0
m = bpy.data.materials.new("Burner_Gold"); m.use_nodes = True; ob.data.materials.append(m)
mb = bpy.data.materials.new("Burner_Bowl"); mb.use_nodes = True; bowl.data.materials.clear(); bowl.data.materials.append(mb)
ca = ob.data.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT'); ob.data.color_attributes.active_color = ca
for o in bpy.context.view_layer.objects: o.select_set(False)
ob.select_set(True); bpy.context.view_layer.objects.active = ob
bowl.hide_render = True
bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
bowl.hide_render = False
d = np.empty(len(ob.data.vertices) * 4); ca.data.foreach_get("color", d); d = d.reshape(-1, 4)
ao = d[:, 0]; print("AO percentiles", np.percentile(ao, [5, 25, 50, 75, 95]).round(3))
aot = np.clip((ao - 0.3) / 0.6, 0, 1) ** 1.4
# local relief height: raised parts bright, background dark (worn antique finish)
from scipy.ndimage import maximum_filter, minimum_filter
co = np.empty(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
r = np.hypot(co[:, 0], co[:, 1]); ang = np.arctan2(co[:, 1], co[:, 0])
NZ, NA = 60, 120
zi = np.clip((co[:, 2] / 90 * NZ).astype(int), 0, NZ - 1); ai = ((ang + np.pi) / (2 * np.pi) * NA).astype(int) % NA
gmax = np.full((NZ, NA), -1e9); gmin = np.full((NZ, NA), 1e9)
outer = r > 30
np.maximum.at(gmax, (zi[outer], ai[outer]), r[outer]); np.minimum.at(gmin, (zi[outer], ai[outer]), r[outer])
gmax = maximum_filter(gmax, size=(3, 5), mode='wrap'); gmin = minimum_filter(gmin, size=(3, 5), mode='wrap')
rng = np.maximum(gmax[zi, ai] - gmin[zi, ai], 0.8)
rel = np.clip((r - gmin[zi, ai]) / rng, 0, 1)
s = aot ** 1.3 * (0.05 + 0.95 * rel ** 2.4)
top = (co[:, 2] > 82) & outer                      # flat top ring is worn bright in the photos
s[top] = np.maximum(s[top], 0.75 * aot[top])
s[~outer] *= 0.35
s = np.clip(s, 0.03, 1)
print("shade pct", np.percentile(s, [10, 30, 50, 70, 90]).round(2))
d[:, :3] = s[:, None]; d[:, 3] = 1; ca.data.foreach_set("color", d.ravel())
bpy.ops.wm.save_as_mainfile(filepath="/home/claude/dar/burner_baked.blend")
print("ok", len(ob.data.polygons), len(bowl.data.polygons))
