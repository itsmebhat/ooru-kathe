import sys,math,json,random
sys.path.insert(0,'/opt/bpylib')
import bpy,numpy as np
from mathutils import Vector
ROOT='/home/claude/work/tl/'; AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; KN='/root/.fonts/NotoSansKannada-Black.ttf'
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=56; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.threads_mode='FIXED'; s.render.threads=2; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.085,.13,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35; return s
def mat(name,col=(.5,.5,.5),rough=.5,metal=0,tex=None,em=0,bump=0,sss=0,trans=0):
    m=D.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if trans: b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=1.33
    if em: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=em
    if tex:
        t=n.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(ROOT+'tex/'+tex+'.png',check_existing=True); n.links.new(t.outputs[0],b.inputs['Base Color'])
        if em: n.links.new(t.outputs[0],b.inputs['Emission Color'])
    if bump:
        z=n.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=bump; z.inputs['Detail'].default_value=8; u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.35; n.links.new(z.outputs[0],u.inputs['Height']); n.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def wood(c1=(.10,.045,.018),c2=(.27,.13,.055),rough=.38,sc=1.0):
    m=mat('wood',c1,rough); n=m.node_tree; b=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35*sc,4.5*sc,1*sc); nz=n.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.7; nz.inputs['Detail'].default_value=9; nz.inputs['Distortion'].default_value=.8; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].position=.72; r.color_ramp.elements[1].color=(*c2,1); u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.14
    n.links.new(tc.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],nz.inputs[0]); n.links.new(nz.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); n.links.new(nz.outputs[0],u.inputs['Height']); n.links.new(u.outputs[0],b.inputs['Normal']); return m
def add(o,m=None):
    if m: o.data.materials.append(m)
    return o
def box(x,y,z,sx,sy,sz,m,rz=0,bv=.02,rx=0,ry=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(rx,ry,rz)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bv: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=3
    return add(o,m)
def cyl(x,y,z,r,h,m,rx=0,ry=0,rz=0,v=48,r2=None,bv=0):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=(rx,ry,rz),vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=(x,y,z),rotation=(rx,ry,rz),vertices=v)
    o=bpy.context.object
    if bv: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=3; q.limit_method='ANGLE'
    bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else bpy.ops.object.shade_smooth(); return add(o,m)
def sph(x,y,z,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=40,ring_count=20); o=bpy.context.object; o.scale=sc; bpy.ops.object.shade_smooth(); return add(o,m)
def sheet(x,y,z,w,h,m,rz=0,curl=.05,seed=1,rx=0,ry=0,n=28):
    """paper lying on XY, slightly curled"""
    g=random.Random(seed); a,b,c=g.uniform(-1,1),g.uniform(-1,1),g.uniform(.5,1); V=[];Fc=[];U=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n; X,Y=(u-.5),(v-.5); r=(max(0,abs(X)+abs(Y)-.45))**2; V.append((X*w,Y*h,curl*(r*2.2*c+(.10*math.sin(3*X+a*3)*math.cos(2.6*Y+b*3)+.10))+.002)); U.append((u,v))
    for j in range(n):
        for i in range(n): k=j*(n+1)+i; Fc.append((k,k+1,k+n+2,k+n+1))
    me=D.meshes.new('s'); me.from_pydata(V,[],Fc); uv=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices: uv.data[li].uv=U[me.loops[li].vertex_index]
    o=D.objects.new('s',me); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); return add(o,m)
def txt(s,x,y,z,size,m,font=AN,ext=.08,rx=0,ry=0,rz=0,bv=.012,al='CENTER'):
    c=D.curves.new('t','FONT'); c.body=s; c.font=D.fonts.load(font,check_existing=True); c.size=size; c.extrude=ext; c.bevel_depth=bv; c.bevel_resolution=2; c.align_x=al; c.align_y='CENTER'; o=D.objects.new('t',c); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); return add(o,m)
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def spot(x,y,z,t,p,col=(1,.72,.42),size=50,soft=.25,blend=.6):
    l=D.lights.new('l','SPOT'); l.energy=p; l.color=col; l.spot_size=math.radians(size); l.shadow_soft_size=soft; l.spot_blend=blend; o=D.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=(x,y,z); look(o,t); return o
def area(x,y,z,t,p,col=(.45,.65,1),size=3):
    l=D.lights.new('a','AREA'); l.energy=p; l.color=col; l.size=size; o=D.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=(x,y,z); look(o,t); return o
def point(x,y,z,p,col=(1,.62,.3),r=.08):
    l=D.lights.new('p','POINT'); l.energy=p; l.color=col; l.shadow_soft_size=r; o=D.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=(x,y,z); return o
def cam(x,y,z,t,lens=50,f=2.8,focus=None):
    c=D.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=D.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=(x,y,z); look(o,t); bpy.context.scene.camera=o; c.clip_start=.01
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f/10*1.0; c.dof.focus_distance=(Vector(focus or t)-o.location).length
    return o
# ---- props
def table(m=None): return box(0,0,-.2,40,30,.4,m or wood(),bv=.03)
def lamp(x,y,rz=0,on=1,h=3.4,p=900,s=1):
    br=mat('brass',(.55,.33,.10),.28,1); dk=mat('green',(.02,.10,.06),.25,.2); cyl(x,y,.08*s,.75*s,.16*s,br,bv=.03); cyl(x,y,h*s/2,.07*s,h*s,br); dx,dy=math.cos(rz),math.sin(rz); X,Y=x+dx*1.0*s,y+dy*1.0*s; cyl(x+dx*.5*s,y+dy*.5*s,h*s,.06*s,1.05*s,br,ry=math.pi/2,rz=rz); o=cyl(X,Y,h*s-.1*s,.95*s,.75*s,dk,r2=.32*s,v=64); q=o.modifiers.new('x','SOLIDIFY'); q.thickness=.03
    # open the underside
    import bmesh; b=bmesh.new(); b.from_mesh(o.data); [b.faces.remove(f) for f in [f for f in b.faces if f.normal.z<-.9]]; b.to_mesh(o.data); b.free()
    if on: q=sph(X,Y,h*s-.22*s,.2*s,mat('bulb',(1,.72,.4),em=14)); q.visible_shadow=False; spot(X,Y,h*s-.3*s,(X,Y,0),p,size=150,soft=.16*s,blend=.6)
def files(x,y,n,rz=0,seed=1,z=0,w=2.3,d=3.1):
    g=random.Random(seed); C=[(.34,.10,.05),(.09,.16,.12),(.42,.27,.10),(.10,.13,.22),(.30,.20,.11)]
    ms=[mat('f',c,.75,bump=30) for c in C]; pp=mat('pp',(.72,.66,.52),.9,bump=60); st=mat('st',(.62,.54,.40),.8)
    for i in range(n):
        t=g.uniform(.14,.34); a=rz+g.uniform(-.13,.13); ox,oy=x+g.uniform(-.1,.1),y+g.uniform(-.1,.1); m=g.choice(ms); box(ox,oy,z+.02,w,d,.035,m,a,.008); box(ox,oy,z+t/2+.03,w*.95,d*.96,t,pp,a,.01); box(ox,oy,z+t+.05,w,d,.035,m,a,.008)
        if g.random()<.6: box(ox,oy,z+t/2+.035,w*1.012,.09,t+.09,st,a,.01)
        z+=t+.075
    return z
def pen(x,y,z,rz,ry=.0,l=2.0):
    b=mat('pb',(.02,.025,.06),.15); g=mat('pg',(.75,.50,.18),.22,1); dx,dy=math.cos(rz),math.sin(rz); f=lambda k:(x+dx*k*math.cos(ry),y+dy*k*math.cos(ry),z-k*math.sin(ry)); a=(0,math.pi/2+ry,rz)
    cyl(*f(0),.085,l,b,ry=a[1],rz=rz,bv=.02); cyl(*f(l*.1),.093,.07,g,ry=a[1],rz=rz); cyl(*f(l/2+.16),.078,.32,g,ry=a[1],rz=rz,r2=.008); box(*f(-l*.28),.62,.035,.03,g,rz,0,ry=ry).location.z+=.1
def stamp(x,y,z,rz=0):
    w=wood((.12,.03,.012),(.30,.09,.035),.25,2); br=mat('brass',(.6,.37,.12),.25,1); box(x,y,z+.16,1.5,.8,.26,w,rz,.05); box(x,y,z+.02,1.46,.76,.06,mat('rub',(.30,.02,.02),.6),rz,.01); cyl(x,y,z+.36,.17,.2,br); sph(x,y,z+.92,.30,w,(1,1,1.55))
def leafs(x,y,z,n=5,rz=0,s=1.0,seed=2,top=True):
    g=random.Random(seed); m=mat('leaf',tex='leaf',rough=.62); e=mat('le',(.36,.19,.07),.7,bump=20); w,h=5.9*s,.9*s
    for i in range(n): o=box(x+g.uniform(-.06,.06),y+g.uniform(-.05,.05),z+.03+i*.05*s,w,h,.035*s,e,rz+g.uniform(-.02,.02),.01)
    if top: sheet(x,y,z+.05+(n-1)*.05*s+.012,w,h,m,rz,.05,seed)
def cords(x,y,z,rz,s=1): pass
def render(name,depth=True,samples=None,scale=100):
    s=bpy.context.scene
    if samples: s.cycles.samples=samples
    s.render.resolution_percentage=scale; s.view_layers[0].use_pass_z=True; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER' if 0 else 'PNG'; s.render.filepath=ROOT+f'r/{name}.png'
    bpy.ops.render.render(write_still=True)
    if depth:
        # depth by ray casting on a small grid
        dg=bpy.context.evaluated_depsgraph_get(); c=s.camera; W,H=108,192; fr=c.data.view_frame(scene=s); M=c.matrix_world; tl,tr,br,bl=fr[3],fr[0],fr[1],fr[2]; o=M.translation; Z=np.full((H,W),60.,np.float32)
        for j in range(H):
            for i in range(W):
                u,v=(i+.5)/W,(j+.5)/H; p=tl.lerp(tr,u).lerp(bl.lerp(br,u),v); d=(M@p-o).normalized(); h=s.ray_cast(dg,o,d)
                if h[0]: Z[j,i]=(h[1]-o).length*abs(d.dot(M.to_3x3()@Vector((0,0,-1))))
        np.save(ROOT+f'r/{name}.npy',Z)
