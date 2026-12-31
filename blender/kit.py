# Shared modelling helpers. Everything is written in game axes: x right, y up, z towards the player. 1 unit = 10 cm.
import bpy, math, sys, random
import numpy as np
from mathutils import Matrix, Vector
A=sys.argv[sys.argv.index('--')+1:]; ROOT=A[0]; pi=math.pi; rnd=random.Random(5)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; MATS={}
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
mix=lambda a,b,t: tuple(x+(y-x)*max(0,min(1,t)) for x,y in zip(a,b))
def lin(h): return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in (0,2,4)))
def mat(n):
    if n in MATS: return MATS[n]
    k=bpy.data.materials.new(n); k.use_nodes=True; T=k.node_tree; P=next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED'); P.inputs['Roughness'].default_value=.6
    a=T.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; T.links.new(a.outputs[0],P.inputs['Base Color']); MATS[n]=k; return k
def tr(x=0,y=0,z=0): return Matrix.Translation((x,y,z))
def rot(a,ax): return Matrix.Rotation(a,4,ax)
def sc(x,y=None,z=None): return Matrix.Diagonal((x,x if y is None else y,x if z is None else z,1))
class B:
    def __init__(s,k=0): s.v=[];s.f=[];s.c=[];s.m=[];s.T=Matrix();s.mats=[];s.mi=0;s.k=k
    def use(s,n):
        if n not in s.mats: s.mats.append(n)
        s.mi=s.mats.index(n); return s
    def at(s,M): s.T=M; return s
    def add(s,vs,fs,c):
        n=len(s.v); s.v+=[tuple(s.T@Vector(p)) for p in vs]; s.c+=c if isinstance(c,list) else [c]*len(vs); s.f+=[tuple(n+i for i in f) for f in fs]; s.m+=[s.mi]*len(fs)
    def box(s,x0,x1,y0,y1,z0,z1,c,k=None):
        c=(*c[:3],(s.k if k is None else k)/10); P=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
        for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): s.add([P[i] for i in f],[(0,1,2,3)],c)
    def lathe(s,prof,seg=20,mod=None,cap=True):   # around local y: (r,y,colour)
        vs=[];cs=[];fs=[]; n=len(prof)
        for r,y,c in prof:
            for i in range(seg): a=2*pi*i/seg; k=max(r,1e-4)*(mod(a,y) if mod else 1); vs.append((k*math.sin(a),y,k*math.cos(a))); cs.append((*c[:3],s.k/10))
        for j in range(n-1):
            for i in range(seg): a=j*seg+i;b=j*seg+(i+1)%seg; fs.append((a,b,b+seg,a+seg))
        if cap: fs.append(tuple(reversed(range(seg)))); fs.append(tuple((n-1)*seg+i for i in range(seg)))
        s.add(vs,fs,cs)
    def ball(s,p,r,c,seg=16,q=(1,1,1),R=None):
        T=s.T.copy(); s.T=T@tr(*p)@(R or Matrix())@sc(*q); h=seg//2; s.lathe([(r*math.sin(pi*i/h),-r*math.cos(pi*i/h),c) for i in range(h+1)],seg,cap=False); s.T=T
    def tube(s,pts,rs,c,seg=10,closed=False):   # smooth tube along points
        vs=[];fs=[]; P=[Vector(p) for p in pts]; n=len(P); rs=rs if isinstance(rs,(list,tuple)) else [rs]*n; up=None
        for i,p in enumerate(P):
            d=(P[(i+1)%n if closed else min(n-1,i+1)]-P[(i-1)%n if closed else max(0,i-1)]).normalized(); u=d.orthogonal().normalized() if up is None else (up-d*up.dot(d)).normalized(); up=u; w=d.cross(u)
            for j in range(seg): a=2*pi*j/seg; vs.append(tuple(p+(u*math.cos(a)+w*math.sin(a))*rs[i]))
        for i in range(n if closed else n-1):
            for j in range(seg): a=i*seg+j;b=i*seg+(j+1)%seg; k=((i+1)%n)*seg-i*seg; fs.append((a,b,b+k,a+k))
        if not closed: fs.append(tuple(reversed(range(seg)))); fs.append(tuple((n-1)*seg+j for j in range(seg)))
        s.add(vs,fs,(*c[:3],s.k/10))
    def limb(s,p,r,c,step=.05):   # chain of balls, for fusing
        for (a,ra),(e,re) in zip(zip(p,r),zip(p[1:],r[1:])):
            a,e=Vector(a),Vector(e); n=max(2,int((e-a).length/step))
            for i in range(n+1): t=i/n; s.ball(a.lerp(e,t),ra+(re-ra)*t,c,14)
    def obj(s,name,smooth=True,bevel=0,angle=None):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(C@Vector(p)) for p in s.v],[],s.f); [me.materials.append(mat(m)) for m in (s.mats or ['plain'])]; me.polygons.foreach_set('material_index',s.m)
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.array([(*c[:3],c[3] if len(c)>3 else 1) for c in s.c],np.float32).ravel()); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); me.update()
        o=bpy.data.objects.new(name,me); S.collection.objects.link(o)
        if bevel or angle:
            bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-4); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
            if bevel: m=o.modifiers.new('b','BEVEL'); m.width=bevel; m.segments=3; m.limit_method='ANGLE'; m.angle_limit=.6; bpy.ops.object.modifier_apply(modifier='b')
            bpy.ops.object.shade_smooth_by_angle(angle=angle or .7)
        return o
    def fuse(s,name,voxel=.05,smooth=6,ratio=.35,color=(1,1,1)):   # one organic skin from overlapping balls
        o=s.obj(name+'_raw'); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=voxel; q=o.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=smooth; d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio
        me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); mm=s.mats[0] if s.mats else 'plain'; bpy.data.objects.remove(o); o=bpy.data.objects.new(name,me); S.collection.objects.link(o)
        me.materials.clear(); me.materials.append(mat(mm)); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.polygons.foreach_set('material_index',[0]*len(me.polygons))
        for a in list(me.color_attributes): me.color_attributes.remove(a)
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.tile(np.array([*color,1],np.float32),len(me.vertices))); return o
def join(name,*os):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os]; bpy.context.view_layer.objects.active=os[0]; bpy.ops.object.join(); os[0].name=name; return os[0]
def export(fn,objs=None,**k):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in (objs or [o for o in S.objects if o.type=='MESH'])]
    bpy.ops.export_scene.gltf(filepath=f'{ROOT}/assets/{fn}.glb',use_selection=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_animations=False,export_apply=True,**k); print('EXPORTED',fn,sum(len(o.data.polygons) for o in S.objects if o.type=='MESH'))
