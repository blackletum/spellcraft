import bpy

ROOM_PREFIX = "room_"

def _is_room_collection(collection: bpy.types.Collection | None) -> bool:
    return collection is not None and collection.name.startswith(ROOM_PREFIX)

class RoomFogProperties(bpy.types.PropertyGroup):
    near: bpy.props.FloatProperty(
        name="Near",
        description="Distance from the camera where fog starts",
        default=0.0,
        min=0.0,
        subtype="DISTANCE",
    )
    far: bpy.props.FloatProperty(
        name="Far",
        description="Distance from the camera where fog is fully opaque",
        default=0.0,
        min=0.0,
        subtype="DISTANCE",
    )
    color: bpy.props.FloatVectorProperty(
        name="Color",
        description="Fog color",
        subtype="COLOR",
        size=4,
        min=0.0,
        max=1.0,
        default=(1.0, 1.0, 1.0, 1.0),
    )

class COLLECTION_PT_spellcraft_room(bpy.types.Panel):
    bl_idname = "COLLECTION_PT_spellcraft_room"
    bl_label = "Room"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "collection"

    @classmethod
    def poll(cls, context):
        return _is_room_collection(context.collection)

    def draw(self, context):
        pass

class COLLECTION_PT_spellcraft_room_fog(bpy.types.Panel):
    bl_idname = "COLLECTION_PT_spellcraft_room_fog"
    bl_label = "Fog"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "collection"
    bl_parent_id = "COLLECTION_PT_spellcraft_room"
    bl_options = {"DEFAULT_CLOSED"}

    @classmethod
    def poll(cls, context):
        return _is_room_collection(context.collection)

    def draw(self, context):
        layout = self.layout
        layout.use_property_split = True
        layout.use_property_decorate = False

        room_fog = context.collection.room_fog
        layout.prop(room_fog, "near")
        layout.prop(room_fog, "far")
        layout.prop(room_fog, "color")

def register():
    bpy.utils.register_class(RoomFogProperties)
    bpy.types.Collection.room_fog = bpy.props.PointerProperty(type=RoomFogProperties)
    bpy.utils.register_class(COLLECTION_PT_spellcraft_room)
    bpy.utils.register_class(COLLECTION_PT_spellcraft_room_fog)

def unregister():
    bpy.utils.unregister_class(COLLECTION_PT_spellcraft_room_fog)
    bpy.utils.unregister_class(COLLECTION_PT_spellcraft_room)
    del bpy.types.Collection.room_fog
    bpy.utils.unregister_class(RoomFogProperties)
