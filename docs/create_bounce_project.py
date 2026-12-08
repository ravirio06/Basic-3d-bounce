# Milestone 3: A basic 3D bounce
# Generates a ball/ground scene in Blender, keyframes one ball drop and rebound
# with the ball bottom never passing below z = 0.0, saves a .blend, and renders a clip.

import bpy
from mathutils import Vector
from pathlib import Path

# 1. Clean scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    for block in list(datablocks):
        if block.users == 0:
            datablocks.remove(block)

scene = bpy.context.scene
scene.name = "Milestone 3 - Basic 3D Bounce"
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 49

# 2. Ground plane/slab with top face strictly at z = 0.0
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, -0.10))
ground = bpy.context.object
ground.name = "Ground"
ground.dimensions = (10.0, 10.0, 0.20)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

ground_mat = bpy.data.materials.new("StudioGround")
ground_mat.use_nodes = True
bsdf_g = ground_mat.node_tree.nodes.get("Principled BSDF")
bsdf_g.inputs["Base Color"].default_value = (0.14, 0.18, 0.24, 1.0)
bsdf_g.inputs["Roughness"].default_value = 0.78
ground.data.materials.append(ground_mat)

# 3. Ball with radius R = 0.50 -> bottom = location.z - 0.50
BALL_RADIUS = 0.50
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=BALL_RADIUS, location=(0.0, 0.0, 3.50))
ball = bpy.context.object
ball.name = "BounceBall"
bpy.ops.object.shade_smooth()

ball_mat = bpy.data.materials.new("CoralBounceBall")
ball_mat.use_nodes = True
bsdf_b = ball_mat.node_tree.nodes.get("Principled BSDF")
bsdf_b.inputs["Base Color"].default_value = (0.92, 0.34, 0.18, 1.0)
bsdf_b.inputs["Roughness"].default_value = 0.28
ball.data.materials.append(ball_mat)

# 4. Frame Plan (bottom stays >= 0.0; exact contact at z = BALL_RADIUS = 0.50)
# Frame  1: Drop start (center z = 3.50, bottom = 3.00)
# Frame 19: Floor contact (center z = 0.50, bottom = 0.00)
# Frame 35: Rebound peak (center z = 2.10, bottom = 1.60)
# Frame 49: Second contact / settle (center z = 0.50, bottom = 0.00)
frame_plan = [
    (1, 3.50),
    (19, BALL_RADIUS),
    (35, 2.10),
    (49, BALL_RADIUS),
]

for frame, z_val in frame_plan:
    ball.location.z = z_val
    ball.keyframe_insert(data_path="location", index=2, frame=frame)

# Adjust F-curve handles so contact keyframes (19, 49) use sharp VECTOR handles
# preventing Bezier overshoot below z = 0.50 (bottom never penetrates z = 0.0).
if ball.animation_data and ball.animation_data.action:
    for fcurve in ball.animation_data.action.fcurves:
        if fcurve.data_path == "location" and fcurve.array_index == 2:
            for kp in fcurve.keyframe_points:
                if int(kp.co.x) in (19, 49):
                    kp.handle_left_type = 'VECTOR'
                    kp.handle_right_type = 'VECTOR'
                else:
                    kp.handle_left_type = 'AUTO_CLAMPED'
                    kp.handle_right_type = 'AUTO_CLAMPED'

# 5. Camera & Lighting
bpy.ops.object.camera_add(location=(5.5, -6.5, 3.2))
cam = bpy.context.object
cam.name = "BounceCamera"
scene.camera = cam
target = Vector((0.0, 0.0, 1.4))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = 42

bpy.ops.object.light_add(type='AREA', location=(3.0, -4.0, 6.5))
key = bpy.context.object
key.name = "KeyLight"
key.data.energy = 900
key.data.size = 4.0

bpy.ops.object.light_add(type='AREA', location=(-4.0, 2.0, 4.0))
fill = bpy.context.object
fill.name = "FillLight"
fill.data.energy = 320
fill.data.size = 4.5

# 6. Save .blend and render low-resolution clip
out_dir = Path(bpy.data.filepath).parent if bpy.data.filepath else Path.home()
blend_path = str(out_dir / "basic_3d_bounce.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)

scene.render.resolution_x = 640
scene.render.resolution_y = 480
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.filepath = str(out_dir / "basic_3d_bounce_clip.mp4")

scene.frame_set(1)
bpy.ops.render.render(animation=True)
print("Milestone 3 complete:", blend_path, scene.render.filepath)
