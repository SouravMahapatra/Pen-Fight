# The classroom and its baked morning light.  -- ROOT RES SAMPLES [preview.png]
import os,time; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit.py')).read())
FL=-7.4; CE=25; X=30; ZF=-46; ZB=22; SUN=Vector((-1,.40,.33)).normalized()
cream=lin('EFE3C4'); teal=lin('4F9C93'); line=lin('8A3B2C'); wood=lin('9A5F33'); dwood=lin('6A3D20'); iron=lin('39454A'); green=lin('2F6B4F'); white=lin('F2EFE6'); stone=lin('A9A59A'); blue=lin('2C5F96')
WIN=[(10,12),(-7,12),(-24,12)]; WY=(2,17.5)   # window centres and widths along the left wall
b=B(0)   # kinds: 0 plaster 1 wood 2 metal 3 floor 4 cloth/paper 5 half-painted wall
b.box(-X-1,X+1,FL-1,FL,ZF-1,ZB+1,stone,3); b.box(-X-1,X+1,CE,CE+1,ZF-1,ZB+1,white,0)
b.box(-X-1,X+1,FL,CE,ZF-1,ZF,white,5); b.box(-X-1,X+1,FL,CE,ZB,ZB+1,white,5)
def wall(x0,x1,holes):
    zs=sorted(holes); z=ZF
    for c,w,y0,y1 in zs: b.box(x0,x1,FL,CE,z,c-w/2,white,5); b.box(x0,x1,FL,y0,c-w/2,c+w/2,white,5); b.box(x0,x1,y1,CE,c-w/2,c+w/2,white,5); z=c+w/2
    b.box(x0,x1,FL,CE,z,ZB,white,5)
wall(-X-1.6,-X,[(c,w,*WY) for c,w in WIN]); wall(X,X+1.6,[(-34,9.5,FL,13.5)])
for c,w in WIN:   # frame, iron bars, open shutters, sill
    z0,z1=c-w/2,c+w/2; y0,y1=WY
    for (a0,a1,d0,d1) in ((z0,z0+.5,y0,y1),(z1-.5,z1,y0,y1),(z0,z1,y0,y0+.5),(z0,z1,y1-.5,y1),(c-.3,c+.3,y0,y1),(z0,z1,12.2,12.7)): b.box(-X-.9,-X-.2,d0,d1,a0,a1,blue,1)
    for i in range(1,14):
        z=z0+w*i/14
        if abs(z-c)>.4: b.at(tr(-X-.55,0,z)); b.k=2; b.lathe([(.1,y0,iron),(.1,y1,iron)],8); b.at(Matrix())
    b.box(-X-.2,-X+.9,y0-.4,y0,z0-.5,z1+.5,white,0)
    for s in(-1,1): b.at(tr(-X-1.4,0,c+s*w/2)@rot(s*.5,'Y')); b.box(-5.4,0,y0,y1,-.15,.15,blue,1); b.at(Matrix())
# door
b.box(X+.3,X+.8,FL,13.5,-38.7,-29.3,lin('5C7C52'),1); [b.box(X-.1,X+.4,y,y+4.2,-33.6+d,-30.6+d,lin('4C6B44'),1) for y in(FL+1.2,FL+6.4,FL+11.6) for d in(0,-4)]
b.box(-X,X,FL,FL+1.3,ZF,ZF+.35,line,1); b.box(-X,-X+.35,FL,FL+1.3,ZF,ZB,line,1); b.box(X-.35,X,FL,FL+1.3,-29.3,ZB,line,1)
for z in(-34,-14,6): b.box(-X,X,CE-2.2,CE,z-1,z+1,cream,0)
# platform, board frame, chalk ledge
b.box(-24,24,FL,FL+1.6,ZF,ZF+10,lin('B8897A'),3); W,H,BY=17,5.8,8.6
for x0,x1,y0,y1 in((-W-.7,W+.7,BY+H,BY+H+.7),(-W-.7,W+.7,BY-H-.7,BY-H),(-W-.7,-W,BY-H,BY+H),(W,W+.7,BY-H,BY+H)): b.box(x0,x1,y0,y1,ZF,ZF+.6,wood,1)
b.box(-W-.7,W+.7,BY-H-.95,BY-H-.7,ZF,ZF+1.3,wood,1)
def desk(x,z,own=False):
    if not own:
        b.box(x-6,x+6,-.45,0,z-2.6,z+2.6,mix(wood,dwood,rnd.random()*.6),1); b.box(x-5.6,x+5.6,-2.4,-2.15,z-2.2,z+2,dwood,1); b.box(x-5.6,x+5.6,-2.4,-.45,z-2.4,z-2.2,wood,1)
        for s in(-1,1): b.box(x+s*5.3-.17,x+s*5.3+.17,FL,-.45,z-2.1,z-1.75,iron,2); b.box(x+s*5.3-.17,x+s*5.3+.17,FL,-.45,z+1.75,z+2.1,iron,2); b.box(x+s*5.3-.17,x+s*5.3+.17,FL,FL+.35,z-2.1,z+7.4,iron,2)
    b.box(x-6,x+6,-3.3,-2.9,z+4.9,z+7.6,mix(wood,dwood,rnd.random()*.6),1)
    for s in(-1,1): b.box(x+s*5.3-.17,x+s*5.3+.17,FL,-3.3,z+5.2,z+5.55,iron,2); b.box(x+s*5.3-.17,x+s*5.3+.17,FL,-3.3,z+7,z+7.35,iron,2)
ROWS=[(x,z) for z in(-12.6,-23,-33.4) for x in(-17,0,17)]+[(-17,0),(17,0)]
for p in ROWS: desk(*p)
desk(0,0,True)
# bags on the floor, books on desks, bottles
bagc=[lin(h) for h in('B2413B','2F5E8C','D08A2E','4B7F57','6A4C8A')]
def bag(x,y,z,c,a):
    b.at(tr(x,y,z)@rot(a,'Y')); b.k=4; b.ball((0,1.9,0),1.7,c,14,(1,1.15,.6)); b.ball((0,1.2,.8),1.1,mix(c,(0,0,0),.25),12,(1,.8,.5)); b.tube([(-.4,3.6,0),(-.3,4.1,0),(.3,4.1,0),(.4,3.6,0)],.09,iron,6); b.k=0; b.at(Matrix())
for i,(x,z) in enumerate(ROWS): bag(x+(-6.9 if i%2 else 6.9),FL,z+5.5,bagc[i%5],rnd.uniform(-.6,.6))
def books(x,y,z,n,a):
    b.at(tr(x,y,z)@rot(a,'Y')); h=0
    for i in range(n): t=rnd.uniform(.18,.4); c=rnd.choice(bagc+[lin('A87B4B')]*4); b.at(tr(x,y+h,z)@rot(a+rnd.uniform(-.2,.2),'Y')); b.box(-.95,.95,0,t,-1.25,1.25,c,4); b.box(-.88,.98,.03,t-.03,-1.2,1.2,white,4); h+=t
    b.at(Matrix())
for x,z in ROWS: books(x+rnd.choice((-3.9,3.9)),0,z+rnd.uniform(-.6,.6),rnd.randint(1,4),rnd.uniform(-.5,.5)); books(x+rnd.uniform(-1,1),0,z,1,rnd.uniform(-.4,.4))
# teacher's table with registers, cupboard, notice frame
TX,TZ=16.5,-37.5; b.box(TX-5.5,TX+5.5,2,2.5,TZ-2.6,TZ+2.6,wood,1); b.box(TX-5.1,TX+5.1,-4.5,2,TZ+2,TZ+2.3,dwood,1); [b.box(TX+s*5-.25,TX+s*5+.25,FL+1.6,2,TZ+q*2.2-.25,TZ+q*2.2+.25,dwood,1) for s in(-1,1) for q in(-1,1)]; books(TX-3.2,2.5,TZ,5,.2)
b.box(22,29.6,FL,13,14,21.5,lin('7B8F8A'),2); b.box(25.6,25.9,FL+1,12.4,13.9,14,iron,2); [b.box(25.8+s*.9-.1,25.8+s*.9+.1,2,3.4,13.7,14,iron,2) for s in(-1,1)]
b.box(X-.5,X,4,14.5,-20,-3,wood,1); b.box(X-.6,X-.5,4.5,14,-19.5,-3.5,lin('A86F43'),4)
b.box(-9,9,CE-3.4,CE-3.0,-24.5,-23.9,white,2)   # tube light
OUT=b.obj('room',smooth=False)
bpy.context.view_layer.objects.active=OUT; OUT.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-4); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=.7)
uv=OUT.data.uv_layers.new(name='UV'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.1,island_margin=.0015,area_weight=0); bpy.ops.uv.pack_islands(margin=.0015,rotate=False); bpy.ops.object.mode_set(mode='OBJECT')
# paint two-tone walls for the bounce light (the game's shader does the same)
import bmesh
mw=mat('plain'); T=mw.node_tree; P=next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED'); va=next(q for q in T.nodes if q.type=='VERTEX_COLOR'); g=T.nodes.new('ShaderNodeNewGeometry'); sx=T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Position'],sx.inputs[0]); lt=T.nodes.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=3.4; T.links.new(sx.outputs[2],lt.inputs[0]); k5=T.nodes.new('ShaderNodeMath'); k5.operation='GREATER_THAN'; k5.inputs[1].default_value=.45; T.links.new(va.outputs[1],k5.inputs[0])
m1=T.nodes.new('ShaderNodeMix'); m1.data_type='RGBA'; m1.inputs[6].default_value=(*cream,1); m1.inputs[7].default_value=(*teal,1); T.links.new(lt.outputs[0],m1.inputs[0]); m2=T.nodes.new('ShaderNodeMix'); m2.data_type='RGBA'; T.links.new(k5.outputs[0],m2.inputs[0]); T.links.new(va.outputs[0],m2.inputs[6]); T.links.new(m1.outputs[2],m2.inputs[7]); T.links.new(m2.outputs[2],P.inputs['Base Color'])
# stand-ins that only cast shadow: the player's desk, students, board
h=B(); h.box(-6,6,-.45,0,-3.1,3.1,wood); h.box(-W,W,BY-H,BY+H,ZF,ZF+.3,lin('24463A'))
for x,z in [(0,-6.4)]+[(x+d,z+6.2) for x,z in ROWS[:9]+ROWS[9:] for d in(-2.9,2.9) if not(x==0 and z==-12.6)]:
    if (x,z)!=(0,-6.4) and rnd.random()<.45: continue
    h.ball((x,.4,z),1.9,wood,10,(1,1.9,.8)); h.ball((x,5,z),2,dwood,10)
hid=h.obj('hid')
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); S.collection.objects.link(sun); sun.data.energy=9; sun.data.angle=.012; sun.data.color=(1,.80,.55); sun.rotation_euler=(C.to_3x3()@SUN).to_track_quat('Z','Y').to_euler()
for c,w in WIN:
    l=bpy.data.lights.new('w','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=WY[1]-WY[0]; l.energy=9500; l.color=(.78,.88,1); o=bpy.data.objects.new('w',l); S.collection.objects.link(o); o.matrix_world=C@(tr(-X-6,(WY[0]+WY[1])/2,c)@rot(-pi/2,'Y'))
l=bpy.data.lights.new('d','AREA'); l.shape='RECTANGLE'; l.size=9; l.size_y=18; l.energy=0; W0=bpy.data.worlds.new('w'); S.world=W0; W0.use_nodes=True; bg=W0.node_tree.nodes.get('Background') or W0.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.6,.75,1,1); bg.inputs[1].default_value=.35
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type=='METAL') for d in pr.devices]; S.cycles.device='GPU'; S.cycles.max_bounces=8; S.cycles.diffuse_bounces=6
# soft all-round fill so that corners never go black
fill=bpy.data.lights.new('f','AREA'); fill.size=50; fill.energy=5200; fill.color=(1,.93,.82); fo=bpy.data.objects.new('f',fill); S.collection.objects.link(fo); fo.matrix_world=C@(tr(0,CE-3.6,-12)@rot(-pi/2,'X')); fo.visible_camera=False
T0=time.time(); RES,SP=int(A[1]),int(A[2])
if len(A)>3:
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.lens_unit='FOV'; cam.data.angle=1.15; e=Vector((0,9.2,16)); q=(C.to_3x3()@(Vector((0,3.4,-10))-e)).to_track_quat('-Z','Y'); cam.matrix_world=Matrix.Translation(C@e)@q.to_matrix().to_4x4(); S.render.resolution_x,S.render.resolution_y=960,640; S.cycles.samples=SP; S.cycles.use_denoising=True; S.view_settings.view_transform='AgX'; S.render.filepath=A[3]; bpy.ops.render.render(write_still=True); print('PREVIEW',round(time.time()-T0)); sys.exit()
im=bpy.data.images.new('lm',RES,RES,float_buffer=True,is_data=True); n=T.nodes.new('ShaderNodeTexImage'); n.image=im; T.nodes.active=n; S.render.bake.margin=6; S.cycles.samples=SP
bpy.ops.object.select_all(action='DESELECT'); OUT.select_set(True); bpy.context.view_layer.objects.active=OUT; S.render.bake.use_pass_direct=True; S.render.bake.use_pass_indirect=True; S.render.bake.use_pass_color=False
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'}); print('light',round(time.time()-T0),flush=True)
px=np.empty(RES*RES*4,np.float32); im.pixels.foreach_get(px); px=px.reshape(RES,RES,4)[...,:3]
# gentle denoise that keeps the sun edges: average with neighbours only where they are close
for _ in range(3):
    acc=px.copy(); wt=np.ones(px.shape[:2]+(1,),np.float32)
    for d in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)): q=np.roll(px,d,(0,1)); w=np.exp(-((q-px)**2).sum(-1,keepdims=True)/(.004+.06*(px**2).sum(-1,keepdims=True))); acc+=q*w; wt+=w
    px=acc/wt
print('MAX',float(np.percentile(px,99.8)),float(np.median(px))); K=5.0; e=np.clip(px/K,0,1); e=np.where(e<=.0031308,e*12.92,1.055*e**(1/2.4)-.055)
j=bpy.data.images.new('o',RES,RES,is_data=True); q=np.ones((RES,RES,4),np.float32); q[...,:3]=e; j.pixels.foreach_set(q.ravel()); j.file_format='WEBP'; S.render.image_settings.file_format='WEBP'; S.render.image_settings.color_mode='RGB'; j.filepath_raw=f'{ROOT}/assets/room-light.webp'; j.save(quality=92)
OUT.data.materials.clear(); export('room',[OUT],export_materials='NONE'); print('BAKED',round(time.time()-T0))
