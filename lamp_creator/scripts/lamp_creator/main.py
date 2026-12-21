import os
from . import ui
from .lamp_code import LampCreator


# find FBX files on Desktop
def find_lamp_meshes():

    desktop_folder = os.path.join(os.path.expanduser("~"), "Desktop") # find desktop folder on computer
    mesh_folder = os.path.join(desktop_folder, "meshes") # find meshes folder on desktop

    # error message if meshes folder is not found
    if not os.path.exists(mesh_folder):
        from maya import cmds
        cmds.confirmDialog(
            title="Missing Mesh Folder",
            message="The meshes folder could not be found on your Desktop.",
            button=["OK"]
        )
        return [], [], []

    # create lists to store the mesh files
    top_meshes = []
    middle_meshes = []
    bottom_meshes = []

    # search for FBX files in the mesh folder
    for file in os.listdir(mesh_folder):

        if file.lower().endswith(".fbx"): # only search for FBX files

            mesh_path = os.path.join(mesh_folder, file)

            # adds the file to the top_meshes list
            if file.lower().startswith("top"): 
                top_meshes.append((file, mesh_path))

            elif file.lower().startswith("middle"):
                middle_meshes.append((file, mesh_path))

            elif file.lower().startswith("bottom"):
                bottom_meshes.append((file, mesh_path))

    return top_meshes, middle_meshes, bottom_meshes

def show():

    # find meshes
    top_meshes, middle_meshes, bottom_meshes = find_lamp_meshes()

    # create UI
    lamp_creator_window = ui.LampCreatorUI(
        top_meshes,
        middle_meshes,
        bottom_meshes
    )

    # create controller and keep a reference to it
    lamp_creator_window.controller = LampCreator(
        lamp_creator_window,
        top_meshes,
        middle_meshes,
        bottom_meshes
    )

    # show UI
    lamp_creator_window.show()

    return lamp_creator_window
