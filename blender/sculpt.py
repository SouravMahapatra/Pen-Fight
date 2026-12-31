# Sculpting with distance fields: soft shapes are blended in a volume, then turned into a clean skin.
import openvdb as vdb
from mathutils.bvhtree import BVHTree
f4=np.float32
def ell(P,c,r,R=None):
    q=[P[i]-c[i] for i in range(3)]
    if R is not None: q=[R[0][i]*q[0]+R[1][i]*q[1]+R[2][i]*q[2] for i in range(3)]
    a=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)))+1e-6; b=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3)))+1e-6; return a*(a-1)/b
def capsule(P,a,b,ra,rb=None):
    rb=ra if rb is None else rb; d=[b[i]-a[i] for i in range(3)]; L=sum(x*x for x in d)+1e-9; t=np.clip(sum((P[i]-a[i])*d[i] for i in range(3))/L,0,1); return np.sqrt(sum((P[i]-a[i]-d[i]*t)**2 for i in range(3)))-(ra+(rb-ra)*t)
def curve(P,pts,rs):
    o=None
    for i in range(len(pts)-1): q=capsule(P,pts[i],pts[i+1],rs[i],rs[i+1]); o=q if o is None else np.minimum(o,q)
    return o
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
def bez(a,b,c,n=9): return [tuple((1-t)**2*a[i]+2*t*(1-t)*b[i]+t*t*c[i] for i in range(3)) for t in [j/(n-1) for j in range(n)]]
class F:
    def __init__(s,lo,hi,vox):
        s.lo,s.v=lo,vox; s.n=[int((h-l)/vox)+1 for l,h in zip(lo,hi)]; s.ax=[(l+np.arange(n)*vox).astype(f4) for l,n in zip(lo,s.n)]; s.d=np.full(s.n,9.,f4)
    def _box(s,box):
        if box is None: return (slice(None),)*3
        c,r=box; return tuple(slice(max(0,int((c[i]-r[i]-s.lo[i])/s.v)),min(s.n[i],int((c[i]+r[i]-s.lo[i])/s.v)+2)) for i in range(3))
    def pts(s,q): return np.meshgrid(*[a[k] for a,k in zip(s.ax,q)],indexing='ij',sparse=True)
    def add(s,fn,k=.02,box=None): q=s._box(box); s.d[q]=smin(s.d[q],fn(s.pts(q)).astype(f4),k); return s
    def sub(s,fn,k=.02,box=None): q=s._box(box); s.d[q]=smax(s.d[q],-fn(s.pts(q)).astype(f4),k); return s
    def mod(s,fn): s.d+=fn(np.meshgrid(*s.ax,indexing='ij',sparse=True)).astype(f4); return s
    def mesh(s,smooth=0,iso=0):
        g=vdb.FloatGrid(1.); g.copyFromArray(np.clip(s.d/s.v,-4,4).astype(f4),tolerance=0); p,q=g.convertToQuads(isovalue=iso); p=np.array(p,f4)*s.v+np.array(s.lo,f4); return p,np.array(q)
    def at(s,p):   # value at points, trilinear
        u=(np.asarray(p)-np.array(s.lo))/s.v; u=np.clip(u,0,np.array(s.n)-1.001); i=u.astype(int); f=u-i; o=0
        for dx in(0,1):
            for dy in(0,1):
                for dz in(0,1): o=o+s.d[i[:,0]+dx,i[:,1]+dy,i[:,2]+dz]*np.abs(1-dx-f[:,0])*np.abs(1-dy-f[:,1])*np.abs(1-dz-f[:,2])
        return o
    def grad(s,p,e=.02): p=np.asarray(p,float); g=np.stack([s.at(p+np.eye(3)[i]*e)-s.at(p-np.eye(3)[i]*e) for i in range(3)],1); return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
def make(name,p,f,mt='plain',col=None,flip=True):
    me=bpy.data.meshes.new(name); q=np.stack([p[:,0],-p[:,2],p[:,1]],1); me.from_pydata(q.tolist(),[],(f.tolist() if hasattr(f,'tolist') else f)); me.materials.append(mat(mt)); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); return o
def xyz(o): n=len(o.data.vertices); a=np.empty(n*3); o.data.vertices.foreach_get('co',a); a=a.reshape(n,3); return np.stack([a[:,0],a[:,2],-a[:,1]],1)
def lean(o,target,weight=None,fac=4,smooth=0):   # reduce triangles, keeping detail where weight is high
    if smooth: m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=smooth
    n=sum(len(q.vertices)-2 for q in o.data.polygons)
    if weight is not None and n>target*2.4: m=o.modifiers.new('u','DECIMATE'); m.ratio=target*2.4/n; n=target*2.4   # an even pass first, so smooth areas keep their curve
    m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,target/n)
    if weight is not None:
        g=o.vertex_groups.new(name='w'); w=np.clip(weight(xyz(o)),0,.88); lv=np.round(w*10)/10
        for v in np.unique(lv): g.add(np.nonzero(lv==v)[0].tolist(),float(v),'REPLACE')
        m.vertex_group='w'; m.invert_vertex_group=True; m.vertex_group_factor=fac
    for _ in range(5):
        bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); got=sum(len(q.vertices)-2 for q in me.polygons)
        if got<target*1.12 or m.ratio<.002: break
        m.ratio*=max(.15,target/got*.9)
    nm=o.name; bpy.data.objects.remove(o); o=bpy.data.objects.new(nm,me); S.collection.objects.link(o); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return o
def paint(o,c):
    for a in list(o.data.color_attributes): o.data.color_attributes.remove(a)
    a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.asarray(c,f4).ravel()); return o
def occl(o,n=28,dist=.5,seed=1,extra=()):   # how much open air each point sees
    bm=[BVHTree.FromPolygons([v.co[:] for v in q.data.vertices],[p.vertices[:] for p in q.data.polygons]) for q in (o,*extra)]; r=random.Random(seed); D=[Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized() for _ in range(n)]; out=np.empty(len(o.data.vertices))
    for i,v in enumerate(o.data.vertices):
        N=v.normal; p=v.co+N*.012; s=t=0
        for d in D:
            k=d.dot(N)
            if k<0: d=-d; k=-k
            t+=k; h=None
            for b in bm:
                q=b.ray_cast(p,d,dist)
                if q[0] is not None and (h is None or q[3]<h): h=q[3]
            s+=k*(1 if h is None else (h/dist)**.7)
        out[i]=s/t
    return out
def keys(o,morphs):
    P=xyz(o); o.shape_key_add(name='Basis')
    for n,fn in morphs.items():
        d=fn(P); q=P+d; k=o.shape_key_add(name=n); k.data.foreach_set('co',np.stack([q[:,0],-q[:,2],q[:,1]],1).ravel())
_r=np.random.RandomState(3); _w=[(_r.normal(size=3),_r.uniform(0,6.28),1/(i+1.5)) for i in range(9)]
def noise(P,f=1.,seed=0):   # smooth wandering noise, about -1..1
    o=0; q=[P[0]*f+seed*1.7,P[1]*f+seed*3.1,P[2]*f-seed*2.3]; w=np.sin(q[0]*.7+q[1]*1.1+.4*seed)*.9
    for d,ph,a in _w: o=o+a*np.sin(d[0]*q[0]*1.9+d[1]*q[1]*1.9+d[2]*q[2]*1.9+ph+w)
    return o/2.2
