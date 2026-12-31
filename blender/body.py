# Arms with hands, school shirt, tie, trousers. One rest pose shared by all; the game bends it with bones.
AD=Vector((.5,-.866,0)); SH=Vector((1.26,4.52,-.12)); UA,FA=2.3,2.0; HS=1.12; HO=(0,6.12,.06)
J={'hips':(0,.6,0),'spine':(0,1.9,-.05),'chest':(0,3.3,-.12),'neck':(0,4.85,-.22),'head':(0,5.45,-.14)}
FI=[('index',.80,.27,.68,.090),('middle',.84,.09,.75,.093),('ring',.80,-.09,.69,.088),('little',.70,-.255,.54,.076)]
def fing(n,x,z,L,r): a=z*.42; d=Vector((math.cos(a),-.05,math.sin(a))); p=Vector((x,.0,z)); return [p,p+d*L*.46,p+d*L*.75,p+d*(L-r)],r
TH=[Vector((.14,-.05,.23)),Vector((.46,-.11,.46)),Vector((.74,-.13,.58)),Vector((.94,-.14,.625))]
def amat(s): X=Vector((s*AD.x,AD.y,0)); Y=Vector((s*.866,.5,0)); Z=Vector((0,0,1)); return X,Y,Z
def aw(p,s): X,Y,Z=amat(s); return Vector((s*SH.x,SH.y,SH.z))+X*p[0]+Y*p[1]+Z*p[2]
for s,n in((1,'L'),(-1,'R')):
    J['upper'+n]=tuple(aw((0,0,0),s)); J['fore'+n]=tuple(aw((UA,0,0),s)); W0=UA+FA; J['hand'+n]=tuple(aw((W0,0,0),s))
    for f in FI:
        q,_=fing(*f)
        for i in range(3): J[f'{f[0]}{i}{n}']=tuple(aw((W0+q[i][0],q[i][1],q[i][2]),s))
        J[f'{f[0]}3{n}']=tuple(aw((W0+q[3][0],q[3][1],q[3][2]),s))
    for i in range(4): J[f'thumb{i}{n}']=tuple(aw((W0+TH[i][0],TH[i][1],TH[i][2]),s))
def arm_field(vox=.0155):
    a=F((.9,-.42,-.48),(UA+FA+1.62,.42,.86),vox); W=UA+FA; w=lambda p: (W+p[0],p[1],p[2])
    a.add(lambda P: curve(P,[(.5,0,0),(UA-.15,0,0)],[.27,.285])); a.add(lambda P: ell(P,(UA+.62,.0,.0),(.95,.275,.305)),.25); a.add(lambda P: curve(P,[(UA,0,0),(UA+1.2,0,0),(W,0,0)],[.275,.225,.165]),.15); a.add(lambda P: ell(P,(W-.05,0,0),(.42,.150,.215)),.15); a.add(lambda P: ell(P,(UA-.02,.13,-.13),(.17,.14,.13)),.14); a.add(lambda P: ell(P,(W-.10,.10,-.14),(.07,.06,.06)),.08)
    a.add(lambda P: ell(P,w((.45,.0,.01)),(.52,.135,.365)),.12); a.add(lambda P: ell(P,w((.62,.0,.0)),(.33,.125,.365)),.08); a.add(lambda P: ell(P,w((.36,-.09,.20)),(.30,.105,.16)),.08); a.add(lambda P: ell(P,w((.36,-.09,-.20)),(.32,.08,.13)),.07)
    for f in FI:
        q,r=fing(*f); q=[w(p) for p in q]; a.add(lambda P: curve(P,q,[r*1.06,r,r*.93,r*.86]),.055); a.add(lambda P: ell(P,(q[0][0]-.02,q[0][1]+.075,q[0][2]),(.095,.05,.075)),.07); a.add(lambda P: ell(P,(q[1][0],q[1][1]+.012,q[1][2]),(.075,r*1.04,r*1.07)),.04)
    t=[w(p) for p in TH]; a.add(lambda P: curve(P,t,[.155,.125,.106,.094]),.10); a.sub(lambda P: ell(P,w((.50,-.185,-.02)),(.26,.07,.15)),.08)
    return a
def nails(q): # mask in arm space: 1 on finger nails
    m=np.zeros(len(q)); W=UA+FA
    for f in FI:
        p,r=fing(*f); d=(p[3]-p[2]).normalized(); c=np.array(p[3])+np.array(d)*.01; e=q-np.array([W,0,0])-c; u=e@np.array(d); v=e[:,2]*d.x-e[:,0]*d.z; m=np.maximum(m,sst(1.1,.95,np.sqrt((u/(r*1.0))**2+(v/(r*.72))**2))*(e[:,1]>r*.28))
    d=(TH[3]-TH[2]).normalized(); e=q-np.array([W,0,0])-np.array(TH[3]); u=e@np.array(d); up=np.array([0,.8,.6]); v=e@np.cross(np.array(d),up); return np.maximum(m,sst(1.1,.95,np.sqrt((u/.105)**2+(v/.08)**2))*(e@up>.03))
def arms():
    fld=arm_field(); p,f=fld.mesh(); nm=nails(p); g=fld.grad(p); p=p-g*(nm*.008)[:,None]; out=[]
    for lod,t in(('',9000),('_lo',2200)):
        base=make('a',p,f,'skin'); base=lean(base,t,lambda P: np.clip(.9*(P[:,0]>UA+FA+.55)+.45*(P[:,0]>UA+FA-.1)+.1,0,1),3,1); q=xyz(base); ao=occl(base,20,.3); W=UA+FA; red=np.clip(.7*sst(W+1.05,W+1.45,q[:,0])+.5*g3(q,(W+.80,.1,0),(.12,.1,.4))+.35*g3(q,(UA,.15,-.1),(.2,.2,.2)),0,1); col=np.stack([nails(q),red,ao,np.full(len(q),.5)],1)
        fs=[tuple(v.vertices) for v in base.data.polygons]
        for s,n in((1,'L'),(-1,'R')):
            X,Y,Z=amat(s); M=np.array([X,Y,Z]); v=q@M+np.array([s*SH.x,SH.y,SH.z]); o=make('arm'+n+lod,v,[(a[::-1] if s<0 else a) for a in fs],'skin'); paint(o,col); out.append(o)
        bpy.data.objects.remove(base)
    return out
def folds(P,amp,seed=0,stretch=(1,1,1),f=2.2):
    q=[P[0]*stretch[0],P[1]*stretch[1],P[2]*stretch[2]]; n=noise(q,f,seed); return amp*((1-np.abs(n)*1.6).clip(0,1)**2.2-.35)
def torso_field(vox=.034,grow=0,sleeves=True):
    t=F((-2.75,-.25,-1.35),(2.75,5.35,1.35),vox); S2=(-1,1); g=grow
    t.add(lambda P: ell(P,(0,3.35,-.06),(1.20+g,1.45,.80+g))); t.add(lambda P: ell(P,(0,1.75,.03),(1.10+g,1.35,.80+g)),.5); t.add(lambda P: ell(P,(0,.75,.02),((1.13+g if g else 1.0),.75,(.80+g if g else .70))),.3); t.add(lambda P: curve(P,[(-1.12,4.12,-.14),(-.5,4.40,-.16),(.5,4.40,-.16),(1.12,4.12,-.14)],[.36+g,.40+g,.40+g,.36+g]),.35); t.add(lambda P: capsule(P,(0,4.3,-.18),(0,4.85,-.22),.62+g,.50+g),.3)
    for s in S2: t.add(lambda P: ell(P,(s*.45,3.55,.42),(.50,.55,.36)),.3); t.add(lambda P: ell(P,(s*.5,3.7,-.62),(.45,.7,.25)),.3)
    if sleeves:
        for s in S2:
            e=aw((1.62,0,0),s); t.add(lambda P: capsule(P,tuple(aw((.16,-.05,0),s)),tuple(e),.40,.535),.26)
    def fold(P):
        x,y,z=P; o=folds(P,.055,2,(1,.55,1),1.7)*sst(.5,1.6,y)*sst(4.6,3.6,y); o=o+.05*np.sin(np.arctan2(x,z+.001)*13+noise(P,1.4,4)*2.2)*sst(2.3,.9,y)
        for s in S2:   # pulls that run out of the armpit
            u=(x*s-1.15); v=(y-3.75); r=np.sqrt(u*u+v*v)+.05; an=np.arctan2(v,-u); o=o+.026*np.sin(an*6+r*2.5+noise(P,1.2,6)*1.5)*np.exp(-(r/.75)**2)*sst(.10,.42,r)
            q=(x*s-SH.x)*AD.x+(y-SH.y)*AD.y; o=o+(folds(P,.045,8,(1.5,1.5,.8),1.8)+.014*np.sin(q*9+noise(P,1.6,3)*3))*sst(.2,.7,q)*(x*s>1.1)
        return -o
    t.mod(fold)
    if sleeves:
        for s in S2:
            X=amat(s)[0]; c=aw((1.50,0,0),s); far=lambda P: (P[0]-c.x)*X.x+(P[1]-c.y)*X.y+(P[2]-c.z)*X.z
            lim=lambda P: np.where(P[0]*s>1.0,1.,9.); t.d=np.where(np.meshgrid(*t.ax,indexing='ij',sparse=True)[0]*s>1.35,np.maximum(t.d,far(np.meshgrid(*t.ax,indexing='ij',sparse=True))),t.d).astype(f4)
            t.sub(lambda P: capsule(P,tuple(aw((1.15,0,0),s)),tuple(aw((1.9,0,0),s)),.37,.465),.02)
    return t
def cloth(o,dist=.7,extra=()): ao=occl(o,20,dist,extra=extra); paint(o,np.stack([ao,ao,ao,np.ones(len(ao))],1)); return o
def shirt():
    t=torso_field(); t.sub(lambda P: capsule(P,(0,4.70,-.10),(0,6,-.18),.50,.60),.05); t.d=np.maximum(t.d,(.98-np.meshgrid(*t.ax,indexing='ij',sparse=True)[1])).astype(f4); p,f=t.mesh(); out=[]
    for l,n in(('',9000),('_lo',2600)): out.append(cloth(lean(make('shirt'+l,p,f,'shirt'),n,lambda P: .3+.7*(P[:,2]>0),2,1)))
    v=torso_field(.036,.055,False); q=np.meshgrid(*v.ax,indexing='ij',sparse=True); v.d=np.maximum(v.d,.62-q[1]).astype(f4)
    for s in(-1,1): v.sub(lambda P: ell(P,(s*1.62,4.25,-.12),(.72,1.02,1.4)),.04)
    v.sub(lambda P: np.maximum(np.maximum(np.abs(P[0])*1.0-(P[1]-3.05)*.36,-P[2]-.15),3.0-P[1]),.03); v.sub(lambda P: capsule(P,(0,4.6,-.15),(0,6,-.2),.66,.8),.04); p,f=v.mesh(); out.append(cloth(lean(make('vest',p,f,'vest'),7000,None,2,1))); return out,t
def trims(t):
    o=[]; bv=BVHTree.FromPolygons([v.co[:] for v in bpy.data.objects['shirt'].data.vertices],[p.vertices[:] for p in bpy.data.objects['shirt'].data.polygons])
    def front(x,y,off): h=bv.ray_cast(Vector((x,-3,y)),Vector((0,1,0))); return -h[0].y+off if h[0] is not None else .5+off
    def patch_(name,mt,x0,x1,y0,y1,nx,ny,off,rim=.0,shape=None):
        V=[];Q=[]
        for j in range(ny+1):
            for i in range(nx+1):
                a,b=i/nx,j/ny; x=x0(b)+(x1(b)-x0(b))*a; y=y0+(y1-y0)*b; e=min(a,1-a,b,1-b); V.append((x,y,front(x,y,off if e>0 else -.03)))
        for j in range(ny):
            for i in range(nx): k=j*(nx+1)+i; Q.append((k,k+1,k+nx+2,k+nx+1))
        return make(name,np.array(V),np.array(Q),mt)
    k=lambda c: (lambda b: c)
    o.append(cloth(patch_('placket','shirt',k(-.105),k(.105),.62,4.42,6,60,.022),.3)); pk=patch_('pocket','shirt',k(.36),k(.98),2.95,3.72,12,12,.03); o.append(cloth(pk,.3))
    b=B(); [b.use('btn').ball((0,y,front(0,y,.03)),.052,(1,1,1),14,(1,1,.45)) for y in(.95,1.65,2.35,3.05,3.75,4.32)]; o.append(b.obj('buttons'))
    b=B()
    for x,c in((.55,'1E4FB4'),(.70,'C6262E')): z=front(x,3.72,.03); b.use('pens').tube([(x,3.45,z),(x,3.93,z-.02)],.045,lin(c),10); b.box(x-.018,x+.018,3.5,3.84,z+.045,z+.062,lin('D9DEE4'))
    o.append(b.obj('pocketpens')); wd=lambda b: .115+.135*(1-b)**.8 if b>.07 else .25*(b/.07)
    tie=patch_('tie','tie',lambda b:-wd(b),wd,1.72,4.50,8,40,.060); V=xyz(tie); zz=np.array([max(np.mean([front(0,y+d,0) for d in np.linspace(-.5,.4,8) if y+d<4.4 and y+d>.7] or [front(0,4.3,0)]),front(0,min(4.3,max(.8,y)),0)-.02) for y in V[:,1]]); e=np.abs(V[:,0])/np.array([wd((y-1.72)/2.78) for y in V[:,1]]); V[:,2]=zz+.10-.25*V[:,0]**2-.07*(e>.98); tie.data.vertices.foreach_set('co',np.stack([V[:,0],-V[:,2],V[:,1]],1).ravel()); tie.data.update(); o.append(tie); b=B(); b.use('tie').ball((0,4.50,front(0,4.42,.075)),.16,(1,1,1),18,(1,.95,.62)); kn=b.obj('knot'); kn.data.materials.clear(); kn.data.materials.append(mat('tie')); paint(tie,np.ones((len(tie.data.vertices),4))); paint(kn,np.ones((len(kn.data.vertices),4))); o[-1]=join('tie',tie,kn)
    b=B(); b.use('gold').ball((-.62,3.55,front(-.62,3.55,.02)),.13,lin('D9A441'),20,(1,1.15,.2)); b.use('gold').ball((-.62,3.55,front(-.62,3.55,.035)),.09,lin('1D3B74'),16,(1,1.15,.25)); o.append(b.obj('badge'))
    # collar: stand, fold, and two points
    V=[];Q=[]; n=64; prof=[(-.02,-.16),(-.055,.02),(-.045,.17),(-.005,.215),(.045,.20),(.10,.09),(.16,-.06),(.205,-.17)]; m=len(prof)
    for i in range(n+1):
        a=.13+(2*pi-.26)*i/n; c=(1+math.cos(a))/2; e=min(i,n-i)/n; pt=max(0,1-e/.10)
        for j,(r,h) in enumerate(prof): R=.60+r+c*.02; dr=max(0,j-4)/3; x=math.sin(a)*(R+dr*pt*.03); z=math.cos(a)*(R*.98)-.17; V.append((x+math.copysign(dr*pt*.10,x),4.98-.46*c**1.5+h*(1+dr*pt*1.1)-dr*pt*.10,z+dr*pt*.05))
    for i in range(n):
        for j in range(m-1): q=i*m+j; Q.append((q,q+m,q+m+1,q+1))
    c=make('collar',np.array(V),np.array(Q),'shirt'); md=c.modifiers.new('s','SOLIDIFY'); md.thickness=.022; md.offset=0; md=c.modifiers.new('b','SUBSURF'); md.levels=1; md.render_levels=1; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(c.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(c); c=bpy.data.objects.new('collar',me); S.collection.objects.link(c); o.append(cloth(c,.4)); return o
def legs():
    out=[]; S2=(-1,1)
    for nm in('sit','stand'):
        t=F((-1.7,-7.0 if nm=='stand' else -4.6,-1.3),(1.7,1.25,4.3 if nm=='sit' else 1.3),.05); t.add(lambda P: ell(P,(0,.55,0),(1.14,.72,.84)))
        for s in S2:
            pts=[(s*.55,.35,.1),(s*.72,.42,3.05),(s*.74,-4.2,3.0)] if nm=='sit' else [(s*.52,.2,0),(s*.56,-3.1,.08),(s*.56,-6.7,-.05)]; t.add(lambda P: curve(P,pts,[.70,.52,.42] if nm=='sit' else [.70,.54,.46]),.25)
        def fold(P):
            x,y,z=P; o=folds(P,.06,11,(1,.7,1),1.5)
            if nm=='sit': o=o+.05*np.sin((z-y)*6+noise(P,1.2,2)*2)*np.exp(-((z-2.9)**2+(y-.1)**2)/.5)+.045*np.sin(z*7+noise(P,1.,5)*2)*np.exp(-((z-.5)**2+(y-.5)**2)/.5)
            else: o=o+.04*np.sin(y*6+noise(P,1.2,2)*2.4)*(np.exp(-(y+3.1)**2/.5)+np.exp(-(y+6.4)**2/.4))
            return -o
        t.mod(fold); p,f=t.mesh(); L_=lean(make('l_'+nm,p,f,'pants'),4200,None,2,2); b=B(); q=[(1.13*math.sin(a),1.12,.84*math.cos(a)) for a in [i*2*pi/48 for i in range(48)]]; b.use('pants').tube(q,.075,(1,1,1),8,True); [b.use('shoe').tube([(x,y+.0,z) for x,y,z in [(1.15*math.sin(a),1.0,.86*math.cos(a)) for a in [i*2*pi/48 for i in range(48)]]],.06,(1,1,1),8,True)]; b.use('metal').box(-.13,.13,.92,1.10,.90,.94,lin('C9CDD2')); bl=b.obj('b'); paint(bl,np.ones((len(bl.data.vertices),4))); out.append(join('legs_'+nm,cloth(L_,.9),bl))
    for nm,y,z in(('sit',-4.5,3.0),('stand',-6.98,-.05)):
        t=F((-1.3,y-.12,z-.6),(1.3,y+.8,z+1.6),.03)
        for s in S2: X=s*(.74 if nm=='sit' else .56); t.add(lambda P: curve(P,[(X,y+.30,z-.15),(X,y+.26,z+.45),(X+s*.04,y+.20,z+.95)],[.32,.30,.27]),.1); t.add(lambda P: capsule(P,(X,y+.5,z-.1),(X,y+.7,z-.08),.34,.34),.12)
        t.d=np.maximum(t.d,(y+.02-np.meshgrid(*t.ax,indexing='ij',sparse=True)[1])).astype(f4); p,f=t.mesh(); out.append(cloth(lean(make('shoes_'+nm,p,f,'shoe'),1600,None,2,1),.4))
    return out
def specs():
    b=B(); st=lin('22252B')
    for s in(-1,1):
        cx=.335; b.use('frame').tube([(s*(cx+.255*math.cos(a)),-.055+.235*math.sin(a),.935-.10*abs(cx+.255*math.cos(a))**2) for a in [i*2*pi/40 for i in range(40)]],.018,(1,1,1),8,True); b.tube([(s*.58,-.02,.90),(s*.72,.0,.78),(s*.80,.0,.1),(s*.775,-.02,-.12),(s*.75,-.14,-.24)],.015,(1,1,1),6)
        P=[(s*(cx+.245*math.cos(a)),-.055+.225*math.sin(a),.935-.10*abs(cx+.245*math.cos(a))**2) for a in [i*2*pi/32 for i in range(32)]]; b.use('lens').add(P+[(s*cx,-.055,.945)],[(i,(i+1)%32,32) if s>0 else ((i+1)%32,i,32) for i in range(32)],(1,1,1))
    b.use('frame').tube([(-.085,.0,.945),(0,.035,.965),(.085,.0,.945)],.016,(1,1,1),8); return b.obj('glasses')
