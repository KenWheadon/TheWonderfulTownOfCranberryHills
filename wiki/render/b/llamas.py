import animals, bpy
z=0
for i in range(3):
    o=animals.animal('llama'); bpy.context.view_layer.update()
    h=max((o.matrix_world@__import__('mathutils').Vector(c)).z for c in o.bound_box)
    o.location.z+=z; o.rotation_euler.z+=(-.25,.3,-.1)[i]; z+=h*.62
