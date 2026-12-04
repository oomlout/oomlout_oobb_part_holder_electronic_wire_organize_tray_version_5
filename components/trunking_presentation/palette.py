"""Presentation colours for the printed components, expressed in sRGB."""

SWATCHES = {"teal": "#00B1B7", "black": "#222427", "yellow": "#FFCF16"}


def component_colour(kind, component):
    if component in ("screw_joiner", "link", "link_2"):
        return "yellow"
    if component == "base" and kind != "run":
        return "black"
    return "teal"


def blender_materials():
    import bpy

    materials = {}
    for name, hex_colour in SWATCHES.items():
        rgb = bytes.fromhex(hex_colour[1:])
        rgb = [value / 255 for value in rgb]
        linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
        material = bpy.data.materials.new(f"Satin {name} PLA")
        material.diffuse_color = (*linear, 1)
        material.use_nodes = True
        shader = material.node_tree.nodes["Principled BSDF"]
        shader.inputs["Base Color"].default_value = (*linear, 1)
        shader.inputs["Roughness"].default_value = 0.4
        materials[name] = material
    return materials
