import maya.cmds as cmds
import json


json_input = "/tmp/bone_transforms.json"

def create_joints_from_json(json_path):
    with open(json_path, "r") as f:
        data = json.load(f)

    bones = data.get("bones", [])
    if not bones:
        print("No bones found in JSON file.")
        return

    created_joints = []

    for bone in bones:
        name  = bone["name"]
        loc   = bone["location"]
        rot   = bone["rotation"]
        scale = bone["scale"]

        cmds.select(clear=True)

        new_joint = cmds.joint(
            name=name,
            position=(
            loc["x"],
            loc["y"],
            loc["z"]),
            orientation=(
            rot["x"],
            rot["y"],
            rot["z"]),
            scaleCompensate=False,
            scale=(
            scale["x"],
            scale["y"],
            scale["z"])
        )

        created_joints.append(new_joint)
        cmds.setAttr(f"{new_joint}.displayLocalAxis", True)
        print(f"Created joint: {new_joint}")
        

create_joints_from_json(json_input)