import random
from maya import cmds
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QWidget,
    QLabel,
    QGroupBox,
    QVBoxLayout,
    QHBoxLayout,
    QDoubleSpinBox,
    QCheckBox,
    QPushButton,
    QSlider,
    QFileDialog # if I later decide to add file selection dialog for meshes
)

import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance


# Get Maya main window
def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)


# Reusable mesh selector
class MeshSelector(QGroupBox):

    def __init__(self, title, mesh_options, parent=None):
        super().__init__(title, parent) # make the window stay on top of screen

        self.mesh_options = mesh_options # stores mesh options
        self.build_ui_selector()

    def build_ui_selector(self):

        # Main layout
        layout = QHBoxLayout(self)

        # Mesh list
        self.mesh_list = QComboBox()

        if self.mesh_options:
            for mesh_name, mesh_path in self.mesh_options:
                self.mesh_list.addItem(mesh_name, mesh_path)
        else:
            self.mesh_list.addItem("No meshes found")
            self.mesh_list.setEnabled(False)

       
        # Scale controls
        scale_layout = QVBoxLayout()

        scale_label = QLabel("Scale")

        self.scale_spinbox = QDoubleSpinBox()
        self.scale_spinbox.setRange(0.01, 100.0)
        self.scale_spinbox.setValue(1.0)
        self.scale_spinbox.setSingleStep(0.1)

        scale_layout.addWidget(scale_label)
        scale_layout.addWidget(self.scale_spinbox)

        # Add widgets to main layout
        layout.addWidget(self.mesh_list, 2)
        layout.addLayout(scale_layout, 1)

    # GETTERS--------------------------------
    # Get selected mesh
    def get_mesh(self):
        return self.mesh_list.currentText()

    # Get selected mesh path
    def get_mesh_path(self):
        return self.mesh_list.currentData()
    
    # Get scale value
    def get_scale(self):
        return self.scale_spinbox.value()
    # ---------------------------------------

# Main window
class LampCreator(QWidget):

    def __init__(self, top_meshes=None, middle_meshes=None, bottom_meshes=None):
        super().__init__(maya_main_window())

        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Lamp Generator")
        self.setFixedWidth(400)

        self.top_meshes = top_meshes or []
        self.middle_meshes = middle_meshes or []
        self.bottom_meshes = bottom_meshes or []

        self.build_ui(top_meshes, middle_meshes, bottom_meshes)

    def build_ui(self, top_meshes=None, middle_meshes=None, bottom_meshes=None):

        # Main layout
        main_layout = QVBoxLayout(self)

        # TOP MESH 
        self.top_mesh = MeshSelector("Top Mesh", top_meshes)

        # MIDDLE MESH
        self.middle_mesh = MeshSelector("Middle Mesh", middle_meshes)

        # BOTTOM MESH
        self.bottom_mesh = MeshSelector("Bottom Mesh", bottom_meshes)


        main_layout.addWidget(self.top_mesh)
        main_layout.addWidget(self.middle_mesh)
        main_layout.addWidget(self.bottom_mesh)

        # Randomize checkbox
        self.randomize_checkbox = QCheckBox("Randomize")
        self.randomize_checkbox.setChecked(False)
        #self.randomize_checkbox.stateChanged.connect(self.randomize_meshes)

        main_layout.addWidget(self.randomize_checkbox)

        # Generate button
        self.generate_button = QPushButton("Generate Lamp")
        self.generate_button.setFixedWidth(200)
        self.generate_button.clicked.connect(self.create_lamp)

        # Center button
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.generate_button)
        button_layout.addStretch()
        main_layout.addLayout(button_layout)

        # lamp scale slider
        self.base_scale_slider = QSlider(Qt.Orientation.Horizontal)
        self.base_scale_slider.setMinimum(50)
        self.base_scale_slider.setMaximum(200)
        self.base_scale_slider.setValue(100)
        main_layout.addWidget(QLabel("Base Scale"))
        main_layout.addWidget(self.base_scale_slider)

        # scale the base lamp
        self.base_scale_slider.sliderReleased.connect(self.update_base_scale)

    def import_and_scale(self, mesh_path, scale):

        # import FBX and get newly created nodes
        imported_nodes = cmds.file(
            mesh_path,
            i=True,
            type="FBX",
            returnNewNodes=True)

        print("UNDO NAME:", cmds.undoInfo(query=True, undoName=True))

        # find imported mesh transforms
        for node in imported_nodes:

            if cmds.nodeType(node) == "transform":

                shapes = cmds.listRelatives(node, shapes=True, type="mesh")

                if shapes:
                    
                    current_scale = cmds.getAttr(node + ".scale")[0] # get current scale of the mesh

                    # scale the mesh based on the user-defined scale
                    new_scale = (
                        current_scale[0] * scale,
                        current_scale[1] * scale,
                        current_scale[2] * scale
                    )
                    cmds.setAttr(node + ".scale", * new_scale, type="double3") # set the new scale of the mesh
        
                    return node  # return the node for further processing

    def position_mesh(self, bottom_lamp, middle_lamp, top_lamp):
        # bottom mesh position
        bottom_mesh_position = cmds.exactWorldBoundingBox(bottom_lamp)
        bottom_max_y = bottom_mesh_position[4]

        # middle mesh position
        middle_mesh_position = cmds.exactWorldBoundingBox(middle_lamp)
        middle_min_y = middle_mesh_position[1]

        # position middle mesh
        middle_offset = bottom_max_y - middle_min_y
        cmds.move(0, middle_offset, 0, middle_lamp, relative=True)

        # get updated middle mesh position
        middle_mesh_position = cmds.exactWorldBoundingBox(middle_lamp)
        middle_max_y = middle_mesh_position[4]

        # top mesh position
        top_mesh_position = cmds.exactWorldBoundingBox(top_lamp)
        top_min_y = top_mesh_position[1]

        # position top mesh
        top_offset = middle_max_y - top_min_y
        cmds.move(0, top_offset, 0, top_lamp, relative=True)

    # scale the base lamp
    def scale_base(self, multiplier):

        new_scale = [
            axis * multiplier
            for axis in self.original_base_scale
        ]

        cmds.setAttr(
            self.base_lamp + ".scale",
            *new_scale,
            type="double3"
        )

    # update base scale based on slider value
    def update_base_scale(self):
        value = self.base_scale_slider.value()
        multiplier = value / 100

        cmds.undoInfo(openChunk=True)
        try:
            self.scale_base(multiplier)
        finally:
            cmds.undoInfo(closeChunk=True)

    # select random meshes from the lists and update the dropdowns
    def randomize_meshes(self):

        random_top = random.choice(self.top_meshes)
        random_middle = random.choice(self.middle_meshes)
        random_bottom = random.choice(self.bottom_meshes)

        # Update dropdowns
        self.top_mesh.mesh_list.setCurrentText(random_top[0])
        self.middle_mesh.mesh_list.setCurrentText(random_middle[0])
        self.bottom_mesh.mesh_list.setCurrentText(random_bottom[0])

    # create lamp
    def create_lamp(self):

        if self.randomize_checkbox.isChecked():
            if not self.top_mesh or not self.middle_mesh or not self.bottom_mesh:
                cmds.warning("Please select valid meshes for all parts of the lamp!")
                return
            
            self.randomize_meshes()

        # retrieve UI values
        top_mesh = self.top_mesh.get_mesh_path()
        middle_mesh = self.middle_mesh.get_mesh_path()
        bottom_mesh = self.bottom_mesh.get_mesh_path()

        # error message if any mesh is not selected

        # retrieve scale values
        top_scale = self.top_mesh.get_scale()
        middle_scale = self.middle_mesh.get_scale()
        bottom_scale = self.bottom_mesh.get_scale()

        randomize = self.randomize_checkbox.isChecked()

        # check if FBX plugin is loaded
        if not cmds.pluginInfo("fbxmaya", query=True, loaded=True):
            cmds.loadPlugin("fbxmaya", quiet=True) # if plugin is not loaded, load it

        # import selected meshes
        bottom_lamp = self.import_and_scale(bottom_mesh, bottom_scale)
        middle_lamp = self.import_and_scale(middle_mesh, middle_scale)
        top_lamp = self.import_and_scale(top_mesh, top_scale)

        # position the meshes
        self.position_mesh(bottom_lamp, middle_lamp, top_lamp)

        # parenting the meshes to create a single lamp hierarchy
        cmds.parent(middle_lamp, bottom_lamp)

        # parenting changes name of the path to the middle mesh, so we need to get the new path
        middle_lamp = cmds.listRelatives(bottom_lamp, children=True, type="transform", fullPath=True)[0]
        cmds.parent(top_lamp, middle_lamp)

        # lamp scaling
        self.base_lamp = bottom_lamp

        self.original_base_scale = cmds.getAttr(
            self.base_lamp + ".scale"
        )[0]

