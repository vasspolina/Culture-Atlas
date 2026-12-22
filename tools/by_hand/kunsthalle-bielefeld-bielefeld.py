"""Kunsthalle Bielefeld, Artur-Ladebeck-Strasse 5, Bielefeld (Philip Johnson, opened 1968; refurbished 2002).

A cube on a square plan clad in red Main sandstone: three storeys above ground and two below (Wikipedia). The two
upper storeys read outside as one closed stone box that overhangs a glazed ground floor set back behind a row of
stone piers; the corners are open under the overhang. Low glass skylight sheds stand on the flat roof.

Sources: OpenStreetMap way "Kunsthalle" (building=public, height 16.5, a 30.3 by 29.4 m square turned 30 degrees,
with eight skylight parts on the roof) and the 3.3 m red stone garden wall (way 110742806) that carries the
north-west face on toward the sculpture park; the reflection pool (way 28093200) lies north-east of the building.
Photographs seen: Wikimedia Commons "Kunsthalle_Bielefeld_Mai_2014_2.JPG" (entrance side and garden wall),
"Kunsthalle_Bielefeld,_2019,_Ansicht_vom_Skulpturenpark.jpg" (north-east face square-on across the pool),
"Luftbild_Kunsthalle_Bielefeld.jpg" (from the Sparrenburg, showing the roof sheds) and "Kunsthalle_Bielefeld.jpg".
Published: plan square, storey counts, the 16.5 m height (OSM), the wall's 3.3 m (OSM). Estimated: the box's
underside at 8.5 m (the closed band is about 8 m of the 30 m width in the square-on photograph), the ground floor's
2.2 m setback, pier sizes and positions (north-east face measured off the 2019 photograph, the other faces
given a like rhythm), the skylight sheds 0.8 m high.

Frame: h.site(30) at the building's west corner: `along` runs north-north-east along the north-west (street and
entrance) face, `out` runs south-east into the building, in metres. The square is 0..30.3 along, 0..29.4 out.
"""

LAT, LON = 52.018072, 8.525852
L, W = 30.3, 29.4
TOP, SOFFIT = 16.5, 8.5
INSET = 2.2       # glazed ground floor behind the box edge
PIER, PIN = 1.2, 0.5   # pier width; pier face behind the box edge


def draw(h):
    s = h.site(30, LAT, LON)
    part = h.part
    p = []
    # The glazed ground floor, set back under the overhang.
    p.append(part(s.box(INSET, L - INSET, INSET, W - INSET), 0, SOFFIT))
    # The closed stone box of the two upper storeys.
    p.append(part(s.box(0, L, 0, W), SOFFIT, TOP))
    # Stone piers under the box edge, standing clear of the corners.
    a0, a1, o0, o1 = PIN, PIN + PIER, W - PIN - PIER, W - PIN
    ne = [W - x for x in (4.3, 10.1, 21.0, 23.1, 26.2)]   # north-east face (along = L), off the photograph from its left (south-east) end
    for c in ne:
        p.append(part(s.box(L - PIN - PIER, L - PIN, c - PIER / 2, c + PIER / 2), 0, SOFFIT))
    for c in (5.0, 11.0, 19.5, 25.5):        # south-west face (along = 0), as out
        p.append(part(s.box(a0, a1, c - PIER / 2, c + PIER / 2), 0, SOFFIT))
    for c in (5.0, 11.0, 19.5, 25.5):        # north-west and south-east faces, as along
        p.append(part(s.box(c - PIER / 2, c + PIER / 2, a0, a1), 0, SOFFIT))
        p.append(part(s.box(c - PIER / 2, c + PIER / 2, o0, o1), 0, SOFFIT))
    # Skylight sheds on the roof, from the OSM roof parts, raised to what the aerial shows.
    for q in SHEDS:
        p.append(part(s.ring(q), TOP, TOP + 0.8, 0.8, 'gabled'))
    # The red stone garden wall carrying the north-west face on toward the sculpture park.
    p.append(part(s.box(L, 61.0, -0.1, 0.5), 0, 3.3))
    o = [s.box(0, L, 0, W)]
    # Its mark: the closed stone box over the row of piers, as from the pool.
    mark = ['...........',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#.#....#.#',
            '.#.#....#.#',
            '.#.#....#.#',
            '.#.#....#.#',
            '###########']
    # From the sculpture park across the pool, looking south-west at the north-east face.
    return {'o': o, 'p': p, 'v': 210, 'g': mark}


# OSM roof parts as (along, out) corners, converted once from their [lon, lat] rings in this frame.
_RAW = [
    [[8.526131, 52.018195], [8.526274, 52.018141], [8.526225, 52.018091], [8.526081, 52.018144]],
    [[8.526057, 52.018141], [8.526219, 52.018083], [8.526175, 52.018036], [8.526014, 52.018095]],
    [[8.526183, 52.018255], [8.526298, 52.018215], [8.526258, 52.018173], [8.526145, 52.018212]],
    [[8.526324, 52.018205], [8.526372, 52.018189], [8.526335, 52.018145], [8.526286, 52.018163]],
    [[8.526038, 52.018059], [8.526118, 52.018032], [8.526092, 52.018002], [8.526011, 52.018029]],
    [[8.52628, 52.018098], [8.526324, 52.018083], [8.526239, 52.017989], [8.526195, 52.018004]],
    [[8.526078, 52.018287], [8.526126, 52.01827], [8.526066, 52.0182], [8.526017, 52.018218]],
]


def _sheds():
    import math
    k = math.cos(math.radians(LAT)) * 111320
    b = math.radians(30)
    u, v = (math.sin(b), math.cos(b)), (math.cos(b), -math.sin(b))
    out = []
    for ring in _RAW:
        pts = []
        for lon, lat in ring:
            e, n = (lon - LON) * k, (lat - LAT) * 111320
            pts.append((e * u[0] + n * u[1], e * v[0] + n * v[1]))
        out.append(pts)
    return out


SHEDS = _sheds()
