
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
    # get selected mesh
    def get_mesh(self):
        return self.mesh_list.currentText()

    # get selected mesh path
    def get_mesh_path(self):
        return self.mesh_list.currentData()
    
    # get scale value
    def get_scale(self):
        return self.scale_spinbox.value()
    # ---------------------------------------

# Main UI
class LampCreatorUI(QWidget):

    def __init__(self, top_meshes=None, middle_meshes=None, bottom_meshes=None):
        super().__init__(maya_main_window()) # window always on top

        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Lamp Generator")
        self.setFixedWidth(400)


        self.build_ui(top_meshes, middle_meshes, bottom_meshes)

    def build_ui(self, top_meshes=None, middle_meshes=None, bottom_meshes=None):

        # main layout
        main_layout = QVBoxLayout(self)

        # MESH SELECTORS----------------------------------------------------
        # TOP MESHES
        self.top_mesh = MeshSelector("Top Mesh", top_meshes or [])

        # MIDDLE MESHES
        self.middle_mesh = MeshSelector("Middle Mesh", middle_meshes or [])

        # BOTTOM MESHES
        self.bottom_mesh = MeshSelector("Bottom Mesh", bottom_meshes or [])

        main_layout.addWidget(self.top_mesh)
        main_layout.addWidget(self.middle_mesh)
        main_layout.addWidget(self.bottom_mesh)
        # ------------------------------------------------------------------


        # randomize checkbox
        self.randomize_checkbox = QCheckBox("Randomize")
        self.randomize_checkbox.setChecked(False)

        main_layout.addWidget(self.randomize_checkbox)

        # Generate button
        self.generate_button = QPushButton("Generate Lamp")
        self.generate_button.setFixedWidth(200)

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
