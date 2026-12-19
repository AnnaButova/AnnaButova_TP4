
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
    QFileDialog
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
        super().__init__(title, parent=maya_main_window()) # make the window stay on top of screen

        self.mesh_options = mesh_options # stores mesh options
        self.build_ui_selector()

    def build_ui_selector(self):

        # Main layout
        layout = QHBoxLayout(self)

        # Mesh list
        self.mesh_list = QComboBox()

        for mesh_name, mesh_path in self.mesh_options:
            self.mesh_list.addItem(mesh_name, mesh_path)

       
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


# Main window
class LampCreator(QWidget):

    def __init__(self, top_meshes=None, middle_meshes=None, bottom_meshes=None):
        super().__init__(maya_main_window())

        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Lamp Generator")
        self.setFixedWidth(400)

        self.build_ui(top_meshes, middle_meshes, bottom_meshes)

    def build_ui(self, top_meshes=None, middle_meshes=None, bottom_meshes=None):

        # placeholder lists if no meshes are provided
        for mesh_name, mesh_path in (top_meshes or []):
            if not top_meshes:
                top_meshes = [("No top meshes found", None)]
            elif not middle_meshes:
                middle_meshes = [("No middle meshes found", None)]
            elif not bottom_meshes:
                bottom_meshes = [("No bottom meshes found", None)]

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

    def create_lamp(self):

        # Retrieve UI values
        top_mesh = self.top_mesh.get_mesh_path()
        middle_mesh = self.middle_mesh.get_mesh_path()
        bottom_mesh = self.bottom_mesh.get_mesh_path()

        top_scale = self.top_mesh.get_scale()
        middle_scale = self.middle_mesh.get_scale()
        bottom_scale = self.bottom_mesh.get_scale()

        randomize = self.randomize_checkbox.isChecked()

        # Check if FBX plugin is loaded
        if not cmds.pluginInfo("fbxmaya", query=True, loaded=True):
            cmds.loadPlugin("fbxmaya", quiet=True) # if plugin is not loaded, load it

        # Import selected meshes
        cmds.file(top_mesh, i=True, type="FBX")
        cmds.file(middle_mesh, i=True, type="FBX")
        cmds.file(bottom_mesh, i=True, type="FBX")

        if not top_mesh or not middle_mesh or not bottom_mesh:
            cmds.warning("Please select valid meshes for all parts of the lamp!")
            return