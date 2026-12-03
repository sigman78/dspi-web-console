# Renders the landing-page background: the recorded UI loop on a framed display
# resting on a sloped console desk in a dark studio cyclorama, shot with a
# shallow depth of field and a slow, calm camera.
# Every motion is periodic in the loop length, so the render loops seamlessly.
#
# Usage:
#   blender -b -P scripts/promo/scene.py -- <loopDir> <cuts.json> <outDir> [still|anim] [frames]
# <loopDir> and <cuts.json> come from loop.py; frames is a comma list for still mode.
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
loop_dir = os.path.abspath(argv[0])
cuts = {c['label']: c['t'] for c in json.load(open(argv[1]))}
cuts['seam'] = 0.0  # the loop's hard cut back to the start
out_dir = os.path.abspath(argv[2])
mode = argv[3] if len(argv) > 3 else 'still'
still_frames = [int(f) for f in argv[4].split(',')] if len(argv) > 4 else [120]

FPS = 30
frames = sorted(f for f in os.listdir(loop_dir) if f.endswith('.jpg'))
N = len(frames)
L = N / FPS

# Look parameters, tuned by eye.
SCREEN_W = 3.2
SCREEN_H = SCREEN_W * 9 / 16
TILT_DEG = 58          # display laid back from vertical
YAW_DEG = -16          # display turned away from the camera
LENS_MM = 40
FSTOP = 0.55
EMISSION = 0.85        # below 1 keeps it low key
KEY_W = 60             # soft top light
RIM_W = 120            # back-left rim light on the frame edges
WASH_W = 40            # glow on the backdrop behind the desk

# SCENE_OVERRIDES='{"FSTOP": 0.5}' tweaks the look without editing the file.
globals().update(json.loads(os.environ.get('SCENE_OVERRIDES', '{}')))

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
for engine in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try:
        scene.render.engine = engine
        break
    except TypeError:
        continue
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = N
scene.view_settings.view_transform = 'Standard'
scene.view_settings.look = 'None'
scene.eevee.taa_render_samples = 64
if hasattr(scene.eevee, 'use_raytracing'):
    scene.eevee.use_raytracing = True

world = bpy.data.worlds.new('World')
scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.002, 0.0022, 0.003, 1)


def principled(name, color, roughness, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = roughness
    b.inputs['Metallic'].default_value = metallic
    return m, b


def mesh_object(name, bm, mat):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def bevel(ob, width, segments=3):
    m = ob.modifiers.new('Bevel', 'BEVEL')
    m.width = width
    m.segments = segments
    m.limit_method = 'ANGLE'


# Display: glass screen showing the UI loop, an inner black border and a
# machined dark-metal frame. All parts sit in the rig's local space (screen
# plane at z = 0, facing +z).
screen_mat, glass = principled('Screen', (0, 0, 0), 0.14)
tex = screen_mat.node_tree.nodes.new('ShaderNodeTexImage')
img = bpy.data.images.load(os.path.join(loop_dir, frames[0]))
img.source = 'SEQUENCE'
tex.image = img
tex.image_user.frame_duration = N
tex.image_user.frame_start = 1
tex.image_user.use_cyclic = True
tex.image_user.use_auto_refresh = True
tex.interpolation = 'Cubic'
screen_mat.node_tree.links.new(tex.outputs['Color'], glass.inputs['Emission Color'])
glass.inputs['Emission Strength'].default_value = EMISSION
glass.inputs['Specular IOR Level'].default_value = 0.06

bpy.ops.mesh.primitive_plane_add(size=1)
screen = bpy.context.object
screen.scale = (SCREEN_W, SCREEN_H, 1)
screen.data.materials.append(screen_mat)

border_mat, _ = principled('Border', (0.004, 0.004, 0.005), 0.08)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -0.002))
border = bpy.context.object
border.scale = (SCREEN_W + 0.07, SCREEN_H + 0.07, 1)
border.data.materials.append(border_mat)

frame_mat, _ = principled('Frame', (0.035, 0.037, 0.042), 0.32, metallic=1.0)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.035))
frame = bpy.context.object
frame.scale = (SCREEN_W + 0.12, SCREEN_H + 0.12, 0.065)
frame.data.materials.append(frame_mat)
bevel(frame, 0.012)

rig = bpy.data.objects.new('Rig', None)
scene.collection.objects.link(rig)
for o in (screen, border, frame):
    o.parent = rig
rig.rotation_euler = (math.radians(90 - TILT_DEG), 0, math.radians(YAW_DEG))
bpy.context.view_layer.update()
to_world = screen.matrix_world.copy()
rig_world = rig.matrix_world.copy()

# Console desk: a wedge from the back of the frame down to the floor.
FLOOR_Z = -1.0
corners = [rig_world @ Vector((sx * (SCREEN_W + 0.1) / 2, sy * (SCREEN_H + 0.1) / 2, -0.07))
           for sx in (-1, 1) for sy in (-1, 1)]
bm = bmesh.new()
for c in corners:
    bm.verts.new(c)
    bm.verts.new((c.x, c.y, FLOOR_Z))
bmesh.ops.convex_hull(bm, input=bm.verts)
desk_mat, _ = principled('Desk', (0.012, 0.012, 0.014), 0.55)
desk = mesh_object('Desk', bm, desk_mat)
bevel(desk, 0.02)

# Cyclorama: floor curving up into a back wall, a seamless studio backdrop.
cyc_mat, _ = principled('Cyc', (0.02, 0.021, 0.024), 0.7)
bm = bmesh.new()
profile = [(y, FLOOR_Z) for y in (-14, 2.5)]
R = 3.0
for i in range(1, 13):
    a = math.radians(90 * i / 12)
    profile.append((2.5 + R * math.sin(a), FLOOR_Z + R * (1 - math.cos(a))))
profile.append((2.5 + R, FLOOR_Z + 12))
rows = [[bm.verts.new((x, y, z)) for (y, z) in profile] for x in (-16, 16)]
for i in range(len(profile) - 1):
    bm.faces.new((rows[0][i], rows[0][i + 1], rows[1][i + 1], rows[1][i]))
mesh_object('Cyc', bm, cyc_mat)


def area_light(name, watts, size, loc, aim, color=(1, 1, 1), size_y=None):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.energy = watts
    ld.color = color
    ld.shape = 'RECTANGLE'
    ld.size = size
    ld.size_y = size_y or size
    ob = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()


area_light('Key', KEY_W, 4, (0, 3.4, 3.0), (0, 0.8, FLOOR_Z), (0.92, 0.95, 1.0), 2)
area_light('Rim', RIM_W, 1.2, (-3.6, 3.2, 1.2), (0, 0, 0), (0.75, 0.82, 1.0))
area_light('Wash', WASH_W, 3, (0.4, 3.2, FLOOR_Z + 0.2), (0.6, 6.5, 2.2), (0.6, 0.66, 0.95))

# Camera: one calm path for the whole loop. Over the loop the camera breathes
# in and back out once (widest at the seam, where the frame and studio show)
# and sweeps a few degrees on a slow arc. Its aim eases toward each page's
# content with a wide Gaussian; the camera mostly turns to follow rather than
# sliding along. A soft focus pull covers each page switch, and the in-focus
# band drifts slowly. Everything is periodic in the loop length.
FRAMING = [  # (page switch label or None for the start, (u, v) on the screen)
    (None, (-0.04, 0.02)),
    ('tune', (0.04, 0.13)),
    ('tune-tweeter', (0.09, 0.11)),
    ('program', (-0.09, 0.14)),
    ('setup', (-0.03, 0.18)),
    ('room', (-0.04, 0.02)),
]
EASE_S = 1.6        # sigma of the aim ease between pages
FOLLOW = 0.5        # share of an aim change the camera follows by moving
DIST = (2.95, 0.4)  # mean distance and breath depth (m)
YAW = (-2.0, 5.0)   # mean and sweep (deg)
ELEV = (24.0, 1.2)  # mean and sweep (deg)
PULL = {'tune': 0.15, 'tune-tweeter': 0.06, 'program': 0.15, 'setup': 0.15, 'room': 0.15, 'seam': 0.12}
PULL_S = 0.45


def raw_framing(t):
    uv = FRAMING[0][1]
    for label, fuv in FRAMING[1:]:
        if t >= cuts[label]:
            uv = fuv
    return uv


def ease_circular(values, sigma_frames):
    kernel = [math.exp(-0.5 * (k / sigma_frames) ** 2) for k in range(-int(4 * sigma_frames), int(4 * sigma_frames) + 1)]
    total = sum(kernel)
    half = len(kernel) // 2
    return [tuple(sum(values[(f + j - half) % N][c] * w for j, w in enumerate(kernel)) / total for c in range(2)) for f in range(N)]


aim = ease_circular([raw_framing(f / FPS) for f in range(N)], EASE_S * FPS)
mean_u = sum(u for u, _ in aim) / N
mean_v = sum(v for _, v in aim) / N


def wrap_dt(t, c):
    return (t - c + L / 2) % L - L / 2


target = bpy.data.objects.new('Target', None)
scene.collection.objects.link(target)
cam_data = bpy.data.cameras.new('Cam')
cam_data.lens = LENS_MM
cam_data.dof.use_dof = True
cam_data.dof.aperture_fstop = FSTOP
cam_data.dof.aperture_blades = 7
cam = bpy.data.objects.new('Cam', cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
track = cam.constraints.new('TRACK_TO')
track.target = target
track.track_axis = 'TRACK_NEGATIVE_Z'
track.up_axis = 'UP_Y'

for f in range(1, N + 1):
    t = (f - 1) / FPS
    a = 2 * math.pi * t / L
    u, v = aim[f - 1]
    look = to_world @ Vector((u, v, 0))
    anchor = to_world @ Vector((mean_u + FOLLOW * (u - mean_u), mean_v + FOLLOW * (v - mean_v), 0))
    dist = DIST[0] + DIST[1] * math.cos(a)
    yaw = math.radians(YAW[0] + YAW[1] * math.sin(a))
    elev = math.radians(ELEV[0] + ELEV[1] * math.sin(a + 1.0))
    cam.location = anchor + Vector((dist * math.cos(elev) * math.sin(yaw), -dist * math.cos(elev) * math.cos(yaw), dist * math.sin(elev)))
    target.location = look
    focus = to_world @ Vector((u, v + 0.08 * math.sin(a + 1.1), 0))
    pull = sum(amp * math.exp(-(wrap_dt(t, cuts[k]) / PULL_S) ** 2) for k, amp in PULL.items())
    cam_data.dof.focus_distance = (cam.location - focus).length * (1 + pull)
    cam.keyframe_insert('location', frame=f)
    target.keyframe_insert('location', frame=f)
    cam_data.dof.keyframe_insert('focus_distance', frame=f)

os.makedirs(out_dir, exist_ok=True)
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
if mode == 'still':
    for f in still_frames:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(out_dir, f'still_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
else:
    scene.render.filepath = os.path.join(out_dir, 'r')
    scene.render.use_overwrite = False
    scene.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
