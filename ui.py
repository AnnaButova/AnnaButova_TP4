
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
        self.mesh_list.addItems(self.mesh_options)

       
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

        # IMPORT MESHES
        '''self.import_button = QPushButton("Import Meshes")
        self.import_button.setFixedWidth(200)
        self.import_button.clicked.connect(self.import_mesh_files)

        layout.addWidget(self.import_button, 1)
        
        # Get mesh files
    def import_mesh_files(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Select FBX Folder")

        if not folder_path:
            return

        print("selected folder:", folder_path)'''

    # Get selected mesh
    def get_mesh(self):
        return self.mesh_list.currentText()

    # Get scale value
    def get_scale(self):
        return self.scale_spinbox.value()


# Main window
class LampCreator(QWidget):

    def __init__(self):
        super().__init__(maya_main_window())

        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Lamp Generator")
        self.setFixedWidth(400)

        self.build_ui()

    def build_ui(self):

        # Main layout
        main_layout = QVBoxLayout(self)

        # TOP MESH 
        self.top_mesh = MeshSelector("Top Mesh", ["Top Mesh 1", "Top Mesh 2", "Top Mesh 3"])

        # MIDDLE MESH
        self.middle_mesh = MeshSelector("Middle Mesh", ["Middle Mesh 1", "Middle Mesh 2", "Middle Mesh 3"])

        # BOTTOM MESH
        self.bottom_mesh = MeshSelector("Bottom Mesh", ["Bottom Mesh 1", "Bottom Mesh 2", "Bottom Mesh 3"])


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
        top_mesh = self.top_mesh.get_mesh()
        middle_mesh = self.middle_mesh.get_mesh()
        bottom_mesh = self.bottom_mesh.get_mesh()

        top_scale = self.top_mesh.get_scale()
        middle_scale = self.middle_mesh.get_scale()
        bottom_scale = self.bottom_mesh.get_scale()

        randomize = self.randomize_checkbox.isChecked()


# Create window
lamp_creator_window = LampCreator()
lamp_creator_window.show()
