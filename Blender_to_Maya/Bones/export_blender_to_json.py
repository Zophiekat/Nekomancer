import bpy
import math
import mathutils
import json


json_output = "/tmp/bone_transforms.json"

# remaps Blender +Z up, -Y front, to Maya +Y up, +Z front.
remapped_matrix = mathutils.Matrix([
    [1,  0,  0,  0],
    [0,  0,  1,  0],
    [0, -1,  0,  0],
    [0,  0,  0,  1]
])

armature_pose_bones = bpy.data.objects["Armature"].pose.bones

bones = []

for item in armature_pose_bones:

    bone_matrix = remapped_matrix @ item.matrix

    location = mathutils.Matrix.to_translation(bone_matrix)
    rotation_radians = mathutils.Matrix.to_euler(bone_matrix)
    scale = mathutils.Matrix.to_scale(bone_matrix)

    bones.append({
        "name": item.name,
        "location": {
            "x": round(location.x, 5),
            "y": round(location.y, 5),
            "z": round(location.z, 5)
        },
        "rotation": {
            "x": round(math.degrees(rotation_radians.x), 5),
            "y": round(math.degrees(rotation_radians.y), 5),
            "z": round(math.degrees(rotation_radians.z), 5)
        },
        "scale": {
            "x": round(scale.x, 5),
            "y": round(scale.y, 5),
            "z": round(scale.z, 5)
        }
    })

with open(json_output, "w") as f:
    json.dump({"bones": bones}, f, indent=4)

def cute_print(r, g, b, text, reset=True, bg=None):
    ri, gi, bi = int(r * 255), int(g * 255), int(b * 255)
    fg = f'\x1b[38;2;{ri};{gi};{bi}m'
    background = f'\x1b[48;2;{int(bg[0]*255)};{int(bg[1]*255)};{int(bg[2]*255)}m' if bg else ''
    suffix = '\x1b[0m' if reset else ''
    print(f'{background}{fg}{text}{suffix}')

cute_print(0.9, 0.8, 1.0, f"Nekomancer: Wrote JSON file to {json_output}", bg=(0.2, 0.18, 0.25))