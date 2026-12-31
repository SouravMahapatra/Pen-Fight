# Hair made of strands. Every strand starts on the scalp, follows a combing direction, sags, and never enters the head.
R_=np.random.RandomState(11)
def hairline(p):   # above zero: hair grows here
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2]; front=.565-.30*np.clip(x/.62,0,1.2)**3.2+.03*np.cos(x*7); side=-.06+.9*np.clip(z-.36,0,1); back=-.62+0*x; a=sst(.30,.52,z); b=sst(-.12,-.32,z); return y-(front*a+side*(1-a)*(1-b)+back*b)
def scalp(n,H,keep=None,soft=.0):
    out=np.empty((0,3))
    while len(out)<n:
        d=R_.normal(size=(n*3,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); c=np.array([0,.25,-.12]); t=np.full(len(d),1.6)
        for _ in range(16): t=t-np.clip(H.at(c+d*t[:,None]),-.2,.2)
        p=c+d*t[:,None]; ear=(np.abs(p[:,0])>.70)&(p[:,1]<.18)&(p[:,1]>-.42)&(np.abs(p[:,2]+.12)<.24); h=hairline(p)+R_.normal(size=len(p))*.02; ok=(h>0)&~ear
        if keep is not None: ok&=keep(p)
        out=np.concatenate([out,p[ok]])
    return out[:n]
nz=lambda v: v/(np.linalg.norm(v,axis=1,keepdims=True)+1e-9)
def grow(H,p,flow,L,seg=8,lift=.25,grav=.6,off=(.02,.10),curl=0,stiff=.55,stop=None,cling=0):
    n=len(p); g=H.grad(p); L=np.broadcast_to(L,(n,)).copy(); o=R_.uniform(off[0],off[1],n); t=nz(g*lift+flow(p,0)*(1-lift)+R_.normal(size=(n,3))*.06); q=p-g*.01; P=[q]; N=[g]; ds=(L/seg)[:,None]; ph=R_.uniform(0,6.28,n); w=R_.uniform(.8,1.2,n)
    for i in range(seg):
        t=nz(t*stiff+flow(q,(i+1)/seg)*(1-stiff)+np.array([0,-1,0])*grav*(i+1)/seg*.45); u=t
        if curl: e1=nz(np.cross(t,g)); u=nz(t*.55+(e1*np.cos(ph+i*curl*w)[:,None]+g*np.sin(ph+i*curl*w)[:,None])*.95)
        q=q+u*ds; d=H.at(q); g=H.grad(q); mn=o*min(1,(i+1)/2.5); push_=np.maximum(mn-d,0)[:,None]; q=q+g*push_-g*(np.maximum(d-o*1.3,0)*cling)[:,None]
        if stop is not None: q=stop(q)
        P.append(q); N.append(g)
    return np.stack(P,1),np.stack(N,1)
LITE=[]
def ribbons(name,PP,NN,w=.05,taper=.55,twist=.25,mt='hair'):   # also keeps a light version (fewer, wider strands) for the back rows and for shadows
    if name.startswith('hair_') and not name.endswith('_lo'): c='curly' in name; m=int(len(PP)*(.30 if c else .27)); LITE.append(ribbons(name+'_lo',PP[:m] if c else PP[:m,::2],NN[:m] if c else NN[:m,::2],w*1.85,taper,twist,mt))
    n,k,_=PP.shape; T=np.gradient(PP,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; tw=R_.normal(size=(n,1,1))*twist; side=np.cross(T,NN); side/=np.linalg.norm(side,axis=2,keepdims=True)+1e-9; side=side+NN*tw; v=np.linspace(0,1,k); wd=w*np.where(v<taper,1,1-(v-taper)/(1-taper)*.93)*np.minimum(1,.55+v*4); wd=wd[None,:,None]*R_.uniform(.7,1.3,(n,1,1))*.5
    V=np.stack([PP-side*wd,PP+side*wd],2).reshape(-1,3); rn=np.repeat(R_.uniform(0,1,n),k*2); tc=np.repeat(T*.5+.5,2,axis=1).reshape(-1,3); i=np.arange(k-1)*2; q=np.stack([i,i+1,i+3,i+2],1); Q=(q[None]+np.arange(n)[:,None,None]*k*2).reshape(-1,4)
    o=make(name,V,Q,mt); paint(o,np.concatenate([tc,rn[:,None]],1)); uv=o.data.uv_layers.new(name='UV'); U=np.stack([np.tile([0.,1.],n*k),np.tile(np.repeat(v,2),n)],1); uv.data.foreach_set('uv',U[Q.ravel()].astype(f4).ravel()); NNv=np.repeat(NN,2,axis=1).reshape(-1,3)+side.repeat(2,axis=1).reshape(-1,3)*np.tile([-.35,.35],n*k)[:,None]; NNv/=np.linalg.norm(NNv,axis=1,keepdims=True)+1e-9; o.data.normals_split_custom_set_from_vertices(np.stack([NNv[:,0],-NNv[:,2],NNv[:,1]],1).tolist()); return o
def rope(name,path,rad,f=3.5,mt='hair'):   # a three-strand plait along a path
    V=[];Q=[];Cc=[];UVs=[]; n=70; sg=10
    for k in range(3):
        ph=k*2*pi/3; c=[]
        for i in range(n+1): t=i/n; p,X,Z=path(t); r=rad(t); a=2*pi*f*t+ph; c.append(np.array(p)+np.array(X)*r*1.15*math.sin(a)+np.array(Z)*r*.62*math.sin(2*a))
        c=np.array(c); T=np.gradient(c,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
        for i in range(n+1):
            t=i/n; X,Z=np.array(path(t)[1]),np.array(path(t)[2]); b=len(V) if i==0 else b
            for j in range(sg): a=2*pi*j/sg; r=rad(t)*.86; V.append(c[i]+(X*math.cos(a)+Z*math.sin(a))*r); Cc.append((*(T[i]*.5+.5),.3+.2*k)); UVs.append((j/sg*5,t))
        Q+=[(b+i*sg+j,b+i*sg+(j+1)%sg,b+(i+1)*sg+(j+1)%sg,b+(i+1)*sg+j) for i in range(n) for j in range(sg)]
    o=make(name,np.array(V),np.array(Q),mt); paint(o,np.array(Cc)); uv=o.data.uv_layers.new(name='UV'); U=np.array(UVs)[np.array(Q).ravel()]; uv.data.foreach_set('uv',U.astype(f4).ravel()); return o
def cat(name,*g): return (np.concatenate([a[0] for a in g]),np.concatenate([a[1] for a in g]))
def mixup(PP,NN):
    bad=((np.abs(PP[:,:,0])<.56)&(PP[:,:,1]<.15)&(PP[:,:,2]>.45)).any(1); PP,NN=PP[~bad],NN[~bad]; i=R_.permutation(len(PP)); return PP[i],NN[i]
def bow(name,c,s=1.):
    b=B(); b.use('ribbon')
    for q in(-1,1):
        for h in(0,1): b.ball((c[0]+q*.20*s,c[1]+.02+h*.03,c[2]+.05*h),.17*s,(1,1,1),14,(1.15,.62,.34),rot(q*(.35+.3*h),'Z')); b.tube([(c[0],c[1],c[2]+.04),(c[0]+q*.10*s,c[1]-.18*s,c[2]+.07),(c[0]+q*.17*s,c[1]-.42*s,c[2]+.03)],[.03,.05*s,.065*s],(1,1,1),8)
    b.ball((c[0],c[1],c[2]+.08),.075*s,(1,1,1),12); return b.obj(name)
def styles(H):
    out=[]; dn=np.array([0,-1.,0]); a3=lambda *v: np.array(v,float)
    top=lambda p: sst(.35,.85,p[:,1])[:,None]
    # side part
    def fl(p,t): x=p[:,0]-.27; s=np.where(x>0,1.,-1.); f=np.stack([s*(.9+.0*x),-.35-.9*(1-top(p)[:,0]),.55*sst(-.2,.5,p[:,2])*(p[:,1]>.3)-.35*(p[:,2]<-.1)],1); return nz(f*top(p)+nz(np.stack([p[:,0]*.1,-1+0*x,-.45+0*x],1))*(1-top(p)))
    p=scalp(2600,H); L=.20+.46*top(p)[:,0]*(1+.25*R_.normal(size=len(p))); fr=(p[:,2]>.35)&(p[:,1]>.5); g=grow(H,p,fl,L,8,np.where(fr,.62,.30)[:,None],.45,(.02,.12),0,.55,None,.55); out.append(ribbons('hair_short',*mixup(*g),.060))
    # just woke up
    def fm(p,t): return nz(np.stack([np.sin(p[:,1]*7+p[:,2]*5)+p[:,0]*.9,.35+np.sin(p[:,0]*8+1)*.6-.8*(p[:,1]<.35),np.cos(p[:,0]*6+p[:,1]*4)*.8+.35*(p[:,2]>.2)],1))
    p=scalp(2600,H); L=(.20+.32*top(p)[:,0])*R_.uniform(.6,1.35,len(p)); g=grow(H,p,fm,L,7,.50,.30,(.03,.17),0,.6,None,.25); out.append(ribbons('hair_messy',*mixup(*g),.060,.45))
    # tight combed hair towards tie points
    def tied(pts,n,part=None):
        p=scalp(n,H); T=np.array(pts); 
        if len(T)==2: tgt=np.where((p[:,0]>0)[:,None],T[0],T[1])
        else: tgt=np.repeat(T,len(p),0)
        P0=[p]; d0=np.linalg.norm(tgt-p,axis=1); sg=9; q=p
        for i in range(sg):
            k=(i+1)/sg; g=H.grad(q); v=tgt-q; v=v-g*(v*g).sum(1,keepdims=True)*(1 if i<sg-2 else 0); q=q+nz(v)*(np.linalg.norm(tgt-q,axis=1,keepdims=True)/(sg-i)); d=H.at(q); g=H.grad(q); q=q+g*np.maximum(.045+.03*np.sin(k*pi)-d,0)[:,None]*(1 if i<sg-1 else .3); P0.append(q)
        PP=np.stack(P0,1); NN=np.stack([H.grad(PP[:,i]) for i in range(sg+1)],1); return PP,NN
    ty=[(.70,-.52,-.50),(-.70,-.52,-.50)]; out.append(ribbons('hair_braids',*mixup(*tied(ty,2100)),.062,.8,.15))
    for s,n in((1,'L'),(-1,'R')):
        pa=lambda t: ((s*(.72+.16*math.sin(t*pi*.8)),-.52-1.95*t,-.50+1.18*float(sst(0,.55,np.array(t)))),(1,0,0),(0,.25,1)); o1=rope('braid'+n,pa,lambda t: .125-.045*t); e=pa(1)[0]; m=90; q=np.array(e)+R_.normal(size=(m,3))*.035; T=nz(np.stack([R_.normal(size=m)*.22,-np.ones(m),R_.normal(size=m)*.22],1)); PP=np.stack([q+T*(.42*k/5)*R_.uniform(.7,1.1,(m,1)) for k in range(6)],1); NN=np.repeat(nz(R_.normal(size=(m,3))*.6+a3(0,0,.6))[:,None],6,1); o2=ribbons('t',PP,NN,.05); out.append(join('braid'+n,o1,o2)); out.append(bow('bow'+n,(e[0],e[1]+.06,e[2]+.06),1.15))
    tp=(0,.42,-1.13); out.append(ribbons('hair_pony',*mixup(*tied([tp],2100)),.062,.8,.15)); m=900; ang=R_.uniform(0,6.28,m); rr=np.sqrt(R_.uniform(0,1,m)); q0=np.array(tp)+np.stack([np.cos(ang)*rr*.10,np.sin(ang)*rr*.10,-.02*rr],1); PP=[q0]; q=q0; t=nz(np.stack([np.cos(ang)*rr*.55,.35+np.sin(ang)*rr*.4,-np.ones(m)],1)); sg=11; L=R_.uniform(1.7,2.3,m)[:,None]/sg
    for i in range(sg): t=nz(t+a3(0,-.42,.03*(i>5))+np.stack([-q[:,0]*.25*(i>4),0*ang,0*ang],1)); q=q+t*L; PP.append(q)
    PP=np.stack(PP,1); NN=nz((PP-PP.mean(0,keepdims=True)).reshape(-1,3)+a3(0,.15,-.12)).reshape(PP.shape); out.append(ribbons('ponytail',PP,NN,.055,.6)); b=B(); b.use('ribbon').tube([(tp[0]+.15*math.cos(a),tp[1]+.15*math.sin(a),tp[2]-.03) for a in [i*2*pi/20 for i in range(20)]],.055,(1,1,1),8,True); out.append(b.obj('scrunchie'))
    # bob with a fringe
    def fb(p,t): f=(p[:,2]>.30)&(p[:,1]>.40); return nz(np.where(f[:,None],np.stack([p[:,0]*.35,-.75+0*p[:,0],.55+0*p[:,0]],1),np.stack([p[:,0]*1.0*(p[:,1]>.3)-.35*p[:,0]*(p[:,1]<-.45),-.9+0*p[:,0],np.where(p[:,1]>.45,p[:,2]*.7,-.05)-.12*(p[:,1]<.3)],1)))
    p=scalp(2700,H); fr=(p[:,2]>.30)&(p[:,1]>.40); Ls=np.where(fr,(p[:,1]-.24)*1.02+.12,np.clip(p[:,1]+1.02,.25,2.2)*1.10); g=grow(H,p,fb,Ls,11,.22,.55,(.03,.17),0,.55,None,.18); out.append(ribbons('hair_bob',*mixup(*g),.066,.9,.15))
    # curls
    fc=lambda p,t: nz(np.stack([p[:,0],p[:,1]*.6-.1,p[:,2]+.1],1)); p=scalp(2300,H); g=grow(H,p,fc,R_.uniform(.60,.95,len(p))*(.6+.4*top(p)[:,0]),13,.8,.15,(.05,.26),1.25,.5); out.append(ribbons('hair_curly',*mixup(*g),.064,.7,.3))
    # Sir: thin on top, combed over; and his moustache
    fs=lambda p,t: nz(np.stack([-.9*top(p)[:,0]+.1*p[:,0],-.55-.4*(1-top(p)[:,0]),-.35+0*p[:,0]],1)); p=scalp(2300,H,lambda p: (R_.uniform(size=len(p))<.35+.65*sst(.80,.50,p[:,1]-.25*np.clip(-p[:,2],0,1)))&(hairline(p)>.10*(p[:,2]>.3))); g=grow(H,p,fs,.22+.40*top(p)[:,0],7,.18,.4,(.015,.06),0,.55,None,.6); out.append(ribbons('hair_sir',*mixup(*g),.042))
    m=420; x=R_.uniform(-.24,.24,m); y=LIP+.115-.5*x*x-.02*np.abs(x)/.24+R_.normal(size=m)*.022; c=np.stack([x,y,np.full(m,1.05)],1)
    for _ in range(14): c[:,2]-=np.clip(H.at(c),-.05,.05)
    fl=lambda p,t: nz(np.stack([np.sign(p[:,0])*(.35+2*np.abs(p[:,0])),-1+0*p[:,0],.1+0*p[:,0]],1)); g=grow(H,c,fl,.13,4,.5,.5,(.018,.045)); out.append(ribbons('moustache',*g,.022,.4))
    return out
def wraps(H):
    out=[]; lo,hi=(-1.55,-2.2,-1.7),(1.55,2.0,1.5); base=head_field(.03,lo,hi); D=base.d.copy(); Pm=np.meshgrid(*base.ax,indexing='ij',sparse=True); X,Y,Z=Pm
    # patka: tight cloth, pleats running to a top knot
    f=F(lo,hi,.03); f.d=smax(D-.075,-(Y-(.40-.55*np.clip((.45-Z)/1.2,0,1)-.10*np.clip(np.abs(X)/.7,0,1)**2)),.05).astype(f4); f.add(lambda P: ell(P,(0,1.24,.16),(.27,.23,.26)),.10); f.mod(lambda P: .016*np.sin((np.arctan2(P[0],P[1]-.1+1e-3))*17+P[2]*2+noise(P,1.6,3)*2)*sst(.2,.5,P[1])+.010*np.sin(P[1]*34+P[0]*6)*(P[1]<.55)); p,q=f.mesh(); out.append(cloth(lean(make('hair_patka',p,q,'cloth2'),7000,None,2,1)))
    # hijab: over the head, round the face, folded under the chin and over the chest
    f=F(lo,hi,.03); f.d=(D-.085).astype(f4); f.add(lambda P: ell(P,(0,-.35,-.25),(.86,.95,.92)),.2); f.add(lambda P: ell(P,(0,-1.45,-.05),(1.12,.72,.98)),.35); f.add(lambda P: ell(P,(0,-1.15,.45),(.60,.42,.48)),.3); f.mod(lambda P: -.060*np.sin(np.arctan2(P[0],-P[1]-.2)*6+P[2]*5+noise(P,1.3,5)*2.4)*sst(-.5,-1.0,P[1])-.036*np.sin((P[2]*7-P[1]*3)+noise(P,1.2,7)*2.6)*sst(-.8,.1,P[1])*(P[2]<.7)); f.sub(lambda P: np.maximum(ell(P,(0,-.12,.95),(.62,.73,.86)),-P[2]+.20),.06); f.d=np.maximum(f.d,-(Y+2.12)).astype(f4); f.sub(lambda P: D*0+np.where(Y<-1.0,capsule(P,(0,-1.0,-.18),(0,-2.6,-.38),.55),D),.02); p,q=f.mesh(); out.append(cloth(lean(make('hair_hijab',p,q,'cloth2'),9000,None,2,1))); return out
