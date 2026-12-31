# The head: one sculpt, with muscles (expressions) and different face shapes stored as moves of the skin.
EYE=(.325,-.03,.635); ER=.176; HW=.176; UP=.080; LO=-.064; LIP=-.555
lipz=lambda x: .905-1.5*x*x
def head_field(vox=.0135,lo=(-1.0,-1.95,-1.25),hi=(1.0,1.3,1.25)):
    h=F(lo,hi,vox); S2=(-1,1)
    h.add(lambda P: ell(P,(0,.33,-.13),(.755,.80,.93)))
    h.add(lambda P: ell(P,(0,.44,.30),(.60,.52,.56)),.25)
    h.add(lambda P: ell(P,(0,-.16,.20),(.625,.70,.63)),.2)
    h.add(lambda P: ell(P,(0,-.50,.28),(.455,.37,.50)),.2)
    h.add(lambda P: ell(P,(0,-.775,.65),(.15,.11,.13)),.16)
    for s in S2:
        h.add(lambda P: ell(P,(s*.44,-.20,.48),(.20,.15,.22)),.2); h.add(lambda P: ell(P,(s*.355,-.40,.50),(.25,.23,.26)),.16)   # cheekbone, cheek
        h.add(lambda P: curve(P,[(s*.14,.17,.775),(s*.33,.215,.72),(s*.52,.14,.57)],[.045,.05,.045]),.12)    # brow bone
        h.sub(lambda P: ell(P,(s*.33,-.04,.90),(.21,.145,.15)),.12)    # socket
        h.sub(lambda P: ell(P,(s*.14,-.01,.89),(.045,.09,.08)),.08)
    h.add(lambda P: ell(P,(0,LIP,.68),(.27,.18,.235)),.13)
    # nose
    h.add(lambda P: curve(P,[(0,.08,.79),(0,-.12,.845),(0,-.27,.935)],[.060,.062,.078]),.09); h.add(lambda P: ell(P,(0,-.295,.95),(.092,.082,.086)),.05)
    for s in S2: h.add(lambda P: ell(P,(s*.096,-.325,.875),(.062,.056,.076)),.045)
    h.add(lambda P: capsule(P,(0,-.33,.945),(0,-.40,.865),.032,.036),.05)
    for s in S2: h.sub(lambda P: ell(P,(s*.050,-.372,.915),(.030,.032,.044)),.022); h.sub(lambda P: curve(P,[(s*.18,-.33,.875),(s*.25,-.46,.845),(s*.29,-.55,.79)],[.004,.008,.002]),.07)
    h.sub(lambda P: capsule(P,(0,-.42,.925),(0,-.48,.945),.010,.014),.045)
    # lips
    for s in S2:
        u=bez((0,LIP+.038,lipz(0)-.012),(s*.10,LIP+.075,lipz(.1)-.008),(s*.205,LIP-.001,lipz(.205)-.015),10); h.add(lambda P: curve(P,u,[.037+.009*math.sin(min(1,i/4)*pi/2)-(.036*(i/9)**1.7) for i in range(10)]),.03)
        l=bez((0,LIP-.068,lipz(0)-.022),(s*.13,LIP-.072,lipz(.13)-.022),(s*.20,LIP-.004,lipz(.20)-.02),10); h.add(lambda P: curve(P,l,[.050-.043*(i/9)**1.8 for i in range(10)]),.03)
    h.sub(lambda P: ell(P,(0,LIP-.15,.885),(.12,.03,.05)),.09)
    # eyeball bed, eyelids and the almond opening
    for s in S2:
        c=(s*EYE[0],EYE[1],EYE[2]); h.add(lambda P: ell(P,c,(ER+.036,)*3),.05)
        h.sub(lambda P: curve(P,[(s*(EYE[0]-.16),.045,.80),(s*(EYE[0]-.05),.105,.832),(s*(EYE[0]+.07),.105,.815),(s*(EYE[0]+.18),.035,.735)],[.004]*4),.03)   # crease
        def op(P):
            x=(P[0]*s-EYE[0])/HW; x2=np.minimum(x*x,1.6); up=UP*(1-x2)*(1+.18*x)+.012*x; lo=LO*(1-x2)*(1+.22*x)+.012*x; y=P[1]-EYE[1]; return np.maximum(np.maximum(y-up,lo-y),EYE[2]+.02-P[2])*.8
        h.sub(op,.006,((c[0],c[1],c[2]+.2),(.26,.22,.26))); h.sub(lambda P: ell(P,c,(ER+.004,)*3),.004,(c,(.24,.24,.24)))
        h.add(lambda P: ell(P,(s*(EYE[0]-HW),EYE[1]-.008,.765),(.022,.018,.03)),.02)
    # mouth: a thin gap and room behind it
    def slit(P):
        x=np.abs(P[0]); y=P[1]-(LIP-.008+.22*x*x-.010*np.cos(x*26)*(x<.12)); return np.maximum(np.maximum(np.abs(y)-.0165,x-.180),.60-P[2])
    h.sub(slit,.004); h.sub(lambda P: ell(P,(0,LIP-.025,.575),(.215,.115,.215)),.01)
    # ears
    for s in S2:
        c=Vector((s*.735,-.10,-.12)); M=(rot(s*.24,'Y')@rot(.16,'X')).to_3x3(); T=lambda x,y,z: tuple(c+M@Vector((s*x,y,z))); R=[[M[i][j] for j in range(3)] for i in range(3)]
        h.add(lambda P: ell(P,T(.0,.02,0),(.045,.26,.165),R),.05); h.sub(lambda P: ell(P,T(.075,.04,.01),(.06,.17,.10),R),.03)
        rim=[T(.045,-.05,.13),T(.05,.10,.155),T(.055,.23,.08),T(.055,.255,-.05),T(.05,.17,-.155),T(.045,0,-.165),T(.04,-.13,-.10),T(.035,-.22,-.02)]; h.add(lambda P: curve(P,rim,[.026,.034,.037,.037,.036,.034,.034,.045]),.02); h.add(lambda P: ell(P,T(.03,-.235,.02),(.04,.065,.06),R),.03)
        h.add(lambda P: curve(P,[T(.055,.15,-.02),T(.065,.06,-.075),T(.055,-.07,-.05)],[.018,.026,.022]),.03); h.add(lambda P: ell(P,T(.05,-.03,.125),(.03,.045,.03),R),.03); h.sub(lambda P: ell(P,T(.05,-.02,.055),(.05,.05,.04),R),.02)
    # neck
    h.add(lambda P: capsule(P,(0,-.55,-.18),(0,-2.4,-.38),.40,.47),.12)
    for s in S2: h.add(lambda P: capsule(P,(s*.50,-.50,-.18),(s*.13,-1.75,.10),.07,.075),.13)
    h.add(lambda P: ell(P,(0,-1.28,.10),(.09,.13,.08)),.12); return h
g3=lambda P,c,r: np.exp(-sum(((P[:,i]-c[i])/r[i])**2 for i in range(3)))
sst=lambda a,b,x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def both(f): return lambda P: f(P,1)+f(P,-1)
def push(c,r,d): return both(lambda P,s: g3(P,(s*c[0],c[1],c[2]),r)[:,None]*np.array([s*d[0],d[1],d[2]]))
plus=lambda *f: (lambda P: sum(q(P) for q in f))
lipline=lambda P: LIP-.008+.22*P[:,0]**2-.010*np.cos(P[:,0]*26)*(np.abs(P[:,0])<.12)
def under(P): return np.where(P[:,1]<lipline(P),1.,0.)
def jaw(P,a=.30):
    w=under(P)*sst(-.02,.30,P[:,2])*sst(-1.10,-.88,P[:,1])*np.where(P[:,1]<LIP+.05,1,sst(-.33,-.53,P[:,1])); side=np.clip(np.abs(P[:,0])/.225,0,1); w=w*np.where((P[:,1]>-.69)&(P[:,2]>.66),1-.92*side**2.4,1); y,z=P[:,1]+.30,P[:,2]+.02; c,s=math.cos(a),math.sin(a); return np.stack([0*y,(y*c-z*s-y),(y*s+z*c-z)],1)*w[:,None]
def lid(P,up=True,amt=1.):   # turn the lid around the eyeball
    o=np.zeros_like(P)
    for s in(-1,1):
        q=P-np.array([s*EYE[0],EYE[1],EYE[2]]); x=np.clip(q[:,0]*s/HW,-1.3,1.3); r=np.linalg.norm(q,axis=1); near=sst(.34,.23,r)*sst(1.25,.95,np.abs(x))*(q[:,2]>0)
        eu=UP*(1-x*x)*(1+.18*x)+.012*x; el=LO*(1-x*x)*(1+.22*x)+.012*x; seam=el*.80+eu*.20
        if up: w=near*sst(.15,.012,q[:,1]-eu)*(q[:,1]>eu-.03); go=(seam-eu)
        else: w=near*sst(-.11,-.008,q[:,1]-el)*(q[:,1]<el+.03); go=(seam-el)
        y=q[:,1]+(go*1.30 if up else go)*amt*w; R=np.maximum(np.sqrt(q[:,1]**2+q[:,2]**2),1e-4); R2=np.maximum(R,np.sqrt(np.maximum((ER+.018)**2-q[:,0]**2,0))); z=np.sqrt(np.maximum(R2**2-y*y,0)); z=np.where(w>0,np.maximum(z,0),q[:,2]); k=(w>0)[:,None]; o+=np.where(k,np.stack([0*y,y-q[:,1],(z-q[:,2])*np.clip(w*4,0,1)],1),0)
    return o
scale=lambda c,r,k: (lambda P: g3(P,c,r)[:,None]*(P-np.array(c))*np.array(k))
def scale2(c,r,k): return both(lambda P,s: g3(P,(s*c[0],c[1],c[2]),r)[:,None]*(P-np.array([s*c[0],c[1],c[2]]))*np.array(k))
MORPH={
 'blink': lambda P: lid(P,True), 'squint': plus(lambda P: lid(P,False,.75),push((.34,-.22,.72),(.2,.12,.25),(0,.035,.02))),
 'open': jaw, 'smile': plus(push((.225,LIP-.005,.80),(.13,.11,.2),(.075,.085,-.055)),push((.36,-.34,.68),(.17,.16,.25),(.02,.045,.05)),lambda P: g3(P,(0,LIP,.91),(.16,.10,.15))[:,None]*np.array([0,-.012,-.03])),
 'frown': plus(push((.225,LIP-.005,.80),(.12,.10,.2),(-.005,-.075,-.01)),lambda P: g3(P,(0,LIP-.06,.91),(.13,.07,.15))[:,None]*np.array([0,.022,.02])),
 'pucker': plus(push((.20,LIP,.84),(.13,.13,.2),(-.085,0,.06)),lambda P: g3(P,(0,LIP-.01,.91),(.16,.12,.15))[:,None]*np.array([0,0,.055])),
 'browUp': push((.32,.22,.74),(.30,.17,.3),(0,.085,.012)), 'browIn': push((.15,.17,.80),(.15,.15,.25),(-.03,-.075,.02)), 'browSad': plus(push((.12,.18,.80),(.13,.14,.25),(-.01,.075,.01)),push((.48,.16,.62),(.14,.13,.25),(0,-.035,0))),
 'puff': push((.40,-.50,.60),(.17,.18,.3),(.09,0,.06)), 'smirk': lambda P: g3(P,(.225,LIP-.005,.80),(.13,.11,.2))[:,None]*np.array([.06,.075,-.04]),
 # face shapes
 'round': plus(push((.50,-.45,.35),(.32,.34,.5),(.10,-.01,.03)),lambda P: g3(P,(0,-.9,.6),(.4,.2,.4))[:,None]*np.array([0,.05,-.01])),
 'long': lambda P: np.stack([-P[:,0]*.07*sst(.1,-.6,P[:,1])*sst(-1.3,-.95,P[:,1]),sst(-.05,-.85,P[:,1])*sst(-1.5,-.95,P[:,1])*-.13,0*P[:,0]],1),
 'broad': plus(scale((0,-.35,.93),(.17,.13,.2),(.32,.05,-.10)),scale((0,LIP-.01,.89),(.24,.13,.2),(.10,.24,.05)),push((.52,-.72,.25),(.22,.22,.45),(.07,-.02,.02))),
 'fine': plus(scale((0,-.34,.93),(.17,.15,.2),(-.18,-.02,.10)),scale2((.31,0,.72),(.2,.16,.25),(.10,.13,.0)),push((.40,-.70,.45),(.25,.25,.4),(-.06,0,-.01))),
 'old': plus(push((.33,-.62,.66),(.16,.18,.25),(.045,-.075,.0)),push((.30,-.17,.80),(.13,.05,.2),(0,-.018,.035)),scale((0,-.32,.95),(.18,.2,.25),(.20,.12,.20)),push((.45,-.05,.45),(.2,.3,.35),(-.035,0,-.02)),scale((0,LIP-.01,.89),(.22,.1,.2),(.05,-.25,-.02)),lambda P: g3(P,(0,-.92,.45),(.3,.2,.35))[:,None]*np.array([0,-.06,.01]))}
def head_paint(o):
    P=xyz(o); n=len(P); ao=occl(o,26,.42); lips=np.full(n,9.)
    for s in(-1,1):
        u=bez((0,LIP+.038,lipz(0)-.012),(s*.10,LIP+.075,lipz(.1)-.008),(s*.205,LIP-.001,lipz(.205)-.015),10); l=bez((0,LIP-.068,lipz(0)-.022),(s*.13,LIP-.072,lipz(.13)-.022),(s*.20,LIP-.004,lipz(.20)-.02),10); Q=[P[:,i] for i in range(3)]
        lips=np.minimum(lips,curve(Q,u,[.037+.009*math.sin(min(1,i/4)*pi/2)-(.036*(i/9)**1.7) for i in range(10)])); lips=np.minimum(lips,curve(Q,l,[.050-.043*(i/9)**1.8 for i in range(10)]))
    lip=sst(.012,-.004,lips)*(P[:,2]>.67); red=np.clip(.9*g3(P,(.38,-.33,.7),(.2,.17,.3))+.9*g3(P,(-.38,-.33,.7),(.2,.17,.3))+.9*g3(P,(0,-.33,1.),(.11,.10,.13))+.8*sst(.70,.80,np.abs(P[:,0]))+.35*g3(P,(0,-.86,.75),(.15,.12,.2)),0,1)
    paint(o,np.stack([lip,red,ao,np.ones(n)],1)); return P,ao
def build_head(name,tris,vox=.0135,fld=None):
    h=fld or head_field(vox); p,f=h.mesh(); ly=p[:,1]-(LIP-.008+.22*p[:,0]**2-.010*np.cos(p[:,0]*26)*(np.abs(p[:,0])<.12)); sl=(p[:,2]>.55)*(np.abs(ly)<.09)*sst(.27,.19,np.abs(p[:,0]))*np.exp(-(ly/.045)**2); p=p.copy(); p[:,1]-=np.sign(ly)*sl*.0125   # let the lips meet
    o=make(name,p,f,'skin'); w=lambda P: np.clip(1.0*g3(P,(.31,0,.75),(.30,.24,.35))+1.0*g3(P,(-.31,0,.75),(.30,.24,.35))+1.1*g3(P,(0,-.6,.9),(.36,.2,.35))+.8*g3(P,(0,-.33,.95),(.2,.2,.3))+1.*sst(.64,.72,np.abs(P[:,0]))+.32*(P[:,2]>.0)*(P[:,1]>-1),0,1); o=lean(o,tris,w,1.6,2); return o,h

def lashes():   # a dark fringe on the upper lid, and a finer one below
    V=[];Q=[]
    for s in(-1,1):
        for up in(1,0):
            n=22; b=len(V)
            for i in range(n+1):
                x=-1.0+2.06*i/n; x2=min(x*x,1); e=(UP if up else LO)*(1-x2)*(1+(.18 if up else .22)*x)+.012*x; R=ER+.034; z=math.sqrt(max(R*R-(x*HW)**2-e*e,0)); p=np.array([s*(EYE[0]+x*HW),EYE[1]+e,EYE[2]+z]); L=(.012+.026*max(0,x)**1.5*(1-max(0,x-.8)*3)+.004*(i%2)) if up else .005; d=np.array([s*x*.5,.45 if up else -.7,.75]); d/=np.linalg.norm(d); V+=[p-d*.008+np.array([0,.004 if up else -.002,0]),p+d*L]
            Q+=[(b+2*i,b+2*i+1,b+2*i+3,b+2*i+2) for i in range(n)]
    o=make('lash',np.array(V),np.array(Q),'lash'); keys(o,{k:v for k,v in MORPH.items()}); return o
def mouth():
    b=B(); w=lin('F1E9DA'); g=lin('8E3B3A'); n=12
    for i in range(8):   # upper and lower teeth along the arch
        x=(i-3.5)*.049; z=.785-3.1*x*x; h=.040 if 2<i<5 else .034; b.use('teeth').ball((x,LIP+.020,z),.033,w,14,(1.0,h/.033,.42)); b.ball((x*.86,LIP-.088,z-.026),.029,w,12,(1.0,1.05,.42))
    b.use('gum').tube([(x,LIP+.075,.755-3.1*x*x) for x in np.linspace(-.19,.19,10)],.03,g,8); b.tube([(x,LIP-.115,.735-3.1*x*x) for x in np.linspace(-.17,.17,10)],.028,g,8); b.use('gum').ball((0,LIP-.10,.60),.13,lin('B0524F'),16,(1,.32,1.15)); o=b.obj('mouth')
    keys(o,{'open':lambda P: np.where((P[:,1]<LIP-.045)[:,None],jaw(np.stack([P[:,0]*0,np.full(len(P),LIP-.12),np.full(len(P),.72)],1))[:]*1.0,0)}); return o
