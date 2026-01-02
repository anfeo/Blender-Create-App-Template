
import bpy
from bpy.types import (
    Operator,
)


import bpy
import os
from bpy.types import Operator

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
import webbrowser
def get_app_template_path(template_name):
    # Directory degli app template personalizzati
    return os.path.join(bpy.utils.user_resource('SCRIPTS'), "startup", "bl_app_templates_user", template_name)

class WM_OT_create_app_template(Operator):
    bl_idname = "wm.create_app_template"
    bl_label = "Create App Template from Current File"
    bl_description = "Create a new Application Template from the current .blend file"

    template_name: StringProperty(
        name="Template Name",
        description="Name of the new App Template",
        default="MyTemplate"
    )

    include_startup_py: BoolProperty(
        name="Add __init__.py",
        description="Include a  __init__ file for custom script execution",
        default=False
    )

    def execute(self, context):
        path = get_app_template_path(self.template_name)
        os.makedirs(path, exist_ok=True)

        # Salva lo startup.blend
        startup_blend_path = os.path.join(path, "startup.blend")
        bpy.ops.wm.save_as_mainfile(filepath=startup_blend_path, copy=True)



        # startup.py opzionale
        if self.include_startup_py:
            # __init__.py vuoto
            init_py = os.path.join(path, "__init__.py")
            if not os.path.exists(init_py):
                with open(init_py, "w") as f:
                    f.write("# Application Template init\n")
                    f.write("import bpy\n")
                    f.write("def register():\n")
                    f.write("    pass\n")
                    f.write("def unregister():\n")
                    f.write("    pass\n")


        self.report({'INFO'}, f"App Template '{self.template_name}' created at: {path}")
        webbrowser.open(path)
        return {'FINISHED'}

    def invoke(self, context, event):
        wm = context.window_manager
        return wm.invoke_props_dialog(self)




