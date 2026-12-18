from maya import cmds
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDoubleSpinBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QLabel,
    QGroupBox,
    QHBoxLayout,
    QComboBox
    )
import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance

# makes window always stay on top
def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)

class LampCreator(QWidget):
    def __init__(self):
        super().__init__(maya_main_window())
        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Lamp Creator")
        self.setFixedWidth(400) # width of the window
        self.build_ui()

    def build_ui(self):
        # Create a vertical layout for the main window
        main_layout = QVBoxLayout(self)

        # Create a group box for the lamp parameters
        lamp_group_box = QGroupBox("Lamp Parameters")
        lamp_layout = QVBoxLayout(lamp_group_box)

        # Create a spin box for the number of lamps
        self.lamp_top_mesh = QComboBox()
        self.lamp_top_mesh.addItems(["Sphere", "Cube", "Cylinder"])


        # Create a button to create lamps
        create_button = QPushButton("Create Lamp")
        create_button.clicked.connect(self.create_lamp)

        # Add the group box and button to the main layout
        main_layout.addWidget(lamp_group_box)
        main_layout.addWidget(create_button)

    def create_lamp(self):
        print("creating lamp")
        # write lamp creation logic here

    window = LampCreator()
    window.show()