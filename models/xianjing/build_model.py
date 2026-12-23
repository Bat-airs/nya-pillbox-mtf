# SPDX-License-Identifier: MIT
import bpy, math, json
from pathlib import Path
from mathutils import Vector

root = Path(__file__).parent
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
W, D, H = .090, .020, .0715
x, y = W/2, D/2
verts = [(-x,-y,0),(x,-y,0),(x,-y,H),(-x,-y,H),
         (-x,y,0),(x,y,0),(x,y,H),(-x,y,H)]
faces = [(0,1,2,3),(5,4,7,6),(1,5,6,2),(4,0,3,7),(3,2,6,7),(4,5,1,0)]
labels = ['front','back','right','left','top','bottom']
mesh = bpy.data.meshes.new('Carton_UV_Mesh')
mesh.from_pydata(verts, [], faces)
mesh.update()
box = bpy.data.objects.new('Xianjing_Carton', mesh)
scene.collection.objects.link(box)
box['dimensions_note'] = 'Estimated 90 x 71.5 x 20 mm. Proportions from scans; no measured scale supplied.'
box['face_mapping'] = 'Front identified by filename; back visually identified; top composition, bottom trace code, left product name, right retail barcode inferred from proportions.'
uv = mesh.uv_layers.new(name='Scanned_Face_UV')
for i, side in enumerate(labels):
    mat = bpy.data.materials.new('Paper_' + side)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = next((n for n in nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if bsdf is None:
        bsdf = nodes.new('ShaderNodeBsdfPrincipled')
        output = next((n for n in nodes if n.type == 'OUTPUT_MATERIAL'), None) or nodes.new('ShaderNodeOutputMaterial')
        mat.node_tree.links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])
    bsdf.inputs['Roughness'].default_value = .64
    tex = nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(root/'textures'/(side+'.png')))
    tex.image.pack()
    tex.image.filepath = "//textures/" + side + ".png"
    mat.node_tree.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    mesh.materials.append(mat)
    poly = mesh.polygons[i]
    poly.material_index = i
    for li, coord in zip(poly.loop_indices, [(0,0),(1,0),(1,1),(0,1)]):
        uv.data[li].uv = coord
bpy.context.view_layer.objects.active = box
box.select_set(True)
bev = box.modifiers.new('Soft paperboard edges', 'BEVEL')
bev.width = .00013
bev.segments = 3
bev.affect = 'EDGES'
bpy.ops.object.modifier_apply(modifier=bev.name)
normal = box.modifiers.new('Weighted corner normals', 'WEIGHTED_NORMAL')
normal.keep_sharp = True
bpy.ops.object.modifier_apply(modifier=normal.name)
bpy.ops.export_scene.gltf(filepath=str(root/'xianjing.glb'), export_format='GLB', use_selection=True, export_extras=True)

bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,-.00025))
ground = bpy.context.object
ground.name = 'Studio_Ground'
mat = bpy.data.materials.new('Warm gray studio')
mat.diffuse_color = (.19,.21,.24,1)
ground.data.materials.append(mat)
def aim(obj, point):
    obj.rotation_euler = (Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()
def area(name, loc, energy, size):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy = energy
    data.shape = 'DISK'
    data.size = size
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = loc
    aim(obj, (0,0,H/2))
area('Large softbox', (-.14,-.18,.24), 1.25, .18)
area('Fill', (.18,-.08,.12), .5, .14)
area('Rim', (.04,.14,.20), 1, .12)
camdata = bpy.data.cameras.new('Product camera')
cam = bpy.data.objects.new('Product camera', camdata)
scene.collection.objects.link(cam)
cam.location = (.145,-.235,.130)
aim(cam, (0,0,H*.51))
camdata.type = 'ORTHO'
camdata.ortho_scale = .142
camdata.clip_start = .001
scene.camera = cam
scene.render.engine = 'CYCLES'
scene.cycles.samples = 48
scene.cycles.use_denoising = True
scene.render.resolution_x = 1400
scene.render.resolution_y = 1400
scene.render.resolution_percentage = 100
scene.world.color = (.18,.18,.18)
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = str(root/'preview-front.png')
bpy.ops.object.select_all(action='DESELECT')
box.select_set(True)
bpy.context.view_layer.objects.active = box
for a in bpy.data.screens:
    for ar in a.areas:
        if ar.type == 'VIEW_3D':
            ar.spaces.active.region_3d.view_distance = .19
            ar.spaces.active.region_3d.view_location = (0,0,H/2)
            ar.spaces.active.clip_start = .001
            ar.spaces.active.shading.type = 'MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'xianjing.blend'))
bpy.ops.render.render(write_still=True)
cam.location = (-.145,.235,.130)
aim(cam, (0,0,H*.51))
scene.render.filepath = str(root/'preview-back.png')
bpy.ops.render.render(write_still=True)
print('BUILD_OK: blend + GLB + front/back previews')
