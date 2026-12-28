"""Run from the project directory with Blender 4.5.3. No file is written."""
import bpy
from math import radians, degrees, sin, cos
from mathutils import Vector
from pathlib import Path

s = bpy.context.scene
obj = s.objects
layer = bpy.context.view_layer
layer.update()
assert bpy.app.version == (4, 5, 3)
assert not bpy.data.libraries and not bpy.utils.blend_paths()
assert not bpy.data.actions and not bpy.data.texts
meshes = [o for o in obj if o.type == 'MESH' and not o.hide_render]
materials = {m.name for o in meshes for m in o.data.materials if m}
drivers = [f for o in obj if o.animation_data for f in o.animation_data.drivers]
assert len(meshes) >= 8 and len(materials) >= 3 and len(drivers) >= 2
assert all(o.data.materials and len(o.data.polygons) for o in meshes)
assert all(f.driver.is_valid for f in drivers)
print('PROJECT', Path(bpy.data.filepath).name, bpy.app.version_string)
print('SCENE', len(obj), 'objects,', len(meshes), 'render-enabled meshes,', len(materials), 'mesh materials incl. studio,', sum(len(o.modifiers) for o in obj), 'modifiers,', len(drivers), 'drivers')
print('DEPENDENCIES external=0 actions=0 embedded_scripts=0')

def change(key, value):
    master[key] = value
    master.update_tag()
    layer.update()
    assert all(f.driver.is_valid for f in drivers)

def evaluated(o):
    return o.evaluated_get(bpy.context.evaluated_depsgraph_get())

def close(actual, target):
    assert abs(actual - target) < .001, (actual, target)

master = obj['CASE | MASTER']
counts, span, frame_limit = [9, 13, 5, 15, 9], 340, 190
ribs = ['Ribs | Front', 'Ribs | Rear']
extension, travel = 'Extension', [.74, .35, 0., 1., .74]
grip, base, factor = 'Grip | Bridge', 589, 290
rear, probe, offset = 'Hull | Rear', 15, 26
assert master['Rib_Count'] == counts[0] and abs(master[extension] - travel[0]) < .001
for n in counts:
    change('Rib_Count', n)
    for name in ribs:
        ev = evaluated(obj[name])
        mod = next(m for m in ev.modifiers if m.type == 'ARRAY')
        assert mod.count == n
        step = mod.constant_offset_displace.x
        close(step * (n - 1), span)
        close(ev.matrix_world.translation.x, -span / 2)
        xs = [(ev.matrix_world @ v.co).x for v in ev.data.vertices]
        close(min(xs) + max(xs), 0)
        assert max(xs) < frame_limit
    print('RIBS count=%d step=%.4f span=%.4f outer_edge=%.4f limit=%.4f' % (n, step, span, max(xs), frame_limit))
for value in travel:
    change(extension, value)
    z = obj[grip].matrix_world.translation.z
    close(z, base + factor * value)
    print('TRAVEL %s=%.2f grip_z=%.3f' % (extension, value, z))
shell = evaluated(obj[rear])
for name in ['Bore | L', 'Bore | R']:
    cutter = obj[name]
    p = shell.matrix_world.inverted() @ cutter.matrix_world.translation
    top = p + Vector((0, 0, probe))
    assert not shell.ray_cast(top, (0, 0, -1), distance=2*probe)[0]
    assert shell.ray_cast(top + Vector((offset, 0, 0)), (0, 0, -1), distance=2*probe)[0]
print('PORTS open=2 adjacent_wall=2')

visible = []
for level in [0, 1, 2]:
    change('Detail', level)
    visible.append(sum(o.type in {'MESH','CURVE','FONT'} and not o.hide_render for o in obj))
assert visible[0] < visible[1] < visible[2]
print('DETAIL render_enabled_geometry_objects', visible)
print('PASS')
