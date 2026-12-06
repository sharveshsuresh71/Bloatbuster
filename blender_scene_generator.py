# Bloat Buster: Chaos Protocol — optional Blender 3.x/4.x scene generator
# Run: blender -b --python blender_scene_generator.py
# Creates a stylized neon "Mega Popup" boss scene and saves bloat_buster_boss.blend.
import bpy, math
from mathutils import Vector
from math import sin, cos, pi

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE_NEXT' if hasattr(bpy.types,'EEVEE_NEXT') else 'BLENDER_EEVEE'
scene.render.resolution_x=960; scene.render.resolution_y=540; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.world.color=(0.008,0.012,0.04)
def mat(name,color,metal=0,rough=.35,emission=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1)
    p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
    if emission:
        p.inputs['Emission Color'].default_value=(*color,1); p.inputs['Emission Strength'].default_value=emission
    return m
neon=mat('Electric Cyan',(0.02,.65,1),.35,.2,4)
pink=mat('Popup Magenta',(1,.015,.28),.25,.22,3)
dark=mat('Obsidian UI',(.012,.025,.07),.7,.24,.05)
white=mat('Holo White',(.6,.85,1),.1,.2,1.2)
def cube(name,loc,scale,material,bevel=.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new('Soft machined edges','BEVEL'); mod.width=bevel; mod.segments=4
        o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
    return o
def torus(name,loc,major,minor,material):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,major_segments=64,minor_segments=12,location=loc)
    o=bpy.context.object;o.name=name;o.data.materials.append(material);return o
# floating holographic browser panel
panel=cube('Floating browser window',(0,0,0),(8,4.7,.22),dark,.22)
cube('Top navigation',(0,1.95,.14),(7.7,.55,.08),neon,.08)
for i in range(3):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.12,location=(-3.45+i*.35,1.95,.28))
    bpy.context.object.data.materials.append(pink if i==0 else neon)
for i in range(4):
    cube('Content line',(-1.3,1.05-i*.55,.18),(4.4-i*.45,.09,.06),white,.035)
# boss as a stacked rounded popup entity with glowing eyes
boss=cube('MEGA POPUP boss',(0,-.2,.9),(2.6,1.9,.55),pink,.32)
for x in (-.55,.55):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.19,location=(x,.05,1.22))
    bpy.context.object.data.materials.append(white)
torus('Boss energy halo',(0,-.2,1.1),1.75,.035,neon)
# debris cards
for i in range(9):
    a=2*pi*i/9; x=4.5*cos(a); y=2.5*sin(a)
    o=cube('Floating debris %02d'%i,(x,y,1.1+(.3 if i%2 else 0)),(.7,.48,.12),pink if i%2 else neon,.08)
    o.rotation_euler[2]=a*.25
# ground grid
for i in range(-10,11):
    cube('Grid X %02d'%i,(0,i*.55,-1.2),(12,.012,.012),neon,0)
    cube('Grid Y %02d'%i,(i*.6,0,-1.2),(.012,8,.012),neon,0)
# lighting
def area(name,loc,color,power,size,target):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object;l.name=name;l.data.energy=power;l.data.color=color;l.data.shape='DISK';l.data.size=size;l.rotation_euler=(Vector(target)-l.location).to_track_quat('-Z','Y').to_euler()
area('Cyan key',(2,3,7),(.05,.5,1),1100,6,(0,0,0))
area('Pink rim',(-4,-2,4),(1,.02,.22),1400,5,(0,0,0))
# camera
bpy.ops.object.camera_add(location=(9,-12,9)); cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,.2))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=48;scene.camera=cam
scene.render.image_settings.file_format='PNG';scene.render.filepath='bloat_buster_boss.png'
scene.view_settings.view_transform='AgX'
# animated boss bob + halo spin
for frame in (1,48,96):
    boss.location.z=.9+(.22 if frame==48 else 0);boss.keyframe_insert(data_path='location',frame=frame)
    for o in bpy.data.objects:
        if o.name=='Boss energy halo':
            o.rotation_euler[2]=(frame-1)*.035;o.keyframe_insert(data_path='rotation_euler',frame=frame)
scene.frame_start=1;scene.frame_end=96;scene.render.fps=24
bpy.ops.wm.save_as_mainfile(filepath='bloat_buster_boss.blend')
bpy.ops.render.render(write_still=True)
print('Created bloat_buster_boss.blend and bloat_buster_boss.png')
