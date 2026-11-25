"""Diagnose the supplied static exports. All writes go to docs/diagnose."""
import csv
import hashlib
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.tri as tri
import numpy as np
from matplotlib.lines import Line2D
from pyproj import Transformer
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/diagnose"
ORIGINAL = ROOT / "data/original/imsouane-szene.wrl"
ARCHIVE = ROOT / "scenes/archive"
PROJECT = Transformer.from_crs(4326, 32629, always_xy=True)
ORIGIN = np.array(PROJECT.transform(-9.822, 30.838))
NUM = r"[-+\d.eE]+"
MOLE_CONTROLS = [(0, 1), (1, 24), (4, 42), (7, 56), (8, 78)]
TOKEN = re.compile(rb'#[^\r\n]*|"(?:\\.|[^"\\])*"|[{}]')


def terrain_block(data):
    """Validate the complete ancestry and return the literal bytes of the DEF node."""
    start = data.index(b"DEF N1_Gelande Group {")
    stack = []
    for match in TOKEN.finditer(data, 0, start):
        if match[0] == b"{":
            stack.append(data[max(0, match.start()-60):match.start()].rstrip().split()[-2:])
        elif match[0] == b"}":
            stack.pop()
    if stack not in ([], [[b"N0_Imsouane", b"Group"]]):
        raise ValueError(f"Unexpected terrain ancestry: {stack}")
    depth = 0
    for match in TOKEN.finditer(data, start):
        depth += (match[0] == b"{") - (match[0] == b"}")
        if match[0] == b"}" and depth == 0:
            return data[start:match.end()]
    raise ValueError("Unclosed terrain")


def array_field(block, name, dtype=float):
    field = re.search(r"\b" + name + r"\s*\[([^\]]+)\]", block)[1]
    return np.fromstring(field.replace(",", " "), sep=" ", dtype=dtype)


def mesh(scene, name):
    start = scene.index("DEF " + name + " Shape")
    end = scene.find("DEF ", start + 4)
    block = scene[start:end if end >= 0 else None]
    return array_field(block, "point").reshape(-1, 3), block


def project(coords):
    coords = np.array(coords)
    return np.stack(PROJECT.transform(coords[..., 0], coords[..., 1]), axis=-1) - ORIGIN


def fit(source, target, parity):
    """Row-vector similarity. Force the requested determinant sign."""
    a, b = source-source.mean(0), target-target.mean(0)
    u, singular, vt = np.linalg.svd(a.T @ b)
    sign = np.array([1, parity * np.sign(np.linalg.det(u @ vt))])
    scale = (singular @ sign) / np.sum(a*a)
    matrix = scale * (u * sign) @ vt
    offset = target.mean(0) - source.mean(0) @ matrix
    error = np.linalg.norm(source @ matrix + offset - target, axis=1) / scale
    return matrix, offset, error


def positions(scene, name):
    return np.array(re.findall(r"DEF " + name + r"\s+Transform\s*\{\s*translation\s+(" +
                               NUM + r")\s+(" + NUM + r")\s+(" + NUM + ")", scene), dtype=float)


def write_json(name, contents):
    (OUT / name).write_text(json.dumps(contents, ensure_ascii=False, indent=2, allow_nan=False)
                            + "\n", encoding="utf8")


def write_reference_lines(features, geo, matrix, offset, height):
    """Drape source outlines onto the unchanged triangle mesh, skipping uncovered segments."""
    colors = {"Gebaeude":"1 0.7 0.14", "Weg":"0.96 0.94 0.85", "Kueste":"0.1 0.95 1",
              "Mole":"0.98 0.35 0.18", "Wasserturm":"0.2 1 0.5"}
    output = ["#VRML V2.0 utf8", "# OSM-Prueflinien, horizontal registriert. Y = Terrain + 0.35.",
              "# (c) OpenStreetMap contributors, ODbL https://www.openstreetmap.org/copyright"]
    for key, feature in features.items():
        tags = feature["properties"]
        kind = {"breakwater":"Mole", "water_tower":"Wasserturm"}.get(tags.get("man_made"))
        if not kind:
            kind = next((name for tag, name in [("building","Gebaeude"), ("highway","Weg")]
                         if tag in tags), "Kueste" if tags.get("natural") == "coastline" else None)
        if not kind or feature["geometry"]["type"] == "Point":
            continue
        geom = LineString(geo[key]).intersection(box(-210,-160,450,850))
        if geom.is_empty:
            continue
        parts = geom.geoms if geom.geom_type == "MultiLineString" else [geom]
        points, indices = [], []
        for part in parts:
            if part.geom_type != "LineString":
                continue
            coords = np.asarray(part.segmentize(2.0).coords) @ matrix + offset
            elevations = height(*coords.T)
            group = []
            for (x,z), y in zip(coords, elevations):
                if np.ma.is_masked(y):
                    if len(group) >= 2:
                        indices.extend(group + [-1])
                    group = []
                else:
                    group.append(len(points))
                    points.append(f"{x:.3f} {y+.35:.3f} {z:.3f}")
            if len(group) >= 2:
                indices.extend(group + [-1])
        if indices:
            name = kind + "_" + key.replace("/", "_")
            output.extend([f"DEF {name} Shape {{ appearance Appearance {{ material Material {{",
                           f"emissiveColor {colors[kind]} }} }} geometry IndexedLineSet {{",
                           "coord Coordinate { point [", ",\n".join(points), "] }",
                           "coordIndex [", " ".join(map(str,indices)), "] } }"])
    (OUT / "osm-prueflinien.wrl").write_bytes(("\n".join(output)+"\n").encode("utf8"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    original = ORIGINAL.read_bytes()
    terrain = terrain_block(original)
    digest = hashlib.sha256(original).hexdigest()
    if digest != BASE_HASH:
        raise ValueError("Originaldatei weicht vom Übergabestand ab")
    inventory = {}
    for path in [ORIGINAL, *sorted((ROOT / "scenes").rglob("*.wrl"))]:
        data = path.read_bytes()
        if terrain_block(data) != terrain:
            raise ValueError(f"Terrain verändert: {path.name}")
        inventory[path.relative_to(ROOT).as_posix()] = {
            "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
            "viewpoints": data.count(b"Viewpoint {"), "shapes": data.count(b"Shape {")}
    raw = json.loads((ROOT / "data/osm/imsouane.geojson").read_text(encoding="utf8"))
    features = {f["id"]: f for f in raw["features"]}
    geo = {k: project(f["geometry"]["coordinates"][0] if f["geometry"]["type"] == "Polygon"
                      else f["geometry"]["coordinates"]) for k, f in features.items()}
    source = original.decode("utf8")
    v3 = (ARCHIVE / "v3-osm.wrl").read_text(encoding="utf8")
    v4 = (ARCHIVE / "v4-korrigiert.wrl").read_text(encoding="utf8")
    ground, block = mesh(terrain.decode("utf8"), "Mesh_0")
    indices = array_field(block, "coordIndex", int).reshape(-1, 4)
    assert (indices[:, 3] == -1).all()
    triangles = indices[:, :3]
    # A mesh with vertical/duplicate faces cannot be used as a terrain height field.
    height_mesh = tri.Triangulation(ground[:, 0], ground[:, 2], triangles)
    height = tri.LinearTriInterpolator(height_mesh, ground[:, 1])

    # Hand-identified homologous corners of the perimeter; rock numbers, not array order.
    rocks = {int(m[1]): np.array([float(m[2]), float(m[3])]) for m in
             re.finditer(r"DEF N\d+_Hafenmole_(\d+) Transform \{\s+translation (\S+) \S+ (\S+)", source)}
    pairs = MOLE_CONTROLS
    mole = geo["way/680020276"]
    src = mole[[a for a, b in pairs]]
    dst = np.array([rocks[b] for a, b in pairs])
    fits = [fit(src, dst, sign) for sign in (-1, 1)]
    M, t, errors = min(fits, key=lambda f: np.mean(f[2]**2))
    inv = np.linalg.inv(M)
    scale = np.linalg.norm(M[0])
    to_map = lambda xz: (xz-t) @ inv
    beacon = positions(source, "N89_Turm")[0, [0, 2]]
    real_beacon = geo["node/3380847982"]
    control = np.linalg.norm(to_map(beacon)-real_beacon)
    map_ground = to_map(ground[:, [0, 2]])
    map_mesh = tri.Triangulation(*map_ground.T, triangles)

    # Waterline control from the original terrain and mapped coastline; sample at fixed intervals.
    fig, ax = plt.subplots()
    contour = ax.tricontour(map_mesh, ground[:, 1], levels=[0.02])
    waterline = unary_union([LineString(c) for c in contour.allsegs[0] if len(c) > 1])
    plt.close(fig)
    window = box(-140, -130, 200, 180)
    coast_errors = []
    coast_samples = []
    for key, feature in features.items():
        if feature["properties"].get("natural") == "coastline":
            line = LineString(geo[key]).intersection(window)
            for along in np.arange(0, line.length, 5):
                sample = line.interpolate(along)
                coast_samples.append(sample)
                coast_errors.append(sample.distance(waterline))

    # Buildings: compare polygons by source ID. Also recover the old V3 transformation
    # independently of vertex order, to separate registration errors from extrusion errors.
    buildings = {}
    ids = re.findall(r"DEF OSM_Gebaeude_(\d+) Shape", v3)
    for osm_id in ids:
        pts, _ = mesh(v3, "OSM_Gebaeude_" + osm_id)
        footprint = Polygon(pts[:len(pts)//2, :][:, [0, 2]])
        buildings[osm_id] = (Polygon(geo["way/"+osm_id]), footprint, pts)
    centroids = lambda i: np.array([list(item[i].centroid.coords)[0] for item in buildings.values()])
    old_M, old_t, old_errors = min((fit(centroids(0), centroids(1), s) for s in [-1, 1]),
                                  key=lambda f: np.mean(f[2]**2))
    old_inv = np.linalg.inv(old_M)
    rows = []
    overlaps = []
    for osm_id, (osm, footprint, pts) in buildings.items():
        ring = np.array(footprint.exterior.coords)
        registered = Polygon(to_map(ring))
        historical = Polygon((ring-old_t) @ old_inv)
        rect = np.array(osm.minimum_rotated_rectangle.exterior.coords)
        edges = np.diff(rect, axis=0)
        lens = np.linalg.norm(edges, axis=1)
        long = edges[np.argmax(lens)]
        angle = float(np.degrees(np.arctan2(*long)) % 180)
        corners = height(*ring.T)
        tags = features["way/"+osm_id]["properties"]
        rows.append([osm_id, round(osm.area,2), round(lens.max(),2), round(lens.min(),2),
                     round(angle,1), round(registered.centroid.distance(osm.centroid),2),
                     round(registered.hausdorff_distance(osm),2), round(historical.hausdorff_distance(osm),4),
                     round(float(np.ptp(pts[:,1])),2), tags.get("height",""), tags.get("building:levels",""),
                     round(float(corners.max()-pts[:,1].min()),2) if corners.count() else ""])
        for other, (_, second, _) in buildings.items():
            if other > osm_id and footprint.intersects(second):
                area = footprint.intersection(second).area / scale**2
                if area > 0.01:
                    overlaps.append([osm_id, other, round(area, 2)])
    with (OUT / "gebaeude.csv").open("w", encoding="utf8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow("osm_id flaeche_m2 laenge_m breite_m azimut_gitternord_grad lageversatz_m rand_hausdorff_m rand_v3_eigenfit_m modellhoehe_y osm_height osm_levels terrain_ueber_wandfuss_max_ecken_y".split())
        writer.writerows(rows)
    report = {
        "crs": "EPSG:32629", "originEN": ORIGIN.tolist(), "originLonLat": [-9.822, 30.838],
        "formula": "[X,Z] = ([E,N]-originEN) @ matrix + offset; Y up",
        "matrix": M.tolist(), "offset": t.tolist(), "units_per_grid_m": scale,
        "fit_controls": [{"way_vertex_zero_based": a, "rock_number": b, "residual_m": round(err, 3)}
                         for (a,b), err in zip(pairs, errors)],
        "fit_rms_m_by_sign": {str(sign): np.mean(f[2]**2)**0.5 for sign,f in zip([-1,1],fits)},
        "beacon_check_m": control, "coast_window_EN_relative_m": list(window.bounds),
        "coast_samples_5m": len(coast_errors), "coast_median_m": np.median(coast_errors),
        "coast_p95_m": np.percentile(coast_errors,95),
        "terrain_sha256": hashlib.sha256(terrain).hexdigest(), "terrain_points": len(ground),
        "terrain_faces": len(triangles), "scenes": inventory,
        "v3_osm_buildings": len(rows), "v3_building_fit_rms_m": np.mean(old_errors**2)**0.5,
        "v3_building_matrix": old_M.tolist(), "v3_building_offset": old_t.tolist(),
        "building_overlaps_m2": overlaps, "harbour": {}}
    # Test both sides away from the fitted structure. Same OSM test points for both transforms.
    subsets = {"Westufer": [p for p in coast_samples if p.x < -30],
               "Ostufer": [p for p in coast_samples if p.x > 70]}
    report["coast_holdouts"] = {}
    for side, subset in subsets.items():
        tests = {}
        for label, mat, off in [("Molenpassung", M, t), ("V3", old_M, old_t)]:
            in_plot = to_map(np.array([[p.x,p.y] for p in subset]) @ mat + off)
            dist = [Point(q).distance(waterline)*scale/np.linalg.norm(mat[0]) for q in in_plot]
            tests[label] = {"n":len(dist), "median_m":np.median(dist), "p95_m":np.percentile(dist,95)}
        report["coast_holdouts"][side] = tests
    fig, axes = plt.subplots(1,2,figsize=(12,6.5),layout="constrained")
    levels = [-100,0.02,2,5,10,25,300]
    colors = ["#a7d2d8","#f2ddab","#e5cb99","#d7b782","#c4aa83","#ad9c80"]
    for ax, title, xrange, yrange in zip(axes, ["Halbinsel und Ortslage","Mole, Kai und Slipanlage"],
            [(-155,265),(-30,120)],[(-105,390),(-88,138)]):
        ax.tricontourf(map_mesh, ground[:,1], levels=levels, colors=colors)
        for key,f in features.items():
            tags = f["properties"]
            g = geo[key]
            if f["geometry"]["type"] == "Point":
                continue
            if "building" in tags:
                ax.fill(*g.T, color="#976346", ec="#664530", lw=.4)
            elif "highway" in tags:
                ax.plot(*g.T,color="#8a8174",lw=.8)
            elif tags.get("natural") == "coastline":
                ax.plot(*g.T,color="#086478",lw=1.4)
        ax.plot(*mole.T,color="#313b42",lw=1.5)
        for _, footprint, _ in buildings.values():
            ax.plot(*to_map(np.array(footprint.exterior.coords)).T,color="#775265",lw=.55)
        ax.plot(*geo["way/1534708217"].T,color="#186c59",lw=1.5)
        ax.scatter(*src.T,marker="+",c="#111",s=45,zorder=5)
        ax.plot(*real_beacon,"*",color="black",ms=9)
        ax.plot(*to_map(beacon),"o",mfc="none",mec="#a22349",ms=10)
        ax.set(xlim=xrange,ylim=yrange,aspect="equal",title=title,xlabel="Ost ab Bezugspunkt [m]")
        ax.annotate("N",xy=(.94,.95),xytext=(.94,.82),xycoords="axes fraction",
                    ha="center",arrowprops=dict(arrowstyle="-|>",color="#132e3a"))
    axes[0].set_ylabel("Nord ab Bezugspunkt [m] · UTM 29N")
    for label,scene,color in [("V3",v3,"#1f4986"),("V4",v4,"#b32151")]:
        slip, slipblock = mesh(scene, "Foto_Slipanlage")
        indices = array_field(slipblock, "coordIndex", int)
        faces = np.split(indices, np.flatnonzero(indices == -1) + 1)
        slip_shape = unary_union([Polygon(to_map(slip[f[:-1]][:,[0,2]])) for f in faces if len(f)])
        axes[1].plot(*slip_shape.exterior.xy,color=color,lw=1.7,label=label+" Slip")
        kai, _ = mesh(scene, "Foto_Kai_Belag")
        quay = Polygon(to_map(kai[:len(kai)//2, :][:,[0,2]]))
        if label == "V3":
            axes[1].plot(*quay.exterior.xy,color="#32454e",lw=1,ls="--",label="Kai V3/V4")
        ground_y = height(slip[:,0],slip[:,2])
        delta = slip[:,1] - ground_y
        boats = positions(scene,r"Fischerboot_Instanz_\d+")
        afloat = boats[np.isclose(boats[:,1],.1)]
        axes[1].scatter(*to_map(afloat[:,[0,2]]).T,marker="o",color=color,s=13)
        bottom = height(afloat[:,0],afloat[:,2])
        report["harbour"][label] = {
            "slip_area_map_m2":slip_shape.area,"slip_to_quay_gap_m":slip_shape.distance(quay),
            "slip_terrain_delta_y_min_max":[float(delta.min()),float(delta.max())],
            "slip_vertices_below_ground":int(np.sum(delta < -.01)),
            "boats_y_0_1":len(afloat),"boats_y_0_1_on_dry_ground":int(np.sum(bottom>.02)),
            "slip_building_overlaps_m2":{k:round(a,2) for k,(_,poly,_) in buildings.items()
                if (a:=slip_shape.intersection(Polygon(to_map(np.array(poly.exterior.coords)))).area)>.01}}
    for i,(a,b) in enumerate(pairs):
        axes[1].annotate(str(b),src[i],xytext=(3,4),textcoords="offset points",fontsize=8)
    axes[1].legend(loc="upper right",bbox_to_anchor=(1,.80),fontsize=8)
    handles = [Line2D([],[],color=c,label=l,lw=3) for c,l in [
        ("#086478","OSM-Küste"),("#976346","Gebäude"),("#8a8174","Wege"),("#313b42","Mole")]]
    axes[0].legend(handles=handles,loc="upper left",fontsize=8)
    fig.suptitle("Imsouane  /  Abgleich mit dem Originalterrain",fontsize=16)
    fig.supxlabel("Gitternord oben · + = Molensteine · ★ / ○ = Feuer OSM / Original · Punkte = Wasserboote V3/V4\n"
                  "Braun = OSM-Baukörper · violette Umrisse = V3 · grün = Wasserturm · Weiß = außerhalb des Terrainnetzes\n"
                  "© OpenStreetMap contributors · ODbL · www.openstreetmap.org/copyright · 25.11.2026", fontsize=9)
    fig.savefig(OUT/"nordabgleich.png",dpi=160)
    plt.close(fig)
    write_json("registrierung.json", report)
    write_reference_lines(features, geo, M, t, height)
    print(f"{len(rows)} Gebäude, {len(triangles)} Terrainflächen. Ergebnisse in {OUT}")


BASE_HASH = "fdf1c8de61711a849c03aec595fd3ef0a6e2e804864d4f0b19973628843d028b"
if __name__ == "__main__":
    main()
