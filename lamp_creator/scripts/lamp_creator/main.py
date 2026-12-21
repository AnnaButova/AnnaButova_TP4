import lamp_creator.scripts.lamp_creator.ui as ui
import code

# create and show the UI window
lamp_creator_window = ui.LampCreator(code.top_meshes, code.middle_meshes, code.bottom_meshes)
lamp_creator_window.show()
