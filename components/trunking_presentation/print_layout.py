"""Read trunking pieces in their published print coordinates."""

import trimesh


def export_display_pieces(source, directory, **kwargs):
    puzzle = kwargs.get("puzzle_joint", True)
    names = ["screw_joiner", "link", "base", "cap"] if puzzle else ["screw_joiner", "base", "cap"]
    if kwargs.get("paired_floor_sockets", False):
        names.insert(2, "link_2")
    if kwargs.get("integral_end_roof", False):
        names.remove("cap")
    meshes = trimesh.load_mesh(source).split(only_watertight=False, repair=False)
    meshes = sorted(meshes, key=lambda mesh: mesh.bounds[0, 0])
    paths = {}
    for name, mesh in zip(names, meshes, strict=True):
        path = directory / f"{name}.stl"
        mesh.export(path)
        paths[name] = str(path)
    return paths
