from maya import cmds
from maya import mel


def create_shelf():
    shelf_name = "LampCreator"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exists=True):
        buttons = cmds.shelfLayout(shelf_name,
                                   query=True,
                                   childArray=True
                                   ) or []
        for button in buttons:
            cmds.deleteUI(button)
    else:
        cmds.shelfLayout(shelf_name,
                         parent=top_shelf
                        )

    cmds.shelfButton(
        parent=shelf_name,
        label="Lamp Creator",
        annotation="Ouvrir Lamp Creator",
        image1="lamp_creator.png",
        imageOverlayLabel="Lamp Creator",
        command="import lamp_creator.main; lamp_creator.main.show()",
        sourceType="python",
    )

create_shelf()