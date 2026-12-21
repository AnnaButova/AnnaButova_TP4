import random
from maya import cmds
print("LAMP_CODE MODULE LOADED - NEW VERSION2")
class LampCreator:
    def __init__(self, ui, top_meshes, middle_meshes, bottom_meshes):

        self.ui = ui

        self.top_meshes = top_meshes
        self.middle_meshes = middle_meshes
        self.bottom_meshes = bottom_meshes

        self.base_lamp = None
        self.original_base_scale = None

        # connect UI signals to functionality
        self.ui.generate_button.clicked.connect(self.test)
        self.ui.base_scale_slider.sliderReleased.connect(self.update_base_scale) # live update for lamp scale

    def test(self):
        print("GENERATE BUTTON CLICKED!")

    # import FBX and apply scale
    def import_and_scale(self, mesh_path, scale):

        print("Importing:", mesh_path) ###############

        # nodes from fbx imports
        imported_nodes = cmds.file(
            mesh_path,
            i=True,
            type="FBX",
            returnNewNodes=True
        )
        print("Imported nodes:", imported_nodes)
        # check for meshes in the fbx file
        for node in imported_nodes:

            print("Node:", node, "| Type:", cmds.nodeType(node)) #############

            if cmds.nodeType(node) == "transform":
                shapes = cmds.listRelatives(
                    node,
                    shapes=True,
                    type="mesh"
                )

                # SCALING
                if shapes:
                    current_scale = cmds.getAttr(node + ".scale")[0] # get current mesh scale

                    # make new scale for current mesh
                    new_scale = (
                        current_scale[0] * scale,
                        current_scale[1] * scale,
                        current_scale[2] * scale
                    )

                    # apply new scale
                    cmds.setAttr(
                        node + ".scale",
                        *new_scale,
                        type="double3"
                    )

                    return node
        print("No mesh transform found!") ################
        return None

    # position the meshes vertically
    def position_mesh(self, bottom_lamp, middle_lamp, top_lamp):

        # I use bounding boxes as I find it easier, it just takes the space a mesh 
        # occupies which makes them perfectly stack on top of each other

        # BOTTOM POSITION
        bottom_mesh_position = cmds.exactWorldBoundingBox(bottom_lamp)
        bottom_max_y = bottom_mesh_position[4]

        # MIDDLE POSITION
        middle_mesh_position = cmds.exactWorldBoundingBox(middle_lamp)
        middle_min_y = middle_mesh_position[1]

        # place middle mesh on top of bottom mesh
        middle_offset = bottom_max_y - middle_min_y
        cmds.move(0, middle_offset, 0, middle_lamp, relative=True)

        # re-calculate the middle mesh y position
        middle_mesh_position = cmds.exactWorldBoundingBox(middle_lamp)
        middle_max_y = middle_mesh_position[4]

        # TOP POSITION
        top_mesh_position = cmds.exactWorldBoundingBox(top_lamp)
        top_min_y = top_mesh_position[1]

        # place top mesh on top of middle mesh
        top_offset = middle_max_y - top_min_y
        cmds.move(0, top_offset, 0, top_lamp, relative=True)

    # scale the base lamp (for slider)
    def scale_base(self, multiplier):

        new_scale = [
            axis * multiplier
            for axis in self.original_base_scale
        ]

        # changes WHOLE lamp scale
        cmds.setAttr(
            self.base_lamp + ".scale",
            *new_scale,
            type="double3"
        )

    # update base scale from slider
    def update_base_scale(self):

        if not self.base_lamp:
            return

        value = self.ui.base_scale_slider.value()
        multiplier = value / 100

        cmds.undoInfo(openChunk=True) # undo commands (ctrl+Z)

        try:
            self.scale_base(multiplier)

        finally:
            cmds.undoInfo(closeChunk=True)

    # RANDOM SELECTION
    def randomize_meshes(self):

        random_top = random.choice(self.top_meshes)
        random_middle = random.choice(self.middle_meshes)
        random_bottom = random.choice(self.bottom_meshes)

        # change combobox text
        self.ui.top_mesh.mesh_list.setCurrentText(random_top[0])
        self.ui.middle_mesh.mesh_list.setCurrentText(random_middle[0])
        self.ui.bottom_mesh.mesh_list.setCurrentText(random_bottom[0])

    # LAMP CREATION
    def create_lamp(self):

        # random selection
        if self.ui.randomize_checkbox.isChecked():

            # error message if no meshes were selected 
            if not self.top_meshes or not self.middle_meshes or not self.bottom_meshes:
                cmds.warning("Not enough meshes available to randomize!")
                return

            self.randomize_meshes()

        # get selected mesh paths
        top_mesh = self.ui.top_mesh.get_mesh_path()
        middle_mesh = self.ui.middle_mesh.get_mesh_path()
        bottom_mesh = self.ui.bottom_mesh.get_mesh_path()

        # error message if no meshes were selected 
        if not top_mesh or not middle_mesh or not bottom_mesh:
            cmds.warning("Please select valid meshes for all parts!")
            return

        # get scale values
        top_scale = self.ui.top_mesh.get_scale()
        middle_scale = self.ui.middle_mesh.get_scale()
        bottom_scale = self.ui.bottom_mesh.get_scale()

        # load FBX plugin (if needed)
        if not cmds.pluginInfo("fbxmaya", query=True, loaded=True):
            cmds.loadPlugin("fbxmaya", quiet=True)

        # import meshes
        bottom_lamp = self.import_and_scale(bottom_mesh, bottom_scale)
        middle_lamp = self.import_and_scale(middle_mesh, middle_scale)
        top_lamp = self.import_and_scale(top_mesh, top_scale)

        if not bottom_lamp or not middle_lamp or not top_lamp:
            cmds.warning("Could not find all imported mesh objects!")
            return

        # position meshes
        self.position_mesh(bottom_lamp, middle_lamp, top_lamp)

        # parent meshes
        cmds.parent(middle_lamp, bottom_lamp)

        # parenting changes name of the path to the middle mesh, so we need to get the new path
        middle_lamp = cmds.listRelatives(
            bottom_lamp,
            children=True,
            type="transform",
            fullPath=True
        )[0]

        cmds.parent(top_lamp, middle_lamp)

        # store base lamp and its original scale
        self.base_lamp = bottom_lamp

        self.original_base_scale = cmds.getAttr(
            self.base_lamp + ".scale"
        )[0]

        # reset slider to 100%
        self.ui.base_scale_slider.setValue(100)
