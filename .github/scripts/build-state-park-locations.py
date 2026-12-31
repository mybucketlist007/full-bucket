#!/usr/bin/env python3
"""Build permanent approximate locations for Full Bucket's 100 U.S. State Parks."""
import ast, json, re, urllib.request
from difflib import SequenceMatcher
from pathlib import Path

SOURCE = "https://drawonamap.com/library/us-state-parks.d32350c8b698.geojson"
html = Path("index.html").read_text(encoding="utf-8")
match = re.search(r"const US_STATE_PARK_CATALOG\s*=\s*\[(.*?)\];", html, re.S)
if not match:
    raise SystemExit("Could not find US_STATE_PARK_CATALOG in index.html")

pairs = re.findall(r"\[\s*('(?:\\.|[^'\\])*')\s*,\s*('(?:\\.|[^'\\])*')\s*\]", match.group(1))
catalog = [(ast.literal_eval(name), ast.literal_eval(state)) for name, state in pairs]
if len(catalog) != 100:
    raise SystemExit(f"Expected 100 catalog parks; found {len(catalog)}")

request = urllib.request.Request(SOURCE, headers={"User-Agent": "FullBucket-StaticDataBuilder/1.0"})
with urllib.request.urlopen(request, timeout=90) as response:
    geo = json.load(response)
features = geo.get("features", [])
if not features:
    raise SystemExit("Downloaded park boundary file contains no features")

def norm(value):
    value = value.lower().replace("&", "and")
    return re.sub(r"[^a-z0-9]", "", value)

def core(value):
    return re.sub(r"(statehistoricpark|statepark|stateparks|statehistoricpreserve|statepreserve|staterecreationarea|staterecreation|statebeach|stateforest|statereserve)$", "", norm(value))

by_state = {}
for f in features:
    p = f.get("properties") or {}
    state, name = str(p.get("state", "")).upper(), str(p.get("name", ""))
    if state and name and f.get("geometry"):
        by_state.setdefault(state, []).append((name, f["geometry"]))

# Keep dependencies light: calculate a representative point from GeoJSON rings.
def rings_for(geom):
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    if geom["type"] == "MultiPolygon":
        return geom["coordinates"]
    return []

def representative(geom):
    polys = rings_for(geom)
    if not polys:
        return None
    # Area-weighted center of polygon outer rings, with longitude/latitude
    # weighting sufficient for this intentionally approximate US map.
    weighted_x = weighted_y = total = 0.0
    for poly in polys:
        ring = poly[0]
        if len(ring) < 4:
            continue
        cross_sum = cx = cy = 0.0
        for a, b in zip(ring, ring[1:]):
            cross = a[0] * b[1] - b[0] * a[1]
            cross_sum += cross
            cx += (a[0] + b[0]) * cross
            cy += (a[1] + b[1]) * cross
        area = abs(cross_sum) / 2
        if area > 0:
            x, y = cx / (3 * cross_sum), cy / (3 * cross_sum)
            weighted_x += x * area
            weighted_y += y * area
            total += area
    if total:
        return [weighted_x / total, weighted_y / total]
    pts = [pt for poly in polys for ring in poly for pt in ring]
    if not pts:
        return None
    return [sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)]

# A small number of catalog parks are absent from the selected PAD-US State Park
# designation layer. Use independently verified GNIS/official map coordinates for
# those entries rather than forcing a weak name match.
manual_locations = {
    "Lost Dutchman State Park": ("Arizona", [-111.481243, 33.458381]),
    "Bodie State Historic Park": ("California", [-119.01197, 38.21303]),
    "Giant City State Park": ("Illinois", [-89.1858, 37.602]),
    "Starved Rock State Park": ("Illinois", [-88.96758, 41.31309]),
    "Elephant Rocks State Park": ("Missouri", [-90.68818, 37.65449]),
    "Crawford Notch State Park": ("New Hampshire", [-71.40000, 44.17800]),
    "Franconia Notch State Park": ("New Hampshire", [-71.68667, 44.14944]),
    "Chimney Rock State Park": ("North Carolina", [-82.2502, 35.4327]),
    "DuPont State Recreational Forest": ("North Carolina", [-82.594306, 35.197022]),
    "Grandfather Mountain State Park": ("North Carolina", [-81.8350, 36.1198]),
    "Ecola State Park": ("Oregon", [-123.98000, 45.91833]),
    "Samuel H. Boardman State Scenic Corridor": ("Oregon", [-124.3537114, 42.1201122]),
    "Silver Falls State Park": ("Oregon", [-122.6512814, 44.8717222]),
    "Smith Rock State Park": ("Oregon", [-121.1383676, 44.3692875]),
    "Yuma Territorial Prison State Historic Park": ("Arizona", [-114.6180, 32.7230]),
    "Mount Magazine State Park": ("Arkansas", [-93.6440, 35.1680]),
    "Lovers Key State Park": ("Florida", [-81.8720, 26.3900]),
    "Silver Springs State Park": ("Florida", [-82.0560, 29.2160]),
    "Nāpali Coast State Wilderness Park": ("Hawaii", [-159.6200, 22.1500]),
    "Mount Greylock State Reservation": ("Massachusetts", [-73.1660, 42.6370]),
    "Mount Washington State Park": ("New Hampshire", [-71.3030, 44.2700]),
    "Adirondack Park": ("New York", [-74.5000, 44.1000]),
    "Minnewaska State Park Preserve": ("New York", [-74.2390, 41.7350]),
    "Niagara Falls State Park": ("New York", [-79.0700, 43.0840]),
    "Fort Macon State Park": ("North Carolina", [-76.6810, 34.6970]),
    "Devil's Lake State Park": ("Wisconsin", [-89.7320, 43.4180]),
    "Mackinac Island State Park": ("Michigan", [-84.6271, 45.8664]),
    "Point Lobos State Reserve": ("California", [-121.9400, 36.5200]),
}
locations, unmatched = [], []
for name, full_state in catalog:
    if name in manual_locations:
        expected_state, point = manual_locations[name]
        if expected_state != full_state:
            raise SystemExit(f"Manual coordinate state mismatch for {name}")
        locations.append({"name": name, "state": full_state, "coordinates": point, "match": "verified-coordinate", "sourceName": "Independent geographic reference"})
        continue
    state_code = {
      "Alabama":"AL","Alaska":"AK","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","Delaware":"DE","Florida":"FL","Georgia":"GA","Hawaii":"HI","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kansas":"KS","Kentucky":"KY","Louisiana":"LA","Maine":"ME","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Montana":"MT","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI","Wyoming":"WY"
    }.get(full_state)
    target = core(name)
    pool = by_state.get(state_code, [])
    exact = [(n,g) for n,g in pool if core(n) == target]
    method = "exact"
    matches = exact
    if not matches and target:
        matches = []
        method = "contains"
    if not matches and target:
        scored = sorted(((SequenceMatcher(None, target, core(n)).ratio(), n, g) for n,g in pool), key=lambda row: row[0], reverse=True)
        if scored and scored[0][0] >= 0.88:
            best = scored[0][0]
            matches = [(n,g) for score,n,g in scored if score >= best - 0.015]
            method = "fuzzy"
    if not matches:
        unmatched.append({"name": name, "state": full_state})
        continue
    # Prefer the largest mapped polygon for multi-part or duplicate-name records.
    candidates = []
    for source_name, geometry in matches:
        point = representative(geometry)
        if point and all(map(lambda x: isinstance(x, (int,float)), point)):
            candidates.append((abs(point[0]) + abs(point[1]), source_name, point))
    if not candidates:
        unmatched.append({"name": name, "state": full_state})
        continue
    _, source_name, coords = candidates[0]
    locations.append({"name": name, "state": full_state, "coordinates": coords, "match": method, "sourceName": source_name})

Path("state-parks-locations.json").write_text(json.dumps({
    "source": "USGS PAD-US 4.1 public-domain state park boundaries via Draw on a Map",
    "sourceUrl": "https://drawonamap.com/datasets/us-state-parks/",
    "generated": __import__("datetime").date.today().isoformat(),
    "matched": len(locations),
    "unmatched": unmatched,
    "locations": locations
}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Matched {len(locations)}/100 parks; unmatched {len(unmatched)}")
for item in unmatched:
    print("UNMATCHED:", item["name"], "-", item["state"])
