from pathlib import Path
import re,math,random,hashlib
import numpy as np
import matplotlib.tri as tri
from scipy.spatial.transform import Rotation
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import triangulate
P=Path('/mnt/data'); src=(P/'imsouane-szene(2).wrl').read_text(); q=np.load(P/'terrain_tmp.npz'); pts=q['p']; faces=q['f']; interp=tri.LinearTriInterpolator(tri.Triangulation(pts[:,0],pts[:,2],faces),pts[:,1]); rng=random.Random(55)
def terrain(x,z):
 v=interp(x,z); return float(v) if not np.ma.is_masked(v) else -3.
def block(name,nextname): return src[src.index('    DEF '+name):src.index('    DEF '+nextname)]
terr=block('N1_Gelande','N3_Hafenmole'); rock=block('N3_Hafenmole','N88_Leuchtturm'); houses=block('N194_Hauser','N703_Vegetation'); veg=block('N703_Vegetation','N1167_Strandfelsen'); coast=block('N1167_Strandfelsen','N1258_Strandfiguren')
# Keep village outside rebuilt harbor; each removed house has self-contained meshes.
pat=r'(?ms)^        DEF N\d+_Haus_\d+ Group \{.*?(?=^        DEF N\d+_Haus_\d+ Group \{|^      \]\n    \})'
removed=[]
def replace(m):
 t=m.group(); pos=re.search(r'translation ([^\n]+)',t); x,y,z=map(float,pos[1].split())
 if -5<x<155 and z<155: removed.append((x,z)); return ''
 return t
houses=re.sub(pat,replace,houses); print('removed',removed)
# VRML generation and a parallel geometric record for plan QA.
out=[]; plan=[]
def fmt(v): return f'{float(v):.5f}'.rstrip('0').rstrip('.') if abs(v)>1e-9 else '0'
def vec(v): return ' '.join(fmt(x) for x in v)
def material(c,shine=.12,em=None): return f'Appearance {{ material Material {{ diffuseColor {vec(c)} ambientIntensity 0.32 specularColor 0.12 0.12 0.12 shininess {fmt(shine)}'+(f' emissiveColor {vec(em)}' if em else '')+' } }'
def group(name,fn):
 out.append(f'DEF {name} Group {{ children ['); fn();out.append('] }')
def mesh(name,vertices,polys,c,solid=True,shine=.12):
 out.append(f'DEF {name} Shape {{ appearance {material(c,shine)} geometry IndexedFaceSet {{ solid {str(solid).upper()} convex FALSE coord Coordinate {{ point [\n'+',\n'.join(vec(v) for v in vertices)+'\n] } coordIndex [\n'+',\n'.join(' '.join(map(str,face))+' -1' for face in polys)+'\n] } }')
def box(name,pos,size,c,yaw=0,em=None):
 out.append(f'DEF {name} Transform {{ translation {vec(pos)} rotation 0 1 0 {fmt(yaw)} children [ Shape {{ appearance {material(c,em=em)} geometry Box {{ size {vec(size)} }} }} ] }}')
def cyl(name,pos,r,h,c,yaw=0,axis=(0,1,0)):
 out.append(f'DEF {name} Transform {{ translation {vec(pos)} rotation {vec(axis)} {fmt(yaw)} children [ Shape {{ appearance {material(c)} geometry Cylinder {{ radius {fmt(r)} height {fmt(h)} }} }} ] }}')
def prism(name,poly,top,bottom,c):
 poly=Polygon(poly); assert poly.is_valid and poly.area>0,(name,poly.wkt)
 xy=list(poly.exterior.coords)[:-1]; # orient in XZ clockwise for upward normal
 if poly.exterior.is_ccw: xy=xy[::-1]
 n=len(xy); ys=[top(x,z) if callable(top) else top for x,z in xy]; bs=[bottom(x,z) if callable(bottom) else bottom for x,z in xy]; assert all(a>b for a,b in zip(ys,bs)),name
 vertices=[(x,y,z) for (x,z),y in zip(xy,ys)]+[(x,y,z) for (x,z),y in zip(xy,bs)]
 fs=[list(range(n)),list(range(2*n-1,n-1,-1))]+[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)]
 mesh(name,vertices,fs,c);plan.append((name,xy,c));return xy
stone=(.57,.48,.36); concrete=(.68,.64,.56); sand=(.72,.64,.49); terra=(.64,.33,.24); blue=(.045,.30,.56); white=(.86,.82,.70); dark=(.19,.22,.22); teal=(.23,.62,.55)
# Marine structures: center line follows the original terrain and riprap exactly in local XZ.
center=[(93,8),(90,-8),(79,-29),(71,-40),(55,-46),(47,-47)]
line=LineString(center);print('mole center length',line.length)
prism('Hafenmole_Kern',list(line.buffer(3.1,cap_style=2,join_style=2).exterior.coords)[:-1],3.48,-1.5,stone)
prism('Hafenmole_Betonkrone',list(line.buffer(2.45,cap_style=2,join_style=2).exterior.coords)[:-1],3.72,3.48,concrete)
# inner paved platform, estimated boundaries fitted to terrain, not surveyed.
# ramp long direction inland (+x,+z), transverse axis
u=np.array([.78,.625]);u=u/np.linalg.norm(u);v=np.array([-u[1],u[0]]); origin=np.array([50.5,57.8]); L=42.5; W=40.
def rp(a,b):return tuple(origin+u*a+v*b)
def ramp_y(x,z):return -.06+5.89*(np.dot(np.array([x,z])-origin,u)+L/2)/L
ramp=[rp(-L/2,-W/2),rp(L/2,-W/2),rp(L/2,W/2),rp(-L/2,W/2)]
print('ramp corners',[(p,terrain(*p),ramp_y(*p)) for p in ramp])
# Continuous main ramp with transverse panels as visible in references.
prism('Slipanlage_Betonrampe_1700m2',ramp,ramp_y,lambda x,z:min(terrain(x,z)-.25,ramp_y(x,z)-.5),(.64,.57,.46))
for i,a in enumerate(np.linspace(-L/2+.4,L/2-.4,27)):
 p=rp(a,0);box(f'Slip_Fuge_{i:02}',(p[0],ramp_y(*p)+.014,p[1]),(.045,.035,W-.2),(.43,.34,.27),-math.atan2(u[1],u[0]))
# landward paved apron rises gently above original terrain. boundary follows upper ramp edge.
A=np.array(rp(L/2,-W/2)); B=np.array(rp(L/2,W/2)); apron=[tuple(A), (109,48),(128,43),(132,82),(117,123),(83,132),(45,116),tuple(B)]
def apron_y(x,z):
 return max(5.83+min(1.07,max(0,np.dot(np.array([x,z])-origin,u)-L/2)*.20),terrain(x,z)+.25)
# Triangulate graded apron, with extra interior samples; no alteration of underlying terrain.
from shapely.geometry import GeometryCollection,MultiPoint
ap=Polygon(apron); samples=[(x,z) for x in range(40,135,4) for z in range(45,135,4) if ap.contains(Point(x,z))]
triangles=[t for t in triangulate(GeometryCollection([ap,MultiPoint(samples)])) if ap.covers(t)]
assert abs(sum(t.area for t in triangles)-ap.area)<1e-5
verts=[]; fs=[]
for t in triangles:
 xy=list(t.exterior.coords)[:-1]; xy=xy[::-1] if t.exterior.is_ccw else xy
 i=len(verts);verts.extend([(x,apron_y(x,z),z) for x,z in xy]);fs.append([i,i+1,i+2])
mesh('Kai_Betriebsflaeche_Belag',verts,fs,sand,False)
# Retaining edges, sampled so top exactly follows the graded surface at boundary vertices.
for i,(a,b) in enumerate(zip(apron,apron[1:]+apron[:1])):
 x,z=a; xx,zz=b; mesh(f'Kai_Betriebsflaeche_Stirn_{i}',[(x,apron_y(x,z),z),(xx,apron_y(xx,zz),zz),(xx,min(terrain(xx,zz)-.4,apron_y(xx,zz)-.3),zz),(x,min(terrain(x,z)-.4,apron_y(x,z)-.3),z)],[[0,1,2,3]],stone,False)
plan.append(('Kai_Betriebsflaeche',apron,sand))
# waterfront tower quay separate from ramp, wraps its seaward flank on the right.
quay=[(88,14),(104,10),(120,18),(126,35),(109,48),(89,45),(82,33)]
prism('Kai_Naturstein_Sockel',quay,5.2,lambda x,z:min(-.6,terrain(x,z)-.3),stone)
prism('Kai_Betonabdeckung',quay,5.45,5.2,concrete)
prism('Molenanschluss_Rampe',[(90,7),(96,8),(100,14),(94,15)],lambda x,z:3.72+max(0,min(1,(z-8)/6))*1.73,-.5,concrete)
# stone courses on accessible west/south side
for k,(a,b) in enumerate(zip(quay,quay[1:]+quay[:1])):
 a=np.array(a);b=np.array(b);d=b-a;length=np.linalg.norm(d); yaw=-math.atan2(d[1],d[0]);mid=(a+b)/2
 for j in range(1,7):
  box(f'Kaimauer_Fuge_{k}_{j}',(mid[0],.25+j*.68,mid[1]),(length,.035,.07),(.40,.34,.27),yaw)
# Steps along west side of quay down toward water, fit local ground.
for i in range(12):
 x=83.0-i*.46; z=24+i*.35; top=5.45-i*.42; base=min(terrain(x,z)-.1,top-.35)
 box(f'Kai_Treppe_{i:02}',(x,(top+base)/2,z),(.75,top-base,3.5),(.63,.57,.48),.6)
# bollards along harbor edge and mole
for i,(x,z,y) in enumerate([(88,18,5.45),(84,34,5.45),(105,12,5.45),(92,3,3.72),(85,-16,3.72),(72,-39,3.72),(53,-46,3.72)]):
 cyl(f'Poller_{i}_Fuss',(x,y+.08,z),.34,.16,dark);cyl(f'Poller_{i}_Schaft',(x,y+.4,z),.18,.65,dark);cyl(f'Poller_{i}_Kopf',(x,y+.76,z),.3,.13,dark)
# Water tower: photo reference white shaft and green/turquoise tank (different historical paint documented).
x,z,y=103,28,5.45
cyl('Wasserturm_Sockel',(x,y+.25,z),2.25,.5,stone);cyl('Wasserturm_Schaft',(x,y+5.25,z),1.85,10,white);cyl('Wasserturm_Band',(x,y+9.8,z),1.95,.55,terra);cyl('Wasserturm_Behaelter',(x,y+10.85,z),3.05,1.55,teal);cyl('Wasserturm_Dach',(x,y+11.7,z),2.65,.25,(.59,.71,.64))
box('Wasserturm_Tuer',(x-1.86,y+1.0,z),(.1,2,1.05),blue)
for i,h in enumerate([3.3,6,8]):box(f'Wasserturm_Fenster_{i}',(x-1.87,y+h,z),(.1,.55,.32),dark)
for side in [-1,1]:cyl(f'Wasserturm_Leiter_Holm_{side}',(x+1.85,y+5.8,z+side*.32),.045,11.5,dark)
for i in range(24):box(f'Wasserturm_Leiter_Sprosse_{i}',(x+1.89,y+.4+i*.45,z),(.08,.055,.7),dark)
# separate small harbor beacon at mole head (visual reference, position approximate).
x,z,y=47,-47,3.72
cyl('Molenfeuer_Sockel',(x,y+.18,z),.85,.36,concrete);cyl('Molenfeuer_Turm',(x,y+1.7,z),.48,3.0,(.65,.15,.10));cyl('Molenfeuer_Laterne',(x,y+3.35,z),.42,.4,(.95,.75,.30));cyl('Molenfeuer_Dach',(x,y+3.62,z),.54,.15,(.53,.12,.08))
# Buildings placed on existing plateau. model facade details in local x/z.
def building(name,x,z,w,d,h,yaw=0,c=terra,doors=2,windows=0,base=None):
 base=max(terrain(x,z)+.2,6.94) if base is None else base
 if ap.covers(Point(x,z)): base=max(base,apron_y(x,z)+.06)
 cs,sn=math.cos(yaw),math.sin(yaw)
 def loc(a,b,yy):return(x+cs*a+sn*b,base+yy,z-sn*a+cs*b)
 def bx(n,a,b,yy,size,col):box(name+'_'+n,loc(a,b,yy),size,col,yaw)
 # foundation to terrain below walls
 low=min(terrain(*[loc(a,b,0)[i] for i in [0,2]]) for a in [-w/2,w/2] for b in [-d/2,d/2]);
 bx('Fundament',0,0,-max(.15,(base-low)/2),(w,max(.3,base-low),d),stone)
 bx('Baukoerper',0,0,h/2,(w,h,d),c); bx('Dach',0,0,h+.12,(w+.3,.24,d+.3),(.79,.73,.60));
 for i in range(doors):
  a=(i+.5)*w/doors-w/2; bx(f'Tuer_{i}',a,-d/2-.04,1.05,(min(2.0,w/doors*.70),2.1,.10),blue);bx(f'Sturz_{i}',a,-d/2-.10,2.18,(min(2.3,w/doors*.83),.13,.22),white)
 for i in range(windows):
  a=(i+.5)*w/windows-w/2;bx(f'Fenster_{i}',a,-d/2-.055,h-.85,(min(1.1,w/windows*.62),.85,.12),(.12,.29,.34))
 plan.append((name,[(loc(a,b,0)[0],loc(a,b,0)[2]) for a,b in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]],c))
# roof geometry of fish hall: six barrel vaults, each a half-cylinder arch sampled in cross-section
building('Fischhalle',104,103,22,13.7,3.6,0,white,3,3,7.0)
for i in range(6):
 cx=104+(i-2.5)*3.55; zc=103; y0=max(7.0,apron_y(104,103)+.06)+3.78; w=1.75; dep=7.0; verts=[(cx+w*math.cos(k*math.pi/10),y0+1.08*math.sin(k*math.pi/10),zc+zz) for zz in [-dep,dep] for k in range(11)]; fs=[[k,k+1,12+k,11+k] for k in range(10)]+[list(range(10,-1,-1)),list(range(11,22))];mesh(f'Fischhalle_Tonnendach_{i}',verts,fs,(.70,.65,.55),False)
# distinct octagonal central harbor building: red lower level, white cornice, inset upper floor
cx,cz,base=72,106,7.2
poly=[(cx+10*math.cos(math.pi/8+i*math.pi/4),cz+8.3*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]
prism('Hafengebaeude_Oktogon',poly,base+4.5,base,terra);prism('Hafengebaeude_Gesims',[(cx+(x-cx)*1.035,cz+(z-cz)*1.035) for x,z in poly],base+4.75,base+4.5,white);prism('Hafengebaeude_Dachterrasse',[(cx+(x-cx)*.74,cz+(z-cz)*.74) for x,z in poly],base+6,base+4.75,terra)
for i,(a,b) in enumerate(zip(poly,poly[1:]+poly[:1])):
 a=np.array(a);b=np.array(b);mid=(a+b)/2; d=b-a; yaw=-math.atan2(d[1],d[0]); norm=(mid-np.array([cx,cz]));norm/=np.linalg.norm(norm)
 for j in [-1,0,1]:
  p=mid+norm*.08+d*.22*j;box(f'Oktogon_Fenster_{i}_{j+1}',(p[0],base+2.7,p[1]),(1.05,1.3,.16),white,yaw);box(f'Oktogon_Glas_{i}_{j+1}',(p[0]+norm[0]*.09,base+2.7,p[1]+norm[1]*.09),(.79,1.06,.07),(.16,.28,.33),yaw)
# low red fishing stores along landward harbor boundary, blue doors, individual sizes
for i,(x,z,w,d) in enumerate([(115,55,12,7),(120,70,14,8),(119,85,13,7),(47,112,11,8),(52,125,16,8)]):
 building(f'Fischerlager_{i+1}',x,z,w,d,3.1 if i%2==0 else 3.5,.12 if i<3 else -.18,terra,3,0,7.0 if z>45 else None)
building('Werkstatt',105,83,11,7,3.4,0,white,2,1,7.0);building('Eis_und_Verwaltung',98,124,15,9,3.8,.1,(.75,.48,.34),2,3,8.4)
# Small repeated arched facade in the background, recognizable in historical aerial photograph.
for i,(x,z,w) in enumerate([(24,145,29),(58,148,30),(94,150,29)]):
 building(f'Fischerquartier_{i+1}',x,z,w,10,5.2,0,(.81,.72,.58),5,5, max(terrain(x,z)+.4,8.6));
# rail / facade posts, roof edges and utility fixtures
for i,(x,z) in enumerate([(90,46),(123,40),(112,92),(65,118)]):
 y=max(5.45,terrain(x,z)+.2,6.9 if z>45 else 5.45);cyl(f'Hafenlampe_{i}_Mast',(x,y+2.5,z),.09,5,dark);box(f'Hafenlampe_{i}_Arm',(x-.55,y+4.9,z),(1.1,.13,.13),dark);box(f'Hafenlampe_{i}_Kopf',(x-1.0,y+4.78,z),(.5,.18,.32),(.78,.76,.57),em=(.11,.09,.03))
# Boat mesh: open hull with actual gunwale, interior shell and transverse benches, local +z is bow.
# Geometry repeated via DEF/USE; individual color variations are small and mostly blue.
out.append('DEF Fischerboot_Modell Group { children [')
sections=[(-2.85,.12,.22),(-2.1,.68,0),(-.75,.91,-.10),(.7,.84,-.12),(2.0,.50,.02),(2.95,.04,.34)]
verts=[]
for z,w,h in sections: verts += [(-w,.52+h,z),(-w*.72,-.16+h*.5,z),(0,-.38+h*.4,z),(w*.72,-.16+h*.5,z),(w,.52+h,z)]
fs=[[i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j] for i in range(len(sections)-1) for j in range(4)];fs += [[4,3,2,1,0],[25,26,27,28,29]]
mesh('Fischerboot_Rumpf',verts,fs,blue,False)
# gunwale strip, inner benches
for side in [-1,1]:
 vs=[]
 for zz,w,h in sections:vs.extend([(side*w,.52+h,zz),(side*w*.85,.52+h+.03,zz)])
 mesh('Fischerboot_Rand_'+('L' if side<0 else 'R'),vs,[[i*2,i*2+1,i*2+3,i*2+2] for i in range(5)],(.79,.77,.62),False)
for i,zz in enumerate([-1.65,-.45,.75,1.55]):box(f'Fischerboot_Bank_{i}',(0,.2,zz),(1.05 if abs(zz)>1 else 1.48,.12,.27),(.45,.37,.25))
box('Fischerboot_Kiel',(0,-.28,0),(.13,.11,3.7),dark)
out.append('] }')
# The DEF itself is a scene node; move it into first actual transform, rather than rendering at world origin.
idx=next(i for i,vv in enumerate(out) if vv.startswith('DEF Fischerboot_Modell Group'))
boat_def='\n'.join(out[idx:]);del out[idx:]
boat_index=0
def boat(x,z,y,yaw,tilt=0,scale=1):
 global boat_index
 # yaw around Y, local z direction forward. rotation x makes bow follow incline if on ramp.
 n=boat_index;boat_index+=1
 out.append(f'DEF Fischerboot_Instanz_{n:02} Transform {{ translation {vec((x,y,z))} rotation 0 1 0 {fmt(yaw)} scale {vec((scale,scale,scale))} children [ Transform {{ rotation 1 0 0 {fmt(tilt)} children [ '+(boat_def if n==0 else 'USE Fischerboot_Modell')+' ] } ] }')
# align rows roughly along gradient: bow facing landward, slope follows the concrete.
angle=math.atan2(u[0],u[1]); slope=math.atan(5.89/L)
for ia,a in enumerate([-6,2,10,17]):
 for ib,b in enumerate([-15,-9,-3,3,9,15]):
  x,z=rp(a+rng.uniform(-.55,.55),b+rng.uniform(-.35,.35));boat(x,z,ramp_y(x,z)+.43,angle+rng.uniform(-.07,.07),-slope,rng.uniform(.87,1.10))
for x,z in [(38,15),(43,23),(33,32),(48,7),(26,46),(55,14)]:
 if terrain(x,z)<-.45:boat(x,z,.06,rng.uniform(-.5,.5))
# stacked fish boxes, net bundles and quay clutter
for i,(x,z) in enumerate([(92,42),(95,43),(101,45),(111,51),(109,52),(67,97),(64,99)]):
 y=6.93 if z>45 else 5.48
 for j in range(3):box(f'Fischkiste_{i}_{j}',(x,y+.16+j*.32,z),(1.1,.31,.7),blue if j%2 else (.27,.42,.43),.08*j)
# camera from -X and higher ground, always looking at port rather than relying on inherited angles.
def camera(name,pos,target,fov=.78):
 p=np.array(pos,dtype=float);f=np.array(target)-p;f/=np.linalg.norm(f); right=np.cross(f,[0,1,0]);right/=np.linalg.norm(right);up=np.cross(right,f);R=np.column_stack([right,up,-f]);rv=Rotation.from_matrix(R).as_rotvec();theta=np.linalg.norm(rv);ax=rv/theta if theta else [0,1,0];return f'Viewpoint {{ description "{name}" position {vec(p)} orientation {vec(ax)} {fmt(theta)} fieldOfView {fmt(fov)} }}\n'
header='''#VRML V2.0 utf8
# IMSOUANE - photographic reconstruction of the fishing harbour, draft 01.
# Original terrain block kept byte-for-byte; existing outer village, vegetation, coast rocks retained.
# Original file: imsouane-szene(2).wrl, converted static GLB; provenance/licence not established.
# New geometry is an AI-assisted reconstruction, NOT a survey or a current cadastral model.
# References (historical photo dates vary):
# https://arabicpost.net/wp-content/uploads/2024/02/shutterstock_2231289453.jpg
# https://www.wiji.surf/en/blogs/notizie/save-imsouane
# https://www.findingouradventure.com/travel-diaries/imsouane-travel-guide-morocco
# https://istitmar.net/archives/94231
# https://www.anp.org.ma/fra/CommuniquesPress/ANP-EO_Note_d_information.pdf
# Coordinates are inherited local scene units, assumed approximately metres. No georeferencing verified.
# No external textures or photos embedded. Dimensions except reported slipway area are estimates.
WorldInfo { title "Imsouane - Port de peche" info [ "Photographic reconstruction; not a survey", "Original terrain unchanged" ] }
NavigationInfo { type [ "EXAMINE", "WALK", "FLY", "ANY" ] headlight FALSE speed 4 visibilityLimit 6500 }
Background { skyAngle [ 1.25, 1.57 ] skyColor [ 0.27 0.53 0.77, 0.64 0.80 0.90, 0.83 0.88 0.89 ] groundColor [ 0.13 0.36 0.43 ] }
DirectionalLight { direction -0.45 -0.85 0.3 color 1 0.94 0.82 intensity 0.85 ambientIntensity 0.35 }
DirectionalLight { direction 0.65 -0.4 -0.55 color 0.72 0.84 1 intensity 0.35 }
'''
header+=camera('01 Hafen - Vogelperspektive',( -62,145,-135),(76,3,55),.70)+camera('02 Hafen - Slipanlage',(-2,22,10),(72,5,70),.75)+camera('03 Kai und Wasserturm',(65,7,3),(104,10,32),.85)+camera('04 Mole und Hafenbecken',(39,16,-75),(84,4,25),.78)+camera('05 Imsouane - gesamte Landschaft',(-800,1900,-2750),(50,10,450),.72)+camera('06 Fischerquartier',(151,18,143),(77,8,98),.8)
water='DEF Atlantik Shape { appearance Appearance { material Material { diffuseColor 0.105 0.42 0.52 ambientIntensity 0.5 specularColor 0.55 0.68 0.7 shininess 0.45 } } geometry IndexedFaceSet { solid FALSE coord Coordinate { point [ -2200 0.02 -1600, -2200 0.02 2800, 2000 0.02 2800, 2000 0.02 -1600 ] } coordIndex [ 0 1 2 3 -1 ] } }\n'
# reconstruct output grouped; preserve source groups verbatim except removed near houses.
result=header+'DEF N0_Imsouane Group { children [\n'+terr+water+rock+houses+veg+coast+'DEF Hafen_Rekonstruktion Group { children [\n'+'\n'.join(out)+'\n] }\n] }\n'
(P/'imsouane-hafen-rekonstruktion.wrl').write_text(result)
# structural QA: original terrain byte equality, delimiters, DEF/USE resolution.
assert terr in result
clean=re.sub(r'#[^\n]*|"(?:\\.|[^"\\])*"','',result); stack=[]
for c in re.findall(r'[{}\[\]]',clean):
 if c in '{[':stack.append(c)
 else: assert stack and stack.pop()=={'}':'{',']':'['}[c]
assert not stack
seen=set()
for op,n in re.findall(r'\b(DEF|USE)\s+([\w-]+)',clean):
 if op=='DEF': assert n not in seen,n;seen.add(n)
 else:assert n in seen,n
print('output',len(result),'DEFs',len(seen),'boats',boat_index,'terrain sha',hashlib.sha256(terr.encode()).hexdigest())
# plan QA and user overview, not a renderer screenshot
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
fig,ax=plt.subplots(figsize=(9,9));tt=tri.Triangulation(pts[:,0],pts[:,2],faces); ax.set_facecolor('#35819a'); ax.tricontourf(tt,pts[:,1],levels=[0,1,2,3,4,5,6,8,10,15,30,100,300],cmap=ListedColormap(['#c7b392','#cbb89a','#c6ad8b','#c8ad87','#c2a680','#b99b77','#b39770','#a98d67','#a38762','#8e805e','#837853','#766b4e']),extend='neither');
for name,xy,c in plan: ax.fill(*np.array(xy).T,facecolor=c,edgecolor='#5a4d40',lw=.6)
for x,z in [(103,28),(47,-47)]:ax.plot(x,z,'o',color='#8bcbb7',ms=7,markeredgecolor='#414b43')
for i,a in enumerate([-6,2,10,17]):
 for b in [-15,-9,-3,3,9,15]:
  x,z=rp(a,b); ax.plot([x-u[0]*2.6,x+u[0]*2.6],[z-u[1]*2.6,z+u[1]*2.6],color='#164f84',lw=3,solid_capstyle='round')
for txt,xy,xytext in [('Slipanlage (1.700 m²)',(50.5,57.8),(-17,95)),('Kai / Wasserturm',(103,28),(136,6)),('Molenfeuer',(47,-47),(-7,-63)),('Fischhalle',(104,103),(137,125)),('Fischerlager',(119,70),(152,82))]: ax.annotate(txt,xy,xytext,fontsize=9,color='#233b43',bbox=dict(boxstyle='round,pad=.25',fc='white',alpha=.9,ec='none'),arrowprops=dict(arrowstyle='-',color='#34494e'))
ax.set(xlim=(-25,185),ylim=(-80,170),aspect='equal',xlabel='Lokale X-Koordinate (m, angenommen)',ylabel='Lokale Z-Koordinate (m, angenommen)');ax.set_title('Imsouane · Rekonstruktionsentwurf\nGrundriss der neu modellierten Hafenbauteile',loc='left',fontweight='bold');ax.grid(alpha=.12);fig.savefig(P/'imsouane-hafen-grundriss.png',dpi=150,bbox_inches='tight');plt.close(fig)
