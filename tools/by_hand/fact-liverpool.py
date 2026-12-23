"""FACT (Foundation for Art and Creative Technology), 88 Wood Street, Liverpool: cinemas and galleries in the
Ropewalks, by Austin-Smith:Lord (engineer Buro Happold, contractor Mowlem), opened 2003.

Sources: OpenStreetMap way 196580458 (name FACT, 88 Wood Street, wikidata Q15218283), whose footprint is kept as the
outline, its rounded east corner drawn as one smooth curve; Wikimedia Commons "FACT Liverpool exterior.jpg" (the
curved front, looking north-west along Wood Street) and "FACT Liverpool.JPG" (the curved corner head-on, red
entrance pod). Building magazine gives six storeys. The photographs show one block clad in grey metal panels, a
glazed ground floor about 5 m high, a big curved glass screen over the entrance and a ribbed plant enclosure on the
roof. No heights are published: the parapet at 23 m (six storeys, ground floor double height) and the roof plant
to 26 m are estimates scaled from the photographs; the plant's position on the roof is estimated.

`along` runs south-east (128 deg) along the Wood Street front from the north corner, where FACT meets the Swan Inn
(along = 0), towards the curved corner on Ropewalks Square; `out` runs south-west, from the Wood Street front
(out = 0) to the back.
"""

OSM = [[-2.9778723, 53.4024378], [-2.9776648, 53.4023404], [-2.9775593, 53.4022902], [-2.9775297, 53.4022584],
       [-2.9775255, 53.4022332], [-2.9775456, 53.4021915], [-2.9776098, 53.4021232], [-2.9777345, 53.4019894],
       [-2.977917, 53.402049], [-2.9779001, 53.4020655], [-2.9779903, 53.4021095], [-2.9780172, 53.4020981],
       [-2.9781867, 53.4021919], [-2.9780366, 53.4023091]]


def draw(h):
    s = h.site(128, OSM[0][1], OSM[0][0])
    part = h.part
    pts = [s.of(q) for q in OSM]
    # The corner: one smooth curve from the Wood Street front (corner 1) round to the square front (corner 6),
    # with the two straight fronts' meeting point as its control point.
    a1, o1 = pts[1]
    a6, o6 = pts[6]
    a7, o7 = pts[7]
    # Wood Street front runs along out = o1 (from 0 to 1); the square front runs through 6 and 7.
    t = (o1 - o6) / (o7 - o6)
    ca, co = a6 + t * (a7 - a6), o1
    curve = []
    for i in range(13):
        u = i / 12
        curve.append(((1 - u) ** 2 * a1 + 2 * u * (1 - u) * ca + u * u * a6,
                      (1 - u) ** 2 * o1 + 2 * u * (1 - u) * co + u * u * o6))
    plan = [pts[0]] + curve + pts[7:]
    ring = s.ring(plan)

    p = []
    # Glazed ground floor, then the panel-clad block above it, the curve included.
    p.append(part(ring, 0, 5.0))
    p.append(part(ring, 5.0, 23.0))
    # The red entrance pod at the foot of the curve.
    m = curve[5]
    p.append(part(s.box(m[0] - 2.5, m[0] + 2.5, m[1] - 1.0, m[1] + 1.2), 0, 4.2))
    # Roof plant: the ribbed enclosure and a smaller plant box behind the Wood Street front.
    p.append(part(s.box(9.0, 19.0, 9.0, 18.0), 23.0, 26.0, 1.5, 'round'))
    p.append(part(s.box(1.5, 7.0, 3.0, 9.0), 23.0, 25.0))
    p.append(part(s.box(-2.0, 6.0, 16.0, 22.0), 23.0, 24.5))

    mark = [
        '...........',
        '.#######...',
        '##########.',
        '###########',
        '##.....####',
        '##.....####',
        '##.....####',
        '###########',
        '###########',
        '#...##....#',
        '#...##....#',
    ]
    return {'o': [ring], 'p': p, 'v': 260, 'g': mark}
