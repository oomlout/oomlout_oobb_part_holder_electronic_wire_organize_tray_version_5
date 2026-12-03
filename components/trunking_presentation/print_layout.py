"""Read the four- or three-piece production layout in its published coordinates."""

import trimesh


def export_display_pieces(source, directory, **kwargs):
    puzzle = kwargs.get("puzzle_joint", True)
    names = ["screw_joiner", "link", "base", "cap"] if puzzle else ["screw_joiner", "base", "cap"]
    meshes = trimesh.load_mesh(source).split(only_watertight=False, repair=False)
    meshes = sorted(meshes, key=lambda mesh: mesh.bounds[0, 0])
    paths = {}
    for name, mesh in zip(names, meshes, strict=True):
        path = directory / f"{name}.stl"
        mesh.export(path)
        paths[name] = str(path)
    return paths
