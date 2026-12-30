import bpy,math,sys,time,numpy as np
from mathutils import Vector
OUT='./out/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,col,ro=.4,me=0,em=0,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.03
    if em:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em
    return m
PAINT=mat('paint',(.01,.16,.62),.28,.75,0,1);BLK=mat('blk',(.012,.012,.014),.45);GLS=mat('glass',(.006,.008,.012),.04,0,0,1);TIRE=mat('tire',(.014,.014,.015),.75)
RIM=mat('rim',(.42,.43,.46),.22,1);DISC=mat('disc',(.35,.35,.36),.35,1);CAL=mat('cal',(1,.25,.01),.35);HEAD=mat('head',(.75,.92,1),.3,0,9);TAIL=mat('tail',(1,.006,.012),.3,0,4);CY=mat('cy',(0,.55,1),.3,0,3.2);MG=mat('mg',(1,.01,.38),.3,0,3.4);AM=mat('am',(1,.3,.01),.3,0,3);WH=mat('wh',(.8,.8,.8),.5)
def obj(n,v,f,mats,sm=True,par=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,a)) for a in v],[],f);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    for m in(mats if isinstance(mats,list) else [mats]):me.materials.append(m)
    for p in me.polygons:p.use_smooth=sm
    if par:o.parent=par
    return o
CAR=bpy.data.objects.new('CAR',None);sc.collection.objects.link(CAR)
def cr(xs,ys):
    xs=np.array(xs,float);ys=np.array(ys,float);d=np.gradient(ys,xs)
    def f(x):
        i=int(np.clip(np.searchsorted(xs,x)-1,0,len(xs)-2));h=xs[i+1]-xs[i];s=min(1,max(0,(x-xs[i])/h))
        return (2*s**3-3*s*s+1)*ys[i]+(s**3-2*s*s+s)*h*d[i]+(-2*s**3+3*s*s)*ys[i+1]+(s**3-s*s)*h*d[i+1]
    return f
# y: -2.3 nose ... +2.3 tail
WF,WR,R=-1.38,1.36,.35
W=cr([-2.3,-2.18,-1.9,-1.38,-.6,.1,.8,1.36,1.9,2.2,2.3],[.66,.82,.92,.965,.90,.89,.94,1.0,.97,.88,.80])
H=cr([-2.3,-2.18,-1.9,-1.38,-.75,0,.8,1.36,1.9,2.2,2.3],[.50,.56,.65,.735,.785,.80,.82,.85,.87,.88,.86])
B=cr([-2.3,-2.1,-1.7,0,1.7,2.1,2.3],[.24,.18,.15,.15,.17,.26,.34])
g=lambda y,c,s:math.exp(-((y-c)/s)**2)
def P(y,u):
    w,h,b=W(y),H(y),B(y);fl=  .105*g(y,WF,.46)+.085*g(y,WR,.55);cut=.07*g(y,.35,.55)
    ctl=[(0,h),(.40*w,h-.004),(.66*w,h+.35*fl),(.84*w,h+fl-.005),(.955*w,h-.075+.4*fl),(.985*w,h-.19),(w-.035-cut,(h+b)/2-.02),(w-.02-.6*cut,b+.17),(.965*w,b+.05),(.90*w,b),(.5*w,b-.01),(0,b-.01)]
    k=np.linspace(0,1,len(ctl));i=min(int(u*(len(ctl)-1)),len(ctl)-2);s=u*(len(ctl)-1)-i
    p=[np.array(ctl[max(0,min(len(ctl)-1,i+j))]) for j in(-1,0,1,2)]
    q=.5*((2*p[1])+(-p[0]+p[2])*s+(2*p[0]-5*p[1]+4*p[2]-p[3])*s*s+(-p[0]+3*p[1]-3*p[2]+p[3])*s**3)
    return Vector((max(0,q[0]),y,q[1]))
ys=np.linspace(-2.3,2.3,150);us=np.linspace(0,1,78);v=[];f=[]
ring=[(1,u) for u in us]+[(-1,u) for u in us[1:-1][::-1]];n=len(ring)
for y in ys:
    for s,u in ring:p=P(y,u);v.append((s*p.x,p.y,p.z))
for j in range(len(ys)-1):
    for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
f+=[tuple(range(n))[::-1],tuple(range((len(ys)-1)*n,len(ys)*n))]
body=obj('body',v,f,[PAINT,BLK],True,CAR)
cuts=[]
for y in(WF,WR):
    bpy.ops.mesh.primitive_cylinder_add(vertices=72,radius=R+.04,depth=.62,location=(.80,y,R+.005),rotation=(0,math.pi/2,0));a=bpy.context.object
    bpy.ops.mesh.primitive_cylinder_add(vertices=72,radius=R+.04,depth=.62,location=(-.80,y,R+.005),rotation=(0,math.pi/2,0));cuts+=[a,bpy.context.object]
for c in cuts:
    c.data.materials.append(BLK);m=body.modifiers.new('b','BOOLEAN');m.object=c;m.operation='DIFFERENCE';m.solver='EXACT';m.material_mode='TRANSFER'
bpy.context.view_layer.objects.active=body
for m in list(body.modifiers):bpy.ops.object.modifier_apply(modifier=m.name)
for c in cuts:bpy.data.objects.remove(c)
bpy.ops.object.select_all(action='DESELECT');body.select_set(True);bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
def patch(n,y0,y1,u0,u1,m,off=.006,ny=24,nu=6,both=True):
    for s in((1,-1) if both else(1,)):
        v=[];f=[]
        for a in range(ny+1):
            for b in range(nu+1):
                y=y0+(y1-y0)*a/ny;t=a/ny;lo=u0(t) if callable(u0) else u0;hi=u1(t) if callable(u1) else u1;u=lo+(hi-lo)*b/nu
                p=P(y,u);dy=P(min(2.3,y+.01),u)-P(max(-2.3,y-.01),u);du=P(y,min(1,u+.01))-P(y,max(0,u-.01));nn=dy.cross(du);nn=nn.normalized() if nn.length>1e-9 else Vector((0,0,1))
                c=Vector((p.x-.4,0,p.z-.5));nn=nn if nn.dot(c)>0 else -nn;p=p+nn*off;v.append((s*p.x,p.y,p.z))
        for a in range(ny):
            for b in range(nu):q=a*(nu+1)+b;f.append((q,q+1,q+nu+2,q+nu+1))
        obj(n,v,f,m,True,CAR)
patch('hl',-2.27,-1.86,lambda t:.30+.02*t,lambda t:.355+.012*t,HEAD,.008)
patch('hlb',-2.29,-1.74,lambda t:.275+.02*t,lambda t:.40-.02*t,BLK,.004)
patch('vent',-1.12,-.86,.10,.24,BLK,.004);patch('skirt',-.93,.92,.70,.80,BLK,.006);patch('neonskirt',-.9,.9,.775,.79,CY,.012)
patch('d1',-.62,-.612,.36,.70,BLK,.003,2,30);patch('d2',.62,.628,.36,.70,BLK,.003,2,30);patch('d3',-.62,.62,.405,.409,BLK,.003,40,2)
patch('scoop',.42,.86,lambda t:.50-.03*t,lambda t:.53+.09*t,BLK,.005);patch('handle',.36,.54,.455,.462,RIM,.012)
# nose and tail faces
def box(n,c,d,m,rot=(0,0,0),bev=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.scale=d;o.data.materials.append(m);o.parent=CAR
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('v','BEVEL');b.width=bev;b.segments=3;return o
box('grille',(0,-2.30,.335),(.92,.05,.13),BLK);box('nosebar',(0,-2.312,.455),(1.02,.03,.012),HEAD,bev=.004);box('split',(0,-2.27,.20),(1.5,.30,.022),BLK)
for x in(-.3,-.1,.1,.3):box('fin',(x,-2.325,.335),(.012,.03,.12),RIM,bev=.003)
box('rearpanel',(0,2.30,.70),(1.42,.05,.17),BLK);box('tailbar',(0,2.328,.735),(1.36,.02,.026),TAIL,bev=.006)
for s in(1,-1):box('tl',(s*.64,2.325,.69),(.10,.02,.05),TAIL,bev=.006);box('mir',(s*1.0,-.52,.93),(.20,.09,.10),PAINT,bev=.035);box('ms',(s*.88,-.50,.885),(.14,.03,.02),BLK)
box('diff',(0,2.25,.33),(1.25,.22,.16),BLK)
for x in(-.45,-.27,-.09,.09,.27,.45):box('df',(x,2.33,.30),(.014,.16,.15),RIM,bev=.003)
for s in(1,-1):
    bpy.ops.mesh.primitive_torus_add(major_radius=.055,minor_radius=.012,location=(s*.20,2.365,.45),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(RIM);o.parent=CAR
    box('wp',(s*.55,2.02,.98),(.025,.14,.22),BLK)
box('wing',(0,2.10,1.10),(1.66,.27,.028),PAINT,(math.radians(-7),0,0));box('wingn',(0,2.232,1.115),(1.5,.012,.012),TAIL,bev=.003)
for s in(1,-1):box('ep',(s*.84,2.09,1.08),(.018,.30,.13),BLK)
# canopy
ct=cr([-.98,-.6,-.15,.3,.8,1.3,1.75],[.70,.915,1.125,1.175,1.12,.985,.84]);cw=cr([-.98,-.6,-.15,.3,.8,1.3,1.75],[.60,.70,.735,.735,.70,.60,.46])
v=[];f=[];cy=np.linspace(-.98,1.75,80);N=48
for y in cy:
    base=H(y)-.05;top=ct(y);w=cw(y)
    for i in range(N+1):
        a=math.pi*i/N;c=math.cos(a);s=math.sin(a);x=w*math.copysign(abs(c)**.62,c);z=base+(top-base)*s**.62;x*=1-.20*s**.62;v.append((x,y,z))
fm=[]
for j in range(len(cy)-1):
    for i in range(N):
        f.append((j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i));k=min(i,N-1-i);yy=cy[j];fm.append(1 if 10<=k<=12 or (k<10 and .62<yy<.70) or yy>1.42 or(k>12 and .5<yy<.6) else 0)
can=obj('canopy',v,f,[GLS,PAINT],True,CAR)
for p,m in zip(can.data.polygons,fm):p.material_index=m
# wheels
def lathe(n,pr,m,par,seg=72):
    v=[];f=[];k=len(pr)
    for i in range(seg):
        a=2*math.pi*i/seg
        for x,r in pr:v.append((x,r*math.cos(a),r*math.sin(a)))
    for i in range(seg):
        for j in range(k-1):f.append((i*k+j,i*k+j+1,((i+1)%seg)*k+j+1,((i+1)%seg)*k+j))
    return obj(n,v,f,m,True,par)
spin=[]
for y in(WF,WR):
    for s in(1,-1):
        hub=bpy.data.objects.new('hub',None);sc.collection.objects.link(hub);hub.parent=CAR;hub.location=(s*.845,y,R);sp=bpy.data.objects.new('sp',None);sc.collection.objects.link(sp);sp.parent=hub;spin.append(sp)
        lathe('tire',[(-.12,.245),(-.135,.29),(-.125,.335),(-.10,.348),(.10,.348),(.125,.335),(.135,.29),(.12,.245)],TIRE,sp)
        lathe('rim',[(s*.122,.25),(s*.128,.242),(s*.11,.232),(s*-.10,.222),(s*-.11,.245)],RIM,sp);lathe('ring',[(s*.127,.252),(s*.132,.248),(s*.127,.244)],CY,sp)
        lathe('disc',[(s*.0,.0),(s*.0,.175),(s*-.02,.175),(s*-.02,0)],DISC,hub);lathe('cap',[(s*.112,0),(s*.108,.045),(s*.06,.055)],RIM,sp)
        for q in range(5):
            for dd in(-.13,.13):
                a=2*math.pi*q/5+dd;a2=2*math.pi*q/5+dd*1.7;c0=Vector((s*.095,.04*math.cos(a),.04*math.sin(a)));c1=Vector((s*.112,.238*math.cos(a2),.238*math.sin(a2)));d=(c1-c0)
                bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(.026,.040,d.length);o.location=(c0+c1)/2;o.rotation_euler=d.to_track_quat('Z','X').to_euler();o.data.materials.append(RIM);o.parent=sp
        o=box('cal',(0,0,0),(.05,.09,.17),CAL);o.parent=hub;o.location=(s*.012,.135,.05)
# world: wet road + neon arches
MOV=bpy.data.objects.new('MOV',None);sc.collection.objects.link(MOV)
ro=bpy.data.materials.new('road');ro.use_nodes=True;t=ro.node_tree;b=t.nodes['Principled BSDF'];tc=t.nodes.new('ShaderNodeTexCoord')
def nz(sc_,lo,hi,a,bb):
    q=t.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc_;q.inputs['Detail'].default_value=5;t.links.new(tc.outputs['Object'],q.inputs['Vector']);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=lo;r.inputs[2].default_value=hi;r.inputs[3].default_value=a;r.inputs[4].default_value=bb;t.links.new(q.outputs[0],r.inputs[0]);return q,r
q,r=nz(.55,.42,.6,.07,.42);t.links.new(r.outputs[0],b.inputs['Roughness']);b.inputs['Base Color'].default_value=(.012,.013,.018,1)
q2,_=nz(70,0,1,0,1);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.01;t.links.new(q2.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
def quad(x0,x1,y0,y1,z,m,par):return obj('q',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,False,par)
quad(-30,30,-150,150,0,ro,MOV);SP=9.0
for k in range(-12,13):
    for x in(-2.1,2.1):quad(x-.06,x+.06,k*SP/2,k*SP/2+2.2,.004,WH,MOV)
    y=k*SP;cu=bpy.data.curves.new('a','CURVE');cu.dimensions='3D';cu.bevel_depth=.075;s=cu.splines.new('POLY');pt=[(-8,0),(-8,3.4),(-5.6,6.2),(5.6,6.2),(8,3.4),(8,0)];s.points.add(5)
    for i,(x,z) in enumerate(pt):s.points[i].co=(x,y,z,1)
    o=bpy.data.objects.new('arch',cu);sc.collection.objects.link(o);cu.materials.append([CY,MG][k%2]);o.parent=MOV
for s in(-1,1):quad(s*8.4-.04,s*8.4+.04,-150,150,.5,AM,MOV);o=box('wall',(s*8.7,0,.4),(.3,300,.8),BLK);o.parent=MOV
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.014,.05,1);w.node_tree.nodes['Background'].inputs[1].default_value=.8
def area(l,sz,e,c,rot):
    L=bpy.data.lights.new('l','AREA');L.size=sz[0];L.shape='RECTANGLE';L.size_y=sz[1];L.energy=e;L.color=c;o=bpy.data.objects.new('l',L);sc.collection.objects.link(o);o.location=l;o.rotation_euler=rot;o.visible_camera=False;return o
CC=bpy.data.collections.new('CC')
for o in sc.collection.objects:
    q=o
    while q.parent:q=q.parent
    if q is CAR and o.type=='MESH':CC.objects.link(o)
TOP=area((0,0,4.2),(1.6,7),420,(.8,.88,1),(0,0,0));area((6.8,-1,2.6),(6,1),520,(.3,.8,1),(math.pi/2,0,math.pi/2));area((-6.8,1,2.6),(6,1),520,(1,.25,.7),(math.pi/2,0,-math.pi/2))
TOP.light_linking.receiver_collection=CC;FN=int(sys.argv[3]);LOOP=2 # arches passed per 24 frames
def lin(o):
    for l in o.animation_data.action.layers:
        for st in l.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
sc.render.fps=24;v_=.75 # m per frame
for f_ in(-2,FN+2):
    MOV.location.y=(f_*v_);MOV.keyframe_insert('location',frame=f_)
    for s in spin:s.rotation_euler.x=-0+f_*v_/R*.13;s.keyframe_insert('rotation_euler',frame=f_)
lin(MOV);[lin(s) for s in spin]
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36;cam.data.lens=33
tg=bpy.data.objects.new('tg',None);sc.collection.objects.link(tg);c=cam.constraints.new('TRACK_TO');c.target=tg;c.track_axis='TRACK_NEGATIVE_Z';c.up_axis='UP_Y'
for f_ in range(-2,FN+3,2):
    k=min(1,max(0,f_/(FN-1)));e=k*k*(3-2*k)*.6+k*.4;a=math.radians(-62+214*e);rad=7.3+1.3*abs(math.cos(a))**2
    cam.location=(rad*math.cos(a)*.62 if 0 else max(-8.0,min(8.0,rad*math.cos(a))),rad*math.sin(a),.75+.95*e);tg.location=(0,.1*math.sin(a),.95);cam.keyframe_insert('location',frame=f_);tg.keyframe_insert('location',frame=f_)
sc.render.engine='CYCLES';cy_=sc.cycles;cy_.device='CPU';cy_.samples=int(sys.argv[1]);cy_.use_denoising=True;cy_.denoiser='OPENIMAGEDENOISE';cy_.max_bounces=4;cy_.caustics_reflective=False;cy_.sample_clamp_indirect=4
sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.35;sc.render.resolution_x=int(sys.argv[2]);sc.render.resolution_y=int(sys.argv[2])*16//9;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy';sc.view_settings.exposure=.5
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.render.use_persistent_data=True;sc.frame_start=0;sc.frame_end=FN-1
if sys.argv[4]=='all':
    sc.render.filepath=OUT+'fr/';sc.render.use_overwrite=False;bpy.ops.render.render(animation=True)
else:
    for x in sys.argv[4].split(','):
        t0=time.time();sc.frame_set(int(x));sc.render.filepath=OUT+'t%03d.jpg'%int(x);bpy.ops.render.render(write_still=True);print('RENDER',x,time.time()-t0)
