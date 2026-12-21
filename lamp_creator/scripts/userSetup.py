from maya import cmds

def _init_lamp_creator():
    from lamp_creator import shelf
    shelf.create_shelf()

if not cmds.about(batch=True):
    cmds.evalDeferred(_init_lamp_creator)