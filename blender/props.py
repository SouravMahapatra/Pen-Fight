# Pens, pencil box, students, hand and everything loose in the classroom.  -- ROOT pens|kids|things [previewdir]
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit.py')).read())
W=(1,1,1); black=lin('1B1C20'); steel=lin('C9CDD2'); gold=lin('D9A441'); O=[]
XZ=rot(-pi/2,'Z')   # turns a shape built up local y into one lying along +x
def clip(b,x0,x1,r,c,w=.055,m='metal'):
    b.use(m); b.at(tr(0,r+.035,0)); b.box(x0,x1,0,.03,-w,w,c); b.at(Matrix()); b.box(x1-.05,x1,r-.02,r+.05,-w,w,c); b.ball((x0+.03,r+.03,0),.05,c,10)
def pens():
    # each pen lies along x, nib towards +x, centred on its middle
    b=B(); blue=lin('1E4FB4')   # ballpoint
    b.at(XZ@tr(0,0,0)); b.use('clear').lathe([(.088,-.93,lin('DDE8F2')),(.092,-.9,lin('DDE8F2')),(.092,.62,lin('DDE8F2')),(.085,.66,lin('DDE8F2'))],6); b.use('ink').lathe([(.03,-.8,blue),(.03,.6,blue)],8); b.use('metal').lathe([(.03,.6,steel),(.028,.86,steel)],8)
    b.use('plastic').lathe([(.08,-1.0,blue),(.094,-.98,blue),(.094,-.88,blue),(.07,-.87,blue)],16); b.lathe([(.10,.18,blue),(.112,.2,blue),(.112,.86,blue),(.1,.95,blue),(.06,1.0,blue)],20); b.at(Matrix()); clip(b,.22,.95-.1,.112,blue,.045,'plastic'); O.append(b.obj('pen_ball',angle=.6))
    b=B(); v=lin('7A35C9'); p2=lin('F07FC4')   # gel
    b.at(XZ); b.use('glitter').lathe([(.05,-1.05,v),(.072,-1.03,v),(.078,-.6,v),(.078,.4,v)],18); b.use('rubber').lathe([(.08,.38,p2)]+[(.086+(.008 if i%2 else 0),.4+i*.035,p2) for i in range(12)]+[(.08,.82,p2)],18); b.use('metal').lathe([(.07,.82,steel),(.03,.98,steel),(.012,1.05,steel)],16); b.use('plastic').lathe([(.03,-1.12,p2),(.04,-1.11,p2),(.04,-1.04,p2)],12); b.at(Matrix()); clip(b,-.98,-.42,.074,p2,.04,'plastic')
    b.use('plastic'); b.ball((-1.2,0,0),.1,p2,14,(1,1,1)); [b.ball((-1.2+.11*math.cos(a),.11*math.sin(a),0),.06,p2,10) for a in [i*2*pi/5 for i in range(5)]]; O.append(b.obj('pen_gel',angle=.6))
    b=B(); mar=lin('5A1420')   # fountain
    b.at(XZ); b.use('lacquer').lathe([(.03,-1.02,mar),(.09,-1.0,mar),(.118,-.86,mar),(.132,-.3,mar),(.132,.1,mar)],24); b.lathe([(.146,.1,mar),(.15,.14,mar),(.146,.86,mar),(.12,.98,mar),(.05,1.03,mar)],24)
    b.use('gold'); [b.lathe([(r,x,gold),(r+.012,x+.012,gold),(r+.012,x+w-.012,gold),(r,x+w,gold)],24) for r,x,w in((.146,.08,.1),(.146,.24,.03),(.128,-.88,.05))]; b.at(Matrix()); clip(b,.2,.88,.148,gold,.04,'gold'); b.ball((1.03,0,0),.045,gold,12); O.append(b.obj('pen_fountain',angle=.6))
    b=B(); wh=lin('F4F2EC'); sky=lin('2E86D0')   # four-colour clicker
    b.at(XZ); b.use('plastic').lathe([(.10,-.92,wh),(.135,-.9,wh),(.14,-.1,wh)],24); b.lathe([(.14,-.1,sky),(.138,.55,sky),(.115,.72,sky),(.06,.86,sky)],24); b.use('metal').lathe([(.05,.86,steel),(.02,.98,steel)],12); b.use('plastic').lathe([(.05,-1.02,wh),(.07,-1.0,wh),(.07,-.92,wh)],16)
    for i,h in enumerate(('D7263D','1E4FB4','1F9D55','1B1C20')): a=.6+i*pi/2; b.at(XZ@rot(a,'Y')); b.box(-.03,.03,-.84,-.62,.12,.185,lin(h))
    b.at(Matrix()); O.append(b.obj('pen_click',angle=.6))
    b=B(); neon=lin('D8F228'); dk=lin('23262B')   # highlighter
    b.at(XZ@sc(1,1,.82)); b.use('neon').lathe([(.13,-.86,neon),(.165,-.83,neon),(.17,.2,neon)],24); b.use('plastic').lathe([(.172,.18,dk),(.18,.21,dk),(.17,.74,dk),(.14,.84,dk)],24); b.lathe([(.12,-.9,dk),(.15,-.88,dk),(.15,-.83,dk)],20); b.at(Matrix()); b.use('plastic'); b.at(tr(0,.2,0)); b.box(.0,.7,0,.035,-.06,.06,dk); b.at(Matrix()); b.box(.66,.72,.12,.235,-.06,.06,dk); O.append(b.obj('pen_marker',angle=.6))
    b=B(); red=lin('C6262E'); wd=lin('E3B77C')   # pencil
    b.at(XZ); b.use('lacquer').lathe([(.082,-.74,red),(.082,.62,red)],6); b.lathe([(.0835,-.6,black),(.0835,-.56,black)],6); b.use('wood').lathe([(.082,.62,wd),(.022,.9,wd)],24,lambda a,y: 1); b.use('graphite').lathe([(.023,.89,black),(.004,.985,black)],12); b.use('metal').lathe([(.084,-.92,gold),(.088,-.9,gold),(.08,-.87,gold),(.088,-.84,gold),(.08,-.81,gold),(.088,-.78,gold),(.084,-.73,gold)],20); b.use('rubber').lathe([(.06,-1.03,lin('EE8C93')),(.078,-1.0,lin('EE8C93')),(.08,-.92,lin('EE8C93'))],16); b.at(Matrix()); O.append(b.obj('pen_pencil',angle=.5))
    # the tin: base with six felt grooves, hinged lid (origin on the hinge)
    b=B(); tin=lin('E9A324'); tn2=lin('C23B2A'); ins=lin('E7E4DA'); w,d,h=1.62,1.5,.42
    b.use('tin'); b.box(-w,w,0,.05,-d,d,tin); [b.box(*q,tin) for q in((-w,-w+.05,0,h,-d,d),(w-.05,w,0,h,-d,d),(-w,w,0,h,-d,-d+.05),(-w,w,0,h,d-.05,d))]; O.append(b.obj('box_base',bevel=.03))
    b=B(); b.use('felt'); g=[]; N=60; vs=[];fs=[]; f=lin('27466E')
    for i in range(N+1): z=-d+.06+(2*d-.12)*i/N; y=.2-.1*max(0,math.cos((z/(d-.02))*3*2*pi/2+pi*0+pi*0))**1.2 if abs(z)<d-.06 else .2; y=.2-.11*(.5-.5*math.cos((i/N)*6*2*pi)); vs+=[(-w+.05,y,z),(w-.05,y,z)]
    for i in range(N): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    b.add(vs,fs,f); O.append(b.obj('box_tray'))
    b=B(); b.use('tin'); b.box(-w-.02,w+.02,.0,.05,0,2*d+.04,tin); [b.box(*q,tin) for q in((-w-.02,-w+.03,-.16,.05,0,2*d+.04),(w-.03,w+.02,-.16,.05,0,2*d+.04),(-w,w,-.16,.05,2*d-.01,2*d+.04))]; O.append(b.obj('box_lid',bevel=.03))
    b=B(); b.use('metal'); b.at(tr(0,0,0)@XZ); b.lathe([(.045,-1.3,steel),(.045,1.3,steel)],10); b.at(Matrix()); O.append(b.obj('box_hinge')); export('pens',O)
def torso(b,g=0):   # one smooth barrel from shoulders to waist
    for i in range(34): t=i/33; y=.62-3.3*t; w=(1.0+.62*min(1,t*5)**.6 if t<.2 else 1.62+.16*t); d=(.72+.34*min(1,t*4)**.7)+.16*t; b.ball((0,y,.03*t),1,W,30,(w+g,.34,d+g))
def kids():
    HR=(1.86,1.9,1.74)
    # head: soft egg with cheeks, ears and a small nose. Face features are painted by the game's shader.
    b=B(); b.use('skin'); b.ball((0,0,0),1,W,40,HR); b.ball((0,-.62,.28),1,W,32,(1.46,1.12,1.3)); [b.ball((s*.92,-.62,.78),.62,W,20) for s in(-1,1)]; [b.ball((s*1.86,-.2,-.05),.4,W,18,(.5,1,.8)) for s in(-1,1)]; b.ball((0,-.36,1.74),.2,W,16,(1.1,.85,.8)); b.limb([(0,-1.3,-.1),(0,-2.3,-.15)],[.62,.62],W,.1)
    O.append(b.fuse('head',.07,9,.42)); 
    b=B(); b.use('eye'); b.ball((0,0,0),1,W,32,(.35,.44,.2)); O.append(b.obj('eye'))
    # hair: a cap that leaves the face open, plus locks
    def cap(b,up=.3,back=.34,r=1.99,low=0): b.ball((0,up,-back),r,W,36,(.98,1.0,.94)); b.ball((0,-.35+low,-.75),1.72,W,30,(1.0,1.0,.78))
    def lock(b,p,r): b.limb(p,r,W,.07)
    hv=dict(voxel=.06,smooth=3,ratio=.3)
    b=B(); b.use('hair'); cap(b)
    for i in range(8): t=i/7; lock(b,[(-1.0+.25*t,2.0-.2*t,.35+.35*t),(-.75+1.75*t,1.86-.3*t*t,1.0+.12*math.sin(t*pi)-.25*t),(-1.05+2.75*t,1.12+.12*math.sin(t*9)-.35*t*t,1.42+.22*math.sin(t*pi)-.75*t*t)],[.3,.34,.1])
    [lock(b,[(s*1.78,.6,.1),(s*1.92,-.15,.3)],[.3,.1]) for s in(-1,1)]; O.append(b.fuse('hair_short',**hv))
    b=B(); b.use('hair'); cap(b,.26,.36)
    for i in range(46):
        a=rnd.uniform(-2.7,2.7)+pi; e=rnd.uniform(.12,1.45); d=Vector((math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)))
        if d.z>.62 and d.y<.5: continue
        p=Vector((0,.25,-.25))+d*1.75; q=p+(d+Vector((rnd.uniform(-.35,.35),.45,rnd.uniform(-.1,.4))))*rnd.uniform(.45,.7); lock(b,[tuple(p),tuple(q)],[.4,.07])
    for x in(-1.1,-.55,0,.5,1.05): lock(b,[(x*.8,1.8,.8),(x+.12,1.35,1.52),(x+.3,.98,1.62-.25*x*x)],[.4,.28,.07])
    O.append(b.fuse('hair_messy',**hv))
    def parted(b):
        cap(b,.24,.3,2.0)
        for s in(-1,1): lock(b,[(s*.12,2.1,.45),(s*.85,1.62,1.2),(s*1.62,.72,.92),(s*1.86,-.1,.35)],[.36,.42,.36,.2])
    b=B(); b.use('hair'); parted(b)
    for s in(-1,1):
        for i in range(8): t=i/7; b.ball((s*(1.75+.42*math.sin(t*1.7)),-.55-2.25*t,-.15+.55*t),.42-.13*t,W,16,(1,.86,1))
        lock(b,[(s*2.17,-2.95,.42),(s*2.2,-3.35,.5)],[.26,.12])
    h1=b.fuse('hair_braids',**hv); O.append(h1)
    b=B(); b.use('ribbon')
    for s in(-1,1):
        for q in(-1,1): b.ball((s*2.16+q*.42,-2.72,.55),.34,W,16,(1.15,.8,.42),rot(q*.45,'Z')); b.limb([(s*2.16,-2.75,.6),(s*2.16+q*.3,-3.35,.66)],[.12,.16],W,.06)
        b.ball((s*2.16,-2.74,.66),.17,W,12)
    O.append(b.fuse('hair_braids_ribbon',.045,2,.4))
    b=B(); b.use('hair'); cap(b,.28,.3,1.99); [lock(b,[(x*.5,2.1,.5),(x,1.5,1.25),(x*1.45,.8,.9)],[.35,.32,.14]) for x in(-1,-.4,.4,1)]; lock(b,[(0,1.3,-2.0),(0,1.35,-2.75),(.1,.2,-3.2),(.2,-1.2,-3.0),(.25,-2.0,-2.7)],[.42,.62,.6,.42,.08]); O.append(b.fuse('hair_pony',**hv))
    b=B(); b.use('ribbon'); b.tube([(.5*math.cos(a),1.36+.5*math.sin(a),-2.22) for a in [i*2*pi/20 for i in range(20)]],.17,W,10,True); O.append(b.obj('hair_pony_ribbon'))
    b=B(); b.use('hair'); cap(b,.24,.3,2.04)
    for s in(-1,1): lock(b,[(s*1.75,.8,.35),(s*2.0,-.4,.35),(s*1.8,-1.5,.5)],[.45,.5,.34]); lock(b,[(s*1.6,.8,-.6),(s*1.75,-.6,-.7),(s*1.5,-1.55,-.6)],[.5,.6,.45])
    lock(b,[(0,.4,-1.7),(0,-1.5,-1.45)],[.8,.6]); [lock(b,[(x,1.75,.95),(x*1.06,1.2,1.6-.2*x*x),(x*1.08,.78,1.74-.27*x*x)],[.36,.27,.2]) for x in(-1.25,-.85,-.42,0,.42,.85,1.25)]; O.append(b.fuse('hair_bob',**hv))
    b=B(); b.use('hair'); cap(b,.3,.36,1.95)
    for i in range(150):
        y=1-2*(i+.5)/150; r=math.sqrt(1-y*y); a=i*2.39996; d=Vector((r*math.cos(a),y,r*math.sin(a)))
        if (d.z>.52 and d.y<.52) or d.y<-.42: continue
        b.ball(tuple(Vector((0,.3,-.22))+Vector((d.x*2.02,d.y*2.0,d.z*1.9))),rnd.uniform(.36,.5),W,12)
    O.append(b.fuse('hair_curly',voxel=.07,smooth=1,ratio=.3))
    b=B(); b.use('cloth2'); b.ball((0,.42,-.22),2.0,W,40,(.99,.98,.98)); b.ball((0,-.1,-.7),1.75,W,30,(1.03,.8,.8)); b.ball((0,2.38,.35),.56,W,20,(1,.85,1)); [b.limb([(0,2.0,.45),(s*.95,1.65,1.12),(s*1.7,.95,.7),(s*1.85,.35,-.3)],[.2,.17,.15,.1],W,.05) for s in(-1,1)]; O.append(b.fuse('hair_patka',.06,3,.35))
    b=B(); b.use('cloth2'); b.ball((0,.2,-.3),2.12,W,40,(.98,1.0,.98)); b.ball((0,-1.0,-.35),1.95,W,30,(1.05,1,.95))
    b.tube([(1.72*math.sin(a),.02+1.62*math.cos(a)-.18,1.02-.25*abs(math.sin(a))-.22*math.cos(a)) for a in [i*2*pi/40 for i in range(40)]],.3,W,14,True); b.limb([(0,-1.95,.95),(0,-2.7,1.0)],[.75,1.1],W,.1); b.ball((0,-2.7,.05),1.0,W,24,(2.0,.75,1.45)); O.append(b.fuse('hair_hijab',.07,5,.35))
    # things to wear on the face
    b=B(); b.use('frame'); [b.tube([(s*.68+.56*math.cos(a),-.1+.52*math.sin(a),1.86-.10*abs(s*.68+.56*math.cos(a))**2*.55) for a in [i*2*pi/32 for i in range(32)]],.06,W,8,True) for s in(-1,1)]; b.tube([(-.14,-.02,1.93),(0,.06,1.98),(.14,-.02,1.93)],.055,W,8); [b.tube([(s*1.22,0,1.72),(s*1.78,.02,.95),(s*1.9,-.05,.0)],.05,W,8) for s in(-1,1)]; O.append(b.obj('glasses'))
    b=B(); b.use('hair'); [b.limb([(0,-.72,1.72),(s*.42,-.74,1.68),(s*.92,-.62,1.42)],[.17,.2,.05],W,.05) for s in(-1,1)]; O.append(b.fuse('moustache',.04,2,.5))
    # body, sitting: shirt, collar, buttons, pocket. Arms separate, with their origin at the shoulder.
    b=B(); b.use('shirt'); torso(b); O.append(b.fuse('body',.07,7,.3))
    b=B(); b.use('shirt'); [b.add([(0,.66,.98),(s*.72,.92,.66),(s*.98,.52,.92),(s*.36,.12,1.16)],[(0,1,2,3),(3,2,1,0)],W) for s in(-1,1)]; O.append(b.obj('collar',smooth=False))
    b=B(); b.use('btn'); [b.ball((0,y,z),.075,W,10,(1,1,.5)) for y,z in((-.35,1.13),(-1.0,1.18),(-1.65,1.24))]; O.append(b.obj('buttons'))
    b=B(); b.use('tie'); b.ball((0,.42,1.08),.2,W,14,(1,.85,.6)); b.add([(-.12,.32,1.13),(.12,.32,1.13),(.3,-1.55,1.32),(0,-1.9,1.34),(-.3,-1.55,1.32),(-.1,.32,1.06),(.1,.32,1.06)],[(0,4,3,2,1)],W); O.append(b.obj('tie',smooth=False))
    b=B(); b.use('vest'); torso(b,.07); O.append(b.fuse('vest',.07,7,.3))
    b=B(); b.use('pants'); b.ball((0,-3.1,.1),1,W,24,(1.85,.95,1.35)); [b.limb([(s*.85,-3.2,.3),(s*.95,-3.2,2.6),(s*.95,-6.2,2.7)],[.85,.68,.45],W,.12) for s in(-1,1)]; O.append(b.fuse('legs_sit',.1,5,.25))
    b=B(); b.use('pants'); b.ball((0,-2.9,.0),1,W,24,(1.75,1.1,1.2)); [b.limb([(s*.8,-3.2,0),(s*.8,-8.7,0)],[.86,.6],W,.12) for s in(-1,1)]; O.append(b.fuse('legs_stand',.1,5,.25)); b=B(); b.use('shoe'); [b.ball((s*.8,-9.05,.3),.66,W,18,(.95,.6,1.55)) for s in(-1,1)]; O.append(b.obj('shoes'))
    for s,n in((1,'L'),(-1,'R')):   # resting on the desk: elbow out, hand forward
        b=B(); b.use('shirt'); b.limb([(0,0,0),(s*.42,-1.15,.55),(s*.38,-1.42,1.0)],[.56,.5,.52],W); O.append(b.fuse('sleeve'+n,.06,5,.35))
        b=B(); b.use('skin'); b.limb([(s*.36,-1.4,.9),(-s*.15,-1.5,2.35)],[.36,.29],W); b.ball((-s*.24,-1.5,2.75),.42,W,18,(1,.72,1.1)); [b.limb([(-s*.24+q*.2,-1.5,3.0),(-s*.24+q*.26,-1.58,3.42-abs(q)*.12)],[.15,.12],W,.04) for q in(-1.2,-.4,.4,1.2)]; O.append(b.fuse('arm'+n,.045,4,.35))
    # your flicking hand. Origin at the fingertip that meets the pen; index finger pivots at its knuckle.
    b=B(); b.use('skin'); b.ball((.05,.62,1.75),.62,W,24,(.92,.62,1.0)); b.limb([(.05,.72,2.2),(.1,.95,3.4)],[.46,.42],W)
    for i,x in enumerate((.32,.62,.88)): z=1.15+i*.12; b.limb([(x*.9,.72,1.45+i*.08),(x+.02,.58,.85+i*.13),(x-.02,.22,.86+i*.13),(x-.04,.2,1.2+i*.12)],[.2,.185,.17,.15],W,.04)
    b.limb([(-.42,.6,1.75),(-.52,.4,1.15),(-.24,.27,.68)],[.24,.2,.155],W,.04); O.append(b.fuse('hand',.034,4,.4))
    b=B(); b.use('skin'); b.limb([(0,0,0),(0,.13,-.55),(0,-.2,-.98)],[.2,.185,.15],W,.03); i1=b.fuse('finger',.03,4,.45); O.append(i1); b=B(); b.use('nail'); b.ball((0,-.09,-1.06),.1,W,14,(1,1.2,.45),rot(.45,'X')); O.append(b.obj('nail'))
    b=B(); b.use('shirt'); b.limb([(.1,.95,3.3),(.3,1.5,6.5)],[.62,.95],W,.1); O.append(b.fuse('cuff',.07,3,.35)); export('kids',O)
def things():
    def add(b,n,**k): O.append(b.obj(n,**k))
    wood_=lin('A8683A'); iron=lin('39454A'); red=lin('C6262E')
    b=B(1); b.use('desk'); b.box(-6,6,-.45,0,-3.1,3.1,wood_); add(b,'desk_top',bevel=.09)
    b=B(1); b.use('wood'); b.box(-5.6,5.6,-2.4,-2.15,-2.6,2.5,lin('6A3D20')); b.box(-5.6,5.6,-2.4,-.45,-2.9,-2.7,wood_); b.box(-5.7,5.7,-1.0,-.45,2.55,2.75,wood_); b.use('iron'); [b.box(s*5.3-.17,s*5.3+.17,-7.4,-.45,z-.17,z+.17,iron) for s in(-1,1) for z in(-2.4,2.4)]; add(b,'desk_frame',bevel=.03)
    b=B(); b.use('rubber'); b.box(-.42,.42,0,.24,-.24,.24,lin('F6F3EC')); b.use('plastic'); b.box(-.44,.12,-.005,.25,-.25,.25,lin('2C64B8')); add(b,'eraser',bevel=.035)
    b=B(); b.use('plastic'); b.box(-.26,.26,0,.24,-.17,.17,lin('E2572B')); b.use('metal'); b.at(tr(0,.24,0)@rot(.12,'Z')); b.box(-.2,.2,0,.02,-.12,.12,steel); b.lathe([(.035,.02,steel),(.035,.035,steel)],12); b.at(tr(.26,.12,0)@XZ); b.lathe([(.085,-.0,black),(.085,.012,black)],16); add(b,'sharpener',bevel=.02)
    b=B(); b.use('paper'); [b.ball((rnd.uniform(-.1,.1),.3+rnd.uniform(-.06,.06),rnd.uniform(-.1,.1)),.3,lin('F7F6F0'),7,(rnd.uniform(.8,1.1),rnd.uniform(.7,1),rnd.uniform(.8,1.1)),rot(rnd.uniform(0,3),'X')) for _ in range(4)]; add(b,'crumple',smooth=False)
    b=B(); b.use('paper'); w=lin('F9F8F3'); b.add([(0,0,-1.1),(0,-.32,.85),(.07,.02,.85),(.8,.1,.85),(-.07,.02,.85),(-.8,.1,.85)],[(0,2,3),(3,2,0),(0,5,4),(4,5,0),(0,1,2),(2,1,0),(0,4,1),(1,4,0)],w); add(b,'plane',smooth=False)
    b=B(4); b.use('paper'); b.box(-.98,.98,.02,.2,-1.28,1.28,lin('F5F2E8')); b.use('cover'); b.box(-1.02,1.02,0,.02,-1.32,1.32,lin('A9763F')); b.box(-1.02,1.02,.2,.225,-1.32,1.32,lin('A9763F')); b.box(-1.04,-1.0,0,.225,-1.32,1.32,lin('8E6031')); add(b,'notebook',bevel=.012)
    b=B(); b.use('steel'); b.lathe([(.86,0,steel),(.92,.03,steel),(.92,.52,steel),(.88,.55,steel),(.86,.52,steel),(.86,.06,steel)],40,cap=False); b.lathe([(.86,.02,steel),(.86,.05,steel)],40); add(b,'tiffin',angle=.6)
    b=B(); b.use('steel'); b.lathe([(.95,-.1,steel),(.97,0,steel),(.95,.07,steel),(.8,.1,steel),(.3,.12,steel),(.28,.17,steel),(.01,.18,steel)],40); add(b,'tiffin_lid',angle=.6)
    b=B(); b.use('food')
    for x,z,a in((-.3,.2,0),(.34,.18,1.3),(0,-.36,2.5)):
        c=[lin('C9832F'),lin('E0A24A')]; b.at(tr(x,.08,z)@rot(a,'Y')); b.add([(-.42,0,.3),(.42,0,.3),(0,0,-.42),(0,.5,.0)],[(0,1,3),(1,2,3),(2,0,3),(2,1,0)],c[0]); b.at(Matrix())
    add(b,'samosa',bevel=.09)
    b=B(); b.use('bottle'); c=lin('2FA6C9'); b.lathe([(.5,0,c),(.56,.05,c),(.56,1.5,c),(.5,1.75,c),(.3,1.95,c),(.28,2.1,c)],32); b.use('plastic'); b.lathe([(.33,2.05,red),(.35,2.08,red),(.35,2.45,red),(.3,2.5,red)],24); b.tube([(-.3,2.3,0),(-.42,2.75,0),(0,3.0,0),(.42,2.75,0),(.3,2.3,0)],.06,red,8); add(b,'bottle',angle=.6)
    b=B(); b.use('glass'); c=lin('BFD3DC'); b.lathe([(.4,0,c),(.45,.04,c),(.45,.45,c),(.28,.58,c),(.24,.6,c),(.27,.72,c),(.22,.72,c)],28,cap=False); b.use('ink'); b.lathe([(.38,.05,lin('162C6B')),(.4,.36,lin('162C6B'))],24); add(b,'inkpot',angle=.6)
    b=B(); b.use('globe'); b.ball((0,0,0),1.25,W,40); add(b,'globe'); b=B(); b.use('gold'); b.lathe([(.8,0,gold),(.85,.08,gold),(.2,.2,gold),(.12,.6,gold)],28); b.tube([(1.42*math.sin(a),2.0+1.42*math.cos(a)*1,0) for a in [.42+i*(pi-.2)/24 for i in range(25)]],.06,gold,8); add(b,'globe_stand',angle=.6)
    b=B(2); b.use('fan'); c=lin('E9E4D6'); b.lathe([(.3,-.5,c),(.95,-.38,c),(1.05,-.1,c),(.9,.16,c),(.3,.26,c)],28)
    for i in range(3): b.at(rot(i*2*pi/3,'Y')@tr(0,-.12,0)@rot(.16,'X')); b.box(.9,1.9,-.03,.03,-.16,.16,iron); b.box(1.7,7.6,-.02,.02,-.62,.62,c); b.at(Matrix())
    add(b,'fan',angle=.6); b=B(2); b.use('fan'); b.lathe([(.12,0,c),(.12,3.0,c),(.5,3.1,c),(.55,3.4,c)],14); add(b,'fan_rod')
    b=B(); b.use('gold'); br=lin('B98A3A'); b.at(rot(pi/2,'X')); b.lathe([(.01,-.1,br),(1.2,-.1,br),(1.35,0,br),(1.2,.12,br),(.5,.14,br),(.01,.2,br)],44); b.at(Matrix()); add(b,'gong',angle=.6)
    b=B(); b.use('chalk'); b.at(XZ); b.lathe([(.05,-.32,W),(.06,-.3,W),(.055,.3,W),(.04,.32,W)],12); b.at(Matrix()); add(b,'chalk')
    b=B(); b.use('wood'); b.box(-.7,.7,.2,.5,-.3,.3,wood_); b.use('felt'); b.box(-.7,.7,0,.2,-.3,.3,lin('3A3F45')); add(b,'duster',bevel=.03)
    b=B(); b.use('bird'); br=lin('8A6242'); bl=lin('D9C7A8'); dk=lin('3A2A20'); b.ball((0,.5,0),.5,br,18,(.8,.8,1.15)); b.ball((0,.42,.12),.44,bl,16,(.76,.78,1.0)); b.ball((0,.95,.42),.32,br,16); b.ball((0,.86,.52),.24,bl,14); b.at(tr(0,.93,.72)@rot(pi/2,'X')); b.lathe([(.08,0,dk),(.01,.22,dk)],8); b.at(Matrix()); [b.ball((s*.2,1.02,.62),.055,(0,0,0),10) for s in(-1,1)]; b.at(tr(0,.55,-.55)@rot(.3,'X')); b.box(-.14,.14,-.03,.03,-.6,.05,dk); b.at(Matrix()); [b.tube([(s*.14,.15,.05),(s*.14,0,.08)],.025,dk,6) for s in(-1,1)]; add(b,'sparrow')
    b=B(); b.use('bird'); b.add([(0,0,.35),(0,0,-.3),(.85,.02,-.25),(.95,.02,.05),(.5,.03,.33)],[(0,4,3,2,1),(1,2,3,4,0)],dk); add(b,'wing',smooth=False)
    b=B(); b.use('metal'); b.ball((0,1.75,0),.12,steel,14); [b.tube([(0,1.7,0),(s*.42,.05,0)],[.055,.03],steel,8) for s in(-1,1)]; b.tube([(0,1.82,0),(0,2.1,0)],.04,steel,8); b.use('lacquer'); b.tube([(.36,.5,.08),(.5,0,.08)],.075,lin('2F9B57'),6); add(b,'compass')
    b=B(4); b.use('ruler'); b.box(-2.6,2.6,0,.045,-.26,.26,W); add(b,'ruler',bevel=.01); export('things',O)
{'pens':pens,'kids':kids,'things':things}[A[1]]()
if len(A)>2:   # quick look at every model on one sheet
    os_=[o for o in O]; cols=8; S.render.engine='BLENDER_WORKBENCH'; S.display.shading.light='STUDIO'; S.display.shading.color_type='VERTEX'; S.display.shading.show_cavity=True; S.render.film_transparent=False
    sp=2.6 if A[1]!='kids' else 6
    for i,o in enumerate(os_):
        bb=[Vector(q) for q in o.bound_box]; c=sum(bb,Vector())/8; s=max((max(q[k] for q in bb)-min(q[k] for q in bb)) for k in range(3)); o.matrix_world=Matrix.Translation(((i%cols)*1.15,0,-(i//cols)*1.15))@Matrix.Rotation(.45,4,'X')@Matrix.Rotation(.5 if A[1]!='kids' else .35,4,'Z')@Matrix.Scale(1/s,4)@Matrix.Translation(-c)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.type='ORTHO'; r=(len(os_)-1)//cols+1; cam.data.ortho_scale=cols*1.15; cam.location=((cols-1)*1.15/2,-20,-(r-1)*1.15/2); cam.rotation_euler=(pi/2,0,0); S.render.resolution_x=1600; S.render.resolution_y=200*r; S.render.filepath=A[2]+'/'+A[1]+'.png'; bpy.ops.render.render(write_still=True); print([o.name for o in os_])
