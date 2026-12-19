import ui
import os
import importlib

importlib.reload(ui)

# Get mesh folder path
def find_lamp_meshes():
    desktop_folder = os.path.join(os.path.expanduser("~"), "Desktop") # Get the path to the user's desktop
    mesh_folder = os.path.join(desktop_folder, "meshes") # finds the meshes folder on the desktop


    if not os.path.exists(mesh_folder):
        print("Meshes folder not found on desktop.") # MAKE THIS A POP-UP MESSAGE
        return [], [], []

    # create lists to store the mesh files
    top_meshes = []
    middle_meshes = []
    bottom_meshes = []

    # search  for FBX files in the mesh folder
    for file in os.listdir(mesh_folder):
        if file.lower().endswith(".fbx"): # searches only for FBX files

            mesh_path = os.path.join(mesh_folder, file) # creates the full path to the mesh file

            # searches for files that start with "top"
            if file.lower().startswith("top"): 
                # adds the file to the top_meshes list
                top_meshes.append((file, mesh_path)) 

            elif file.lower().startswith("middle"): 
                middle_meshes.append((file, mesh_path))

            elif file.lower().startswith("bottom"):
                bottom_meshes.append((file, mesh_path))

    return top_meshes, middle_meshes, bottom_meshes

# find FBX files
top_meshes, middle_meshes, bottom_meshes = find_lamp_meshes()

#TEST PRINT
print("Top Meshes:", top_meshes)
print("Middle Meshes:", middle_meshes)
print("Bottom Meshes:", bottom_meshes)

# create and show the UI window
lamp_creator_window = ui.LampCreator(top_meshes, middle_meshes, bottom_meshes)
lamp_creator_window.show()
