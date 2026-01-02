bl_info = {
    "name": "App Template Util",
    "author": "Alfonso Annarumma",
    "version": (0, 1),
    "blender": (4, 5, 0),
    "location": "Top Bar (blender icon) > Create App Template from current file",
    "description": "Create a custom App template (startup file) from current file",
    "category": "Interface",
}
import importlib

if "bpy" in locals():
    importlib.reload(operator)

else:
    from . import (operator)
import bpy
from bpy.types import (
    Operator,
)
from bpy.props import (
    StringProperty,
    BoolProperty,
    FloatProperty,
    FloatVectorProperty,
    IntProperty,
    CollectionProperty,
    BoolVectorProperty,
    PointerProperty,
    EnumProperty,

)

classes = (
    operator.WM_OT_create_app_template,
)
def app_template_menu_func(self, context):

    self.layout.operator(operator.WM_OT_create_app_template.bl_idname)

def deselect_all_update(self, context):
    for mat in bpy.data.materials:
        if mat.name != self.name:
            mat.ps_selected = False
def register():
    from bpy.utils import register_class
    for cls in classes:
        register_class(cls)


    bpy.types.TOPBAR_MT_blender.append(app_template_menu_func)

def unregister():
    from bpy.utils import unregister_class

    for cls in reversed(classes):
        unregister_class(cls)

    bpy.types.TOPBAR_MT_blender.remove(app_template_menu_func)

if __name__ == "__main__":
    register()

