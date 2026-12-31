# The students.  -- ROOT part [previewdir] ; parts: head body hair
import os,time; D=os.path.dirname(os.path.abspath(__file__)); exec(open(D+'/kit.py').read()); exec(open(D+'/sculpt.py').read()); exec(open(D+'/face.py').read()); exec(open(D+'/body.py').read()); exec(open(D+'/hair.py').read()); T0=time.time(); LENS=115
def studio(objs,views,fn,res=(460,560),cols=3,sk='C08457'):
    S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type=='METAL') for d in pr.devices]; S.cycles.device='GPU'; S.cycles.samples=12; S.cycles.use_denoising=True; S.cycles.max_bounces=3
    W0=bpy.data.worlds.new('w'); S.world=W0; W0.use_nodes=True; W0.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.7,1); W0.node_tree.nodes['Background'].inputs[1].default_value=.55
    for e,p,sz,c in((420,(-5,4,5),2,(1,.85,.68)),(120,(5,2,4),3,(.8,.9,1)),(260,(2,5,-5),2,(1,.95,.9))): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; l.color=c; q=bpy.data.objects.new('l',l); S.collection.objects.link(q); p=C.to_3x3()@Vector(p); q.matrix_world=Matrix.Translation(p)@(-p).to_track_quat('-Z','Y').to_matrix().to_4x4()
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.lens=LENS; S.render.resolution_x,S.render.resolution_y=res; S.view_settings.view_transform='AgX'; out=[]
    for i,(e,t,setup) in enumerate(views):
        if setup: setup()
        E,Tg=Vector(e),Vector(t); E,Tg=C.to_3x3()@E,C.to_3x3()@Tg; cam.matrix_world=Matrix.Translation(E)@(Tg-E).to_track_quat('-Z','Y').to_matrix().to_4x4(); S.render.filepath=f'{fn}{i}.png'; bpy.ops.render.render(write_still=True); out.append(f'{fn}{i}.png')
    ims=[bpy.data.images.load(q) for q in out]; w,h=res; r=(len(ims)-1)//cols+1; sheet=np.ones((r*h,cols*w,4),f4)
    for i,m in enumerate(ims): a=np.empty(w*h*4,f4); m.pixels.foreach_get(a); y=r-1-i//cols; sheet[y*h:(y+1)*h,(i%cols)*w:(i%cols+1)*w]=a.reshape(h,w,4)
    J=bpy.data.images.new('s',cols*w,r*h); J.pixels.foreach_set(sheet.ravel()); J.filepath_raw=fn+'.png'; J.file_format='PNG'; J.save(); print('STUDIO',round(time.time()-T0))
def skinlook(hexc='C08457'):
    m=mat('skin'); T=m.node_tree; P=next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED'); va=next(q for q in T.nodes if q.type=='VERTEX_COLOR'); s=T.nodes.new('ShaderNodeSeparateColor'); T.links.new(va.outputs[0],s.inputs[0]); a=T.nodes.new('ShaderNodeMix'); a.data_type='RGBA'; a.inputs[6].default_value=(*lin(hexc),1); a.inputs[7].default_value=(*lin('9A4A42'),1); T.links.new(s.outputs[0],a.inputs[0]); T.links.new(a.outputs[2],P.inputs['Base Color']); P.inputs['Subsurface Weight'].default_value=.5; P.inputs['Subsurface Radius'].default_value=(.12,.04,.02); P.inputs['Subsurface Scale'].default_value=.3; P.inputs['Roughness'].default_value=.45
def eyes():
    b=B(); w=lin('F4F1EA'); 
    for s in(-1,1): b.use('eyew').ball((s*EYE[0],EYE[1],EYE[2]),ER,w,40); b.use('iris').ball((s*EYE[0]*.995,EYE[1],EYE[2]+.108),.100,lin('2A1509'),24,(1,1,.75))
    return b.obj('eyes')
LOOK=len(A)>2
def tris(): print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in S.objects if o.type=='MESH'},round(time.time()-T0))
def go(fn,objs,**k): tris(); export(fn,objs,**k)
if A[1]=='head':
    o,h=build_head('head',12500); head_paint(o); keys(o,MORPH); l,_=build_head('head_lo',3600,.022); head_paint(l); keys(l,MORPH); b=B(); b.use('eye').ball((0,0,0),ER,(1,1,1),36); e=b.obj('eye'); go('head',[o,l,lashes(),mouth(),e,specs()],export_morph=True,export_morph_normal=True)
    if LOOK:
        l.hide_render=e.hide_render=True; bpy.data.objects['glasses'].hide_render=True; skinlook(); eyes(); mat('lash').node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.01,.008,.007,1); T=mat('lash').node_tree; [T.links.remove(q) for q in list(T.links) if q.to_socket.name=='Base Color']; KK=[q for n in('head','lash','mouth') for q in bpy.data.objects[n].data.shape_keys.key_blocks]
        def st(**k): return lambda: [setattr(q,'value',k.get(q.name,0)) for q in KK if q.name!='Basis']
        fr=((0,.05,9.5),(0,-.05,0)); tq=((5.6,.5,7.4),(0,-.05,0)); studio([o],[(*fr,st()),(*tq,st()),(*fr,st(smile=.9,open=.45,squint=.5)),(*fr,st(blink=1)),(*tq,st(blink=.5,smirk=1)),(*fr,st(old=1,browIn=.5))],A[2]+'/head')
if A[1]=='body':
    ar=arms(); sh,t=shirt(); tr_=trims(t); lg=legs(); import json; go('body',[*ar,*sh,*tr_,*lg]); json.dump({k:[round(q,4) for q in v] for k,v in J.items()},open(ROOT+'/assets/joints.json','w'))
    if LOOK:
        skinlook(); cl={'shirt':'E9ECF0','tie':'8E1F2C','pants':'33415E','shoe':'17181B','btn':'DFE3E8','vest':'3D4A63'}
        for k,c in cl.items():
            T=mat(k).node_tree; [T.links.remove(q) for q in list(T.links) if q.to_socket.name=='Base Color']; next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(*lin(c),1)
        def only(*n): return lambda: [setattr(o,'hide_render',o.name not in n) for o in S.objects if o.type=='MESH']
        full=('armL','armR','shirt','placket','pocket','buttons','pocketpens','tie','badge','collar','legs_sit','shoes_sit'); W=UA+FA; hc=aw((W+.6,0,.1),1); LENS=60
        studio([],[((0,3.4,14),(0,2.2,0),only(*full)),((8,5,11),(0,2.2,0),only(*full)),(tuple(hc+Vector((3.4,1.2,2.2))),tuple(hc),only('armL')),(tuple(hc+Vector((-3.0,-.6,2.6))),tuple(hc),only('armL')),((0,1,24),(0,-1,0),only('vest','collar','shirt','armL','armR','legs_stand','shoes_stand')),((4,5.2,5),(0,4.0,0),only(*full))],A[2]+'/body')
if A[1]=='hair':
    H=head_field(.04,(-1.7,-2.4,-1.8),(1.7,1.9,1.6)); hs=styles(H); ws=wraps(H); go('hair',[*hs,*LITE,*ws])
    if LOOK:
        o,_=build_head('head',9000,.02,head_field(.02)); head_paint(o); skinlook(); eyes(); T=mat('hair').node_tree; [T.links.remove(q) for q in list(T.links) if q.to_socket.name=='Base Color']; q=next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED'); q.inputs['Base Color'].default_value=(.012,.008,.006,1); q.inputs['Roughness'].default_value=.38
        for k,c in(('ribbon','B0202E'),('cloth2','26407C')): T=mat(k).node_tree; [T.links.remove(q) for q in list(T.links) if q.to_socket.name=='Base Color']; next(q for q in T.nodes if q.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(*lin(c),1)
        def only(*n): return lambda: [setattr(o,'hide_render',o.name not in(*n,'head','eyes')) for o in S.objects if o.type=='MESH']
        LENS=85; tq=((3.6,.9,9),(0,-.35,0)); bk=((5,1.2,-7.5),(0,-.45,0)); studio([],[(*tq,only('hair_short')),(*tq,only('hair_messy')),(*tq,only('hair_braids','braidL','braidR','bowL','bowR')),(*bk,only('hair_pony','ponytail','scrunchie')),(*tq,only('hair_bob')),(*tq,only('hair_curly')),(*tq,only('hair_sir','moustache')),(*tq,only('hair_patka')),(*tq,only('hair_hijab')),(*bk,only('hair_short'))],A[2]+'/hair',(420,480),5)
