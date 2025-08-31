import os
from maya import mel
from maya import cmds

try:
    from PySide import QtGui
except ImportError:
    from PySide2 import QtGui

from functools import partial
from collections import OrderedDict

this_package = os.path.abspath(os.path.dirname(__file__))
shelf_path = partial(os.path.join, this_package)

buttons = OrderedDict({
    'OBB_BoundingBox': {
        'command': (
            "from maya import cmds\n"
			"from OBB.api import OBB\n"
			"cmds.selectMode(object=True)\n"
			"meshSel = cmds.ls(selection=1, fl=1)\n"
			"if len(meshSel) == 0:\n"
			"    cmds.confirmDialog(t='Nothing Selected', m='Please select any object to create its collision box.',button ='Ok', dismissString='Ok')\n"
			"    raise RuntimeError('Nothing selected!')\n"
			"def createCollision(self):\n"
			"    for i in range(len(meshSel)):\n"
			"        obbBoundBoxPnts = OBB.from_points(meshSel[i])\n"
			"        obbCube = cmds.polyCube(ch=False, name=meshSel[i] + '_collision')\n"
			"        cmds.xform(obbCube, matrix=obbBoundBoxPnts.matrix)\n"
			"    cmds.deleteUI( window , window=True)\n"
			"window = cmds.window( title='Collision Box Maker', iconName='Short Name', widthHeight=(300, 70) )\n"
			"cmds.columnLayout( adjustableColumn=True )\n"
			"cmds.button( label='Create Collison Box From Selected Object', command=createCollision )\n"
			"cmds.setParent( '..' )\n"
			"cmds.showWindow( window )"

        ),
        'sourceType': 'python',
        'style': 'iconOnly',
        'image': shelf_path('OBB_boundingBox.png'),
        'annotation': 'AOV Matte management',
        'enableCommandRepeat': False,
        'flat': True,
        'enableBackground': False,
    },
	    'OBB_BoundingBoxFaces': {
        'command': (
            "from maya import cmds\n"
			"from OBB.api import OBB\n"
			"cmds.selectMode(component=True)\n"
			"meshSel = cmds.ls(selection=1, fl=1)\n"
			"if len(meshSel) == 0:\n"
			"    cmds.confirmDialog(t='Nothing Selected', m='Please select any object to create its collision box.',button ='Ok', dismissString='Ok')\n"
			"    raise RuntimeError('Nothing selected!')\n"
			"def createCollisionFromComponent(self):\n"
			"    selFaceIds = []\n"
			"    for i in range(len(meshSel)):\n"
			"        temp = meshSel[i].split('.')[1]\n"
			"        selFaceIds.append(temp)\n"
			"    print (selFaceIds)\n"
			"    meshSelName = meshSel[0].split('.')[0]\n"
			"    cmds.selectMode(object=1)\n"
			"    cmds.select(meshSelName)\n"
			"    cmds.duplicate(n='tempDup')\n"
			"    cmds.select('tempDup')\n"
			"    faceToSel = []\n"
			"    for i in range(len(selFaceIds)):\n"
			"        temp = 'tempDup.' + selFaceIds[i]\n"
			"        faceToSel.append(temp)\n"
			"    cmds.select(faceToSel)\n"
			"    cmds.hilite(meshSel)\n"
			"    cmds.selectMode(component=1)\n"
			"    cmds.polyChipOff(faceToSel, ch=1, kft=1, dup=1, off=0)\n"
			"    cmds.polySeparate('tempDup', ch=0)\n"
			"    print(cmds.ls(os=1)[1])\n"
			"    cmds.select(cmds.ls(os=1)[1])\n"
			"    bboxMeshSrc = cmds.ls(selection=1)\n"
			"    obbBoundBoxPnts = OBB.from_points(bboxMeshSrc)\n"
			"    obbCube = cmds.polyCube(ch=False, name=meshSelName + '_collision')\n"
			"    cmds.xform(obbCube, matrix=obbBoundBoxPnts.matrix)\n"
			"    cmds.delete('tempDup')\n"
			"    cmds.deleteUI( window , window=True)\n"
			"window = cmds.window( title='Collision Box Maker', iconName='Short Name', widthHeight=(300, 70) )\n"
			"cmds.columnLayout( adjustableColumn=True )\n"
			"cmds.button( label='Create Collison Box From Selected Faces', command=createCollisionFromComponent )\n"
			"cmds.setParent( '..' )\n"
			"cmds.showWindow( window )"
        ),
        'sourceType': 'python',
        'style': 'iconOnly',
        'image': shelf_path('OBB_boundingBoxFaces.png'),
        'annotation': 'AOV Matte management',
        'enableCommandRepeat': False,
        'flat': True,
        'enableBackground': False,
    }
})


def create_shelf():
    """
    Create the CBM shelf

    Raises:
        None

    Returns:
        None
    """

    tab_layout = mel.eval('$pytmp=$gShelfTopLevel')
    shelf_exists = cmds.shelfLayout('CBM', exists=True)

    if shelf_exists:
        cmds.deleteUI('CBM', layout=True)

    shelf = cmds.shelfLayout('CBM', parent=tab_layout)

    for button, kwargs in buttons.items():

        img = QtGui.QImage(kwargs['image'])
        kwargs['width'] = img.width()
        kwargs['height'] = img.height()

        cmds.shelfButton(label=button, parent=shelf, **kwargs)

    # Fix object 0 error.
    shelves = cmds.shelfTabLayout(tab_layout, query=True, tabLabelIndex=True)

    for index, shelf in enumerate(shelves):
        cmds.optionVar(stringValue=("shelfName%d" % (index+1), str(shelf)))

create_shelf()
