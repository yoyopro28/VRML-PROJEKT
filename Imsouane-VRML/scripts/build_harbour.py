"""Rebuild the port, starting from the original export and the local OSM extract."""
import hashlib
import json
import re

import matplotlib.pyplot as plt
import matplotlib.tri as mtri
import numpy as np
from shapely import STRtree, constrained_delaunay_triangles, get_parts
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import split, unary_union

from registration import BASE_HASH, MOLE_CONTROLS, ORIGINAL, OUT, ROOT, array_field, fit, mesh, project, terrain_block

WORK = ROOT / "scenes/miniprojekt.wrl"
# Extent in local UTM metres relative to (-9.822, 30.838).
PORT = box(-22, -82, 183, 228)
WATER = 0.02


def vec(values):
    return " ".join(f"{v:.5f}".rstrip("0").rstrip(".") or "0" for v in values)


def material(color):
    return f"appearance Appearance {{ material Material {{ diffuseColor {color} }} }}"


def indexed(name, points, faces, color):
    vertices = ",\n".join(vec(p) for p in points)
    indices = ",\n".join(" ".join(map(str,face))+" -1" for face in faces)
    return (f"DEF {name} Shape {{ {material(color)} geometry IndexedFaceSet {{ "
            f"convex FALSE solid FALSE coord Coordinate {{ point [\n{vertices}\n] }} "
            f"coordIndex [\n{indices}\n] }} }}\n")


def primitive(name, pos, geometry, color, yaw=0):
    return (f"DEF {name} Transform {{ translation {vec(pos)} rotation 0 1 0 {yaw:.6f} children "
            f"[ Shape {{ {material(color)} geometry {geometry} }} ] }}\n")


def prism(name, poly, top, bottom, color):
    ring = np.array(orient(poly, sign=-1).exterior.coords[:-1])
    n = len(ring)
    points = [(x,level(x,z),z) for level in (top,bottom) for x,z in ring]
    faces = [list(range(n)),list(reversed(range(n,2*n)))]
    faces += [[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)]
    return indexed(name,points,faces,color)


class Ground:
    def __init__(self, source):
        vertices, block = mesh(terrain_block(source).decode("utf8"),"Mesh_0")
        indices = array_field(block,"coordIndex",int).reshape(-1,4)[:,:3]
        tri = mtri.Triangulation(vertices[:,0],vertices[:,2],indices)
        self.y = mtri.LinearTriInterpolator(tri,vertices[:,1])
        self.triangles = [Polygon(p[:,[0,2]]) for p in vertices[indices]]
        self.index = STRtree(self.triangles)

    def fragments(self, polygon):
        for i in sorted(self.index.query(polygon)):
            for part in get_parts(polygon.intersection(self.triangles[i])):
                if part.geom_type == "Polygon" and part.area > 1e-8:
                    pieces = get_parts(constrained_delaunay_triangles(part)) if part.interiors else [part]
                    for piece in pieces:
                        yield np.array(orient(piece, sign=-1).exterior.coords[:-1])

    def cover(self, name, polygon, offset, color):
        points, faces = [], []
        for ring in self.fragments(polygon):
            faces.append(list(range(len(points),len(points)+len(ring))))
            points.extend((x,float(self.y(x,z))+offset,z) for x,z in ring)
        if not faces:
            raise ValueError(f"No terrain at {name}")
        return indexed(name,points,faces,color)

    def interval(self, polygon):
        samples = np.concatenate(list(self.fragments(polygon)))
        heights = self.y(*samples.T)
        return float(heights.min()),float(heights.max())


def source_projection(source, features):
    ring = project(features["way/680020276"]["geometry"]["coordinates"][0])
    rocks = {int(n):[float(x),float(z)] for n,x,z in re.findall(
        r"DEF N\d+_Hafenmole_(\d+) Transform \{\s+translation (\S+) \S+ (\S+)",source)}
    # Same control identities as the diagnostic, recomputed solely from original and OSM.
    src = np.array([ring[i] for i,_ in MOLE_CONTROLS])
    dst = np.array([rocks[n] for _,n in MOLE_CONTROLS])
    matrix, offset, _ = min((fit(src,dst,s) for s in (-1,1)),key=lambda f:np.mean(f[2]**2))
    return matrix,offset


def camera(name, pos, target):
    forward = np.asarray(target)-pos
    forward /= np.linalg.norm(forward)
    right = np.cross(forward,[0,1,0])
    right /= np.linalg.norm(right)
    rotation = np.column_stack([right,np.cross(right,forward),-forward])
    angle = np.arccos(np.clip((np.trace(rotation)-1)/2,-1,1))
    axis = np.array([rotation[2,1]-rotation[1,2],rotation[0,2]-rotation[2,0],
                     rotation[1,0]-rotation[0,1]])/(2*np.sin(angle))
    return f'Viewpoint {{ description "{name}" position {vec(pos)} orientation {vec(axis)} {angle:.8f} fieldOfView 0.76 }}\n'


def plan_registration(mole, west, beacon):
    # JICA vol. 2 PDF page 6 at 2800 px width, unrotated, origin at upper left.
    pixels = np.array([[710,693],[421,815],[1405,670],[1911,670]])
    by_north = west[:-1][west[:-1,1].argsort()]
    targets = np.array([mole[[0,8]].mean(0),mole[[1,7]].mean(0),
                        by_north[:2].mean(0),by_north[-2:].mean(0)])
    matrix, offset, _ = fit(pixels,targets,-1)
    en = lambda p: np.asarray(p) @ matrix + offset
    return en, {"fit_m":np.linalg.norm(en(pixels)-targets,axis=1).round(2).tolist(),
                "m_per_px":float(np.linalg.norm(matrix[0])),
                "beacon_holdout_m":float(np.linalg.norm(en([430,1044])-beacon))}


def ramp_outline(en, xz, ground):
    # 22 m clear width at inland end; the 1996 section points toward the SW water access.
    head = en([[1292,744],[1323,885]]).mean(0)
    toe_hint = en([[838,834],[886,1054]]).mean(0)
    along = toe_hint-head
    along /= np.linalg.norm(along)
    across = np.array([-along[1],along[0]])
    toes = []
    for side in np.linspace(-11,11,17):
        line_origin = head + side*across
        # Find the first submerged point on the original mesh, then bisect the crossing.
        distances = np.arange(0,131,1.0)
        samples = xz(line_origin + distances[:,None]*along)
        levels = ground.y(*samples.T)
        hits = np.flatnonzero(np.ma.filled(levels < WATER-.13,False))
        if not len(hits) or hits[0]==0:
            raise ValueError("Slipanschluss am Wasser nicht bestimmbar.")
        lo,hi = distances[hits[0]-1:hits[0]+1]
        for _ in range(18):
            mid = (lo+hi)/2
            if ground.y(*xz(line_origin+mid*along)) < WATER-.13:
                hi = mid
            else:
                lo = mid
        toes.append(line_origin + hi*along)
    poly = Polygon([head-11*across,*toes,head+11*across])
    return poly,head,along,across,np.array(toes)


def buildings(nodes, footprints, ground):
    dimensions = {}
    for key, polygon in footprints.items():
        name = "Haus_OSM_"+key.split("/")[1]
        low, high = ground.interval(polygon)
        base = high+.12
        h = {"way/331035554":4.9,"way/331040212":3.5,"way/331040210":3.7}.get(key,3.4)
        dimensions[key] = {"wall_height_estimated_y": h, "terrain_y_range": [round(low,2),round(high,2)]}
        nodes.append(prism(name+"_Sockel",polygon,lambda x,z:base,lambda x,z:low-.15,"0.57 0.50 0.41"))
        nodes.append(prism(name,polygon,lambda x,z:base+h,lambda x,z:base,
                           "0.75 0.64 0.53" if key=="way/331035554" else "0.76 0.56 0.43"))
        if key == "way/331035554":
            # Candidate fish hall: a shallow ridge inside the mapped outline (JICA sheet 63).
            rect = np.array(polygon.minimum_rotated_rectangle.exterior.coords)
            edges = np.diff(rect,axis=0)
            lengths = np.linalg.norm(edges,axis=1)
            axis = edges[np.argmax(lengths)]/lengths.max()
            normal = np.array([-axis[1],axis[0]])
            centre = rect[:-1].mean(0)
            ridge_line = LineString([centre-axis*50,centre+axis*50])
            def roof_height(x,z):
                fraction = abs((np.array([x,z])-centre)@normal)/(lengths.min()/2)
                return base+h+.12+.45*max(0,1-fraction)
            for i,half in enumerate(split(polygon,ridge_line).geoms):
                nodes.append(prism(f"{name}_Dach_{i}",half,roof_height,lambda x,z:base+h,"0.87 0.80 0.69"))
        else:
            nodes.append(prism(name+"_Dach",polygon,lambda x,z:base+h+.16,lambda x,z:base+h,"0.87 0.80 0.69"))
        if key not in ("way/331040210","way/331040212"):
            continue
        # Repeat door bays along the long facade facing the common boat yard.
        ring = np.array(polygon.exterior.coords)
        edges = np.diff(ring,axis=0)
        lengths = np.linalg.norm(edges,axis=1)
        candidates = np.flatnonzero(lengths > lengths.max()*.85)
        yard = footprints["way/331035554"].centroid
        i = min(candidates,key=lambda k:Point((ring[k]+ring[k+1])/2).distance(yard))
        direction = edges[i]/lengths[i]
        normal = np.array([-direction[1],direction[0]])
        if polygon.contains(Point((ring[i]+ring[i+1])/2+normal*.1)):
            normal = -normal
        for j,d in enumerate(np.arange(2.2,lengths[i]-1.5,4.4)):
            x,z = ring[i]+direction*d+normal*.045
            nodes.append(primitive(f"{name}_Tor_{j}",[x,base+1.12,z],"Box { size 2.1 2.24 0.07 }",
                                   "0.12 0.34 0.42",-np.arctan2(direction[1],direction[0])))
    return dimensions


def boat_model():
    # Stations along the keel. Box seats and open gunwales remain legible in oblique views.
    stations = [(-2.45,.16),(-1.63,.78),(0,.88),(1.4,.63),(2.45,.035)]
    pts = [(x,y,z) for z,w in stations for x,y in [(-w,.49),(-w*.65,.12),(0,0),(w*.65,.12),(w,.49)]]
    faces = [[5*i+j,5*i+j+1,5*i+j+6,5*i+j+5] for i in range(4) for j in range(4)]
    faces += [[4,3,2,1,0],[20,21,22,23,24]]
    items = [indexed("Bootsschale",pts,faces,"0.08 0.32 0.55")]
    for j,z in enumerate([-1.0,.35,1.3]):
        items.append(primitive(f"Sitz_{j}",[0,.34,z],"Box { size 1.15 0.10 0.29 }","0.69 0.59 0.43"))
    return "DEF Fischerboot Group { children [\n"+"".join(items)+"] }"


def quay_passage(quay, ramp, xz, ground, deck):
    """Grade a narrow connection between the quay edge and the draped slip surface."""
    points, faces, en_ring = [], [], []
    for i,north in enumerate(np.linspace(22,26,5)):
        section = LineString([[-30,north],[140,north]])
        west = quay.intersection(section).bounds[2]
        east = ramp.intersection(section).bounds[0]
        if not west < east:
            raise ValueError("Kai und Slip haben keinen eindeutigen Übergang.")
        end_y = float(ground.y(*xz([east,north])))+.09
        en_ring.append([[west,north],[east,north]])
        for j,u in enumerate(np.linspace(0,1,9)):
            x,z = xz([(1-u)*west+u*east,north])
            y = max((1-u)*deck+u*end_y,float(ground.y(x,z))+.09)
            points.append((x,y,z))
            if i and j:
                k = i*9+j
                faces.append([k-10,k-9,k,k-1])
    for edge in [list(range(9)),list(range(36,45))]:
        for a,b in zip(edge,edge[1:]):
            pts = [points[a],points[b]]
            k=len(points)
            points.extend((x,float(ground.y(x,z))-.1,z) for x,y,z in pts)
            faces.append([a,b,k+1,k])
    return indexed("Kai_Slip_Verbindung_geschaetzt",points,faces,"0.71 0.63 0.53"),Polygon(
        [pair[0] for pair in en_ring]+[pair[1] for pair in reversed(en_ring)])


def original_context(original, workarea, occupied, replacement_houses):
    # Keep the original N0 and terrain verbatim. The export's house groups are self-contained.
    scene = original[original.index("DEF N0_Imsouane"):]
    def houses(match):
        x,_,z = map(float,re.search(r"translation ([^\n]+)",match[0])[1].split())
        return "" if workarea.covers(Point(x,z)) or replacement_houses.distance(Point(x,z))<12 else match[0]
    scene = re.sub(r"(?ms)^        DEF N\d+_Haus_\d+ Group \{.*?^        \}\n",houses,scene)
    # The export's nearby decorative groups include their own DEF definitions.
    scene = re.sub(r"(?ms)^    DEF N(?:88_Leuchtturm|93_Fischerboote|166_Sonnenschirme|1585_Flagge) Group \{.*?^    \}\n","",scene)
    # Hide original props that pierce the new port surfaces. Keep DEF/USE scope for outer scenery.
    def props(match):
        x,_,z = map(float,re.search(r"translation ([^\n]+)",match[0])[1].split())
        if occupied.distance(Point(x,z)) < 2:
            return "        Switch { whichChoice -1 choice [\n"+match[0]+"        ] }\n"
        return match[0]
    return re.sub(r"(?ms)^        DEF N\d+_(?:Vegetation|Strandfelsen|Strandfigur)_\d+ (?:Group|Transform) \{.*?^        \}\n",props,scene)


def build():
    raw = ORIGINAL.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=BASE_HASH:
        raise ValueError("Unerwarteter Originalstand")
    source = raw.decode("utf8")
    features = {f["id"]:f for f in json.loads((ROOT/"data/osm/imsouane.geojson").read_text(encoding="utf8"))["features"]}
    M,t = source_projection(source,features)
    xz = lambda p: np.asarray(p)@M+t
    inv = np.linalg.inv(M)
    ground = Ground(raw)
    rings = {k:project(f["geometry"]["coordinates"][0]) for k,f in features.items() if f["geometry"]["type"]=="Polygon"}
    polygons = {k:Polygon(r) for k,r in rings.items() if "building" in features[k]["properties"] and PORT.covers(Polygon(r).centroid)}
    local = lambda p: Polygon(xz(p.exterior.coords),[xz(h.coords) for h in p.interiors])
    footprints = {k:local(p) for k,p in polygons.items()}
    built = unary_union(list(footprints.values()))
    for key,poly in footprints.items():
        for other,p in footprints.items():
            if key<other and poly.intersection(p).area>.01:
                raise ValueError(f"Gebäudeüberschneidung {key} / {other}")
    mole = rings["way/680020276"]
    beacon = project(features["node/3380847982"]["geometry"]["coordinates"])
    tower_polygon = Polygon(rings["way/1534708217"])
    tower = np.array(tower_polygon.centroid.coords[0])
    en, plan_stats = plan_registration(mole,rings["way/331040212"],beacon)
    ramp, head, along, across, toes = ramp_outline(en,xz,ground)
    slip = local(ramp)
    if slip.intersection(built).area>.01:
        raise ValueError("Gebäude auf der Slipanlage")
    # Reference breakwater, with a narrower crown inside the mapped rock perimeter.
    core = Polygon(mole)
    crown = local(core.buffer(-2.4,join_style="mitre"))
    nodes = [prism("Molenkrone_OSM_680020276",crown,lambda x,z:3.70,lambda x,z:-1.0,"0.71 0.66 0.55")]
    cx,cz = xz(beacon)
    for name,y,r,h,col in [("Fuss",3.95,.48,.50,"0.78 0.73 0.62"),("Schaft",6.1,.21,4.0,"0.69 0.22 0.17"),
                           ("Laterne",8.23,.31,.32,"1 0.87 0.62")]:
        nodes.append(primitive("Molenfeuer_"+name,[cx,y,cz],f"Cylinder {{ radius {r} height {h} }}",col))
    coast = project(features["way/8692549"]["geometry"]["coordinates"])
    # Seaward quay edge: contiguous segment of coastline starting at the eastern mole root.
    start = int(np.argmin(np.linalg.norm(coast-mole[8],axis=1)))
    step = 1 if coast[start+1,1]>coast[start-1,1] else -1
    edge = [coast[start+i*step] for i in range(7)]
    quay_en = Polygon([mole[0],*edge,tower+[12,11],tower+[-11,13]])
    quay = local(quay_en).difference(slip)
    if quay.geom_type!="Polygon" or not quay.contains(Point(xz(tower))):
        raise ValueError("Kai/Wasserturm-Anschluss prüfen")
    quay_top = max(ground.interval(quay)[1]+.12,3.70)
    rad = np.sqrt(tower_polygon.area/np.pi)*np.linalg.norm(M[0])
    cx,cz = xz(tower)
    for name,offset,r,h,col in [("Schaft",5.2,rad,10.4,"0.78 0.43 0.40"),
            ("Tank",10.96,rad*1.25,1.15,"0.25 0.65 0.64"),("Dach",11.73,rad*.9,.40,"0.35 0.70 0.68")]:
        nodes.append(primitive("Wasserturm_"+name,[cx,quay_top+offset,cz],f"Cylinder {{ radius {r:.3f} height {h} }}",col))
    # Connect the quay level to the crown at the mapped landward cross-section.
    root = mole[[0,8]].mean(0)
    land = tower-root
    land /= np.linalg.norm(land)
    side = np.array([-land[1],land[0]])*2.1
    link = local(Polygon([root-land*4-side,root-land*4+side,root+land*6+side,root+land*6-side]))
    def link_top(x,z):
        p = (np.array([x,z])-t)@inv
        return 3.72 + np.clip(((p-root)@land+4)/10,0,1)*(quay_top-3.70)
    # Cut a notch in the platform so the connecting slope is exposed along its length.
    nodes.append(prism("Kai_Wasserturm",quay.difference(link),lambda x,z:quay_top,lambda x,z:-1,"0.68 0.55 0.40"))
    nodes.append(prism("Kai_Molenzugang",link,link_top,lambda x,z:-1,"0.72 0.66 0.54"))
    passage, passage_en = quay_passage(quay_en,ramp,xz,ground,quay_top)
    nodes.append(passage)
    # Yard bounded by the historical head of the slip and mapped building rows.
    yard = local(Polygon([head-11*across,head+11*across,en([1940,930]),en([1940,710]),en([1340,710])]).convex_hull)
    yard = yard.difference(built).difference(slip)
    for i,part in enumerate(get_parts(yard)):
        if part.area>1:
            nodes.append(ground.cover(f"Bootshof_{i}",part,.055,"0.73 0.65 0.52"))
    nodes.append(ground.cover("Slipanlage_Entwurfsnaeherung",slip,.09,"0.72 0.61 0.51"))
    dimensions = buildings(nodes,footprints,ground)
    for key, polygon in polygons.items():
        edges = np.diff(polygon.minimum_rotated_rectangle.exterior.coords,axis=0)
        lengths = np.linalg.norm(edges,axis=1)
        de,dn = edges[np.argmax(lengths)]
        dimensions[key].update({
            "length_m":round(lengths.max(),2), "width_m":round(lengths.min(),2),
            "azimuth_grid_deg_mod_180":round(np.degrees(np.arctan2(de,dn))%180,1),
            "centre_relative_EN_m":np.round(polygon.centroid.coords[0],2).tolist(),
        })
    # Map footways and access roads only inside this port work area.
    obstructions = unary_union([built,slip,quay,crown,yard,link,local(passage_en)])
    for key,f in features.items():
        kind = f["properties"].get("highway")
        if not kind or f["geometry"]["type"]!="LineString": continue
        road = LineString(project(f["geometry"]["coordinates"])).intersection(PORT)
        if road.is_empty: continue
        width = 1.5 if kind in {"path","footway","steps"} else 4.0
        for i,part in enumerate(get_parts(road.buffer(width/2,cap_style="flat"))):
            if part.geom_type!="Polygon": continue
            for j,p in enumerate(get_parts(local(part).difference(obstructions))):
                if p.geom_type=="Polygon" and p.area>.5:
                    nodes.append(ground.cover(f"Weg_{key.split('/')[1]}_{i}_{j}",p,.065,"0.62 0.57 0.49"))
    model = boat_model()
    heading = along@M
    yaw = np.arctan2(*heading)
    count = 0
    for d in np.arange(6,68,7):
        for s in [-7,-2.3,2.3,7]:
            p = head+d*along+s*across
            if not ramp.buffer(-3).covers(Point(p)): continue
            center = xz(p)
            # Pitch the bow to the local slope and seat the keel on the draped surface.
            fore = xz(p+2.45*along); aft = xz(p-2.45*along)
            pitch = -np.arctan2(float(ground.y(*fore)-ground.y(*aft)),np.linalg.norm(fore-aft))
            y = float(ground.y(*center))+.12
            nodes.append(f"DEF Ruderboot_{count:02} Transform {{ translation {vec([center[0],y,center[1]])} rotation 0 1 0 {yaw:.6f} children [ Transform {{ rotation 1 0 0 {pitch:.6f} children [ {model if count==0 else 'USE Fischerboot'} ] }} ] }}")
            count+=1
    scope = local(PORT)
    context = original_context(source,scope,obstructions,built)
    ocean = indexed("Atlantik",[(-3500,WATER,-3000),(-3500,WATER,3500),(3500,WATER,3500),(3500,WATER,-3000)],[[0,1,2,3]],"0.13 0.46 0.52")
    header = ('#VRML V2.0 utf8\n# Originalexport + OSM, JICA-Entwurf und Fotovergleich; siehe docs/Hafenvergleich.md\n'
              '# Map data (c) OpenStreetMap contributors, ODbL https://www.openstreetmap.org/copyright\n'
              'WorldInfo { title "Imsouane - Hafen am Originalterrain" }\n'
              'NavigationInfo { type ["EXAMINE","WALK","FLY","ANY"] headlight FALSE visibilityLimit 8000 }\n'
              'Background { skyColor [.48 .71 .82] }\nDirectionalLight { direction -.4 -.9 .25 intensity .85 ambientIntensity .42 }\n'
              'DirectionalLight { direction .75 -.50 -.58 color .82 .88 1 intensity .45 }\n')
    for name, en_pos, h, aim, level in [
        ("Hafen vom Becken",(185,-119),121,(47,72),4),("Von der Mole zum Bootshof",(49,-53),11,(49,93),4),
        ("Von der Slipanlage zum Turm",(71,84),13,(33,18),7),("Hof und Gebaeudezeilen",(9,247),103,(71,123),5),
        ("Halbinsel und Dorf",(-290,-250),340,(55,160),7)]:
        x,z=xz(en_pos); tx,tz=xz(aim)
        header+=camera(name,np.array([x,h,z]),[tx,level,tz])
    result = (header+context+ocean+"DEF Hafen_Neubau Group { children [\n"+"\n".join(nodes)+"\n] }\n").encode("utf8")
    if terrain_block(result)!=terrain_block(raw): raise ValueError("Terrain verändert")
    seen = set()
    for op,name in re.findall(rb"\b(DEF|USE)\s+([\w-]+)",result):
        if (op==b"USE" and name not in seen) or (op==b"DEF" and name in seen):
            raise ValueError(f"Ungültige Referenz {name!r}")
        seen.add(name)
    temp = WORK.with_suffix(".wrl.tmp")
    temp.write_bytes(result);temp.replace(WORK)
    report = {"original_sha256":BASE_HASH,"plan":plan_stats,"buildings":dimensions,
              "slip_area_m2":round(ramp.area,1),"slip_toe_terrain_y":np.round(ground.y(*xz(toes).T),3).tolist(),
              "quay_top_y":round(quay_top,2),"boats_illustrative":count,"tower_radius_scene":round(rad,2)}
    (OUT/"hafen-neu.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
    fig,ax=plt.subplots(figsize=(7.2,8.0),layout="constrained")
    ax.set_facecolor("#f3ead7")
    def fill(poly,color,label):
        ax.fill(*poly.exterior.xy,fc=color,ec="#424b49",lw=.7,label=label)
    line=LineString(coast).intersection(box(-55,-90,185,230))
    for part in get_parts(line): ax.plot(*part.xy,color="#147785",lw=1.6)
    for i,p in enumerate(polygons.values()): fill(p,"#bd967e","Gebäude · OSM" if not i else None)
    fill(core,"#777e78","Mole · OSM"); fill(tower_polygon,"#5fa89e","Wasserturm · OSM")
    ax.plot(*beacon,"*",color="#802d27",label="Molenfeuer · OSM")
    fill(ramp,"#dbb582","Slip · Plan und Terrain")
    fill(passage_en,"#dfc9a0","Übergang · angenähert")
    ax.plot(*quay_en.exterior.xy,color="#a46147",ls="--",label="Kai · angenähert")
    for i,points in enumerate([[[800,632],[942,632],[942,680],[800,680],[800,632]],
                               [[946,644],[1310,644],[1310,691],[946,691],[946,644]]]):
        ax.plot(*en(points).T,color="#966a93",ls=":",label="Historische Westzeile · offen" if not i else None)
    ax.scatter(*toes.T,s=7,c="#1b6070")
    ax.annotate("N",xy=(.93,.97),xytext=(.93,.88),xycoords="axes fraction",ha="center",arrowprops={"arrowstyle":"-|>"})
    ax.set(xlim=(-35,183),ylim=(-85,228),aspect="equal",xlabel="Ost ab Bezugspunkt [m]",ylabel="Nord ab Bezugspunkt [m]",title="Imsouane · Platzierung am Originalterrain")
    ax.legend(loc="lower right",fontsize=8)
    fig.supxlabel("Gitternord · UTM 29N · Nullpunkt 30,838° N / 9,822° W\n© OpenStreetMap contributors · ODbL · www.openstreetmap.org/copyright",fontsize=8)
    fig.savefig(OUT/"hafen-neu.png",dpi=150); plt.close(fig)
    print(json.dumps(report,ensure_ascii=False))

if __name__=="__main__":
    build()
