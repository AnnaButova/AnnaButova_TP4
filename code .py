import ui
import os

# Get mesh folder path
def find_lamp_meshes():
    desktop_folder = os.path.join(os.path.expanduser("~"), "Desktop") # Get the path to the user's desktop
    mesh_folder = os.path.join(desktop_folder, "meshes") # finds the meshes folder on the desktop

    if not os.path.exists(mesh_folder):
        print("Meshes folder not found on desktop.")
        return [], [], []

    # create lists to store the mesh files
    global top_meshes, middle_meshes, bottom_meshes
    top_meshes = []
    middle_meshes = []
    bottom_meshes = []

    # search  for FBX files in the mesh folder
    for file in os.listdir(mesh_folder):
        if file.endswith(".fbx"): # searches only for FBX files

            # searches for files that start with "top"
            if file.lower().startswith("top"): 
                # adds the file to the top_meshes list
                top_meshes.append(file) 

            elif file.lower().startswith("middle"): 
                middle_meshes.append(file)

            elif file.lower().startswith("bottom"):
                bottom_meshes.append(file)

    return top_meshes, middle_meshes, bottom_meshes

# TEST ONLY (prints the imported mesh files to the console)
imported_mesh_folder = find_lamp_meshes()
print("Imported mesh files:", imported_mesh_folder)

# Create window
top_meshes, middle_meshes, bottom_meshes = find_lamp_meshes()
lamp_creator_window = ui.LampCreator(top_meshes, middle_meshes, bottom_meshes)
lamp_creator_window.show()
