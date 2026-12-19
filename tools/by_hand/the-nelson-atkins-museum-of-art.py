"""Nelson-Atkins Museum of Art, 4525 Oak Street, Kansas City (Wight and Wight, 1930 to 1933; Bloch Building Steven Holl
with Chris McVoy, 2007).

There is no mapped file for this record. OpenStreetMap (relation 15394221, read from the API on 18 Dec 2026) outlines the
1933 building well, with its porticoes and corner pavilions, and the five glass lenses of the Bloch Building to the east,
but gives no heights; those outlines are kept here as they are. Published: the old building is 390 ft by 175 ft
(120 m by 53 m, Wikipedia), and the small lenses stand 27 to 34 ft (8 to 10 m) above the lawn. Estimated: the cornice at
20 m above the north plaza, the attic over the south portico 5 m above it, the lower one over the north entrance, the
copper roof of Rozzelle Court, the glass ribs over Kirkwood Hall and the lobby lens stepping from 13.5 m down to 7 m, all
from the photographs (Wikimedia Commons: the south portico from the lawn, "South facade KCMO lawn.JPG"; the north front
across the reflecting pool, with the lobby lens, "Nelson-Atkins Museum of Art - panorama of facade.jpg"; the end
facade, "Side facade - Nelson-Atkins Museum of Art - DSC08014.JPG"; the lobby lens at night, "Nelson-night-lens.jpg") and
from Esri aerial imagery, where the roof plan and the shadows of the building and the lenses were measured. The galleries
under the lawn are not drawn. `along` runs east along the long facade (bearing 92.4, as the building is turned);
`out` runs south, to the lawn and Brush Creek; the pin, at the middle of the old building, is on it.
"""

OLD = [[-94.5816325, 39.044751], [-94.5814317, 39.0447447], [-94.5814255, 39.0447589], [-94.5811319, 39.0447466],
       [-94.5811346, 39.0447073], [-94.5811162, 39.0447065], [-94.5810938, 39.0447039], [-94.5808487, 39.0446973],
       [-94.5808268, 39.0446965], [-94.5808015, 39.0446957], [-94.5807993, 39.0447359], [-94.5805064, 39.0447264],
       [-94.5805072, 39.0447118], [-94.5803061, 39.0447052], [-94.5803013, 39.0447943], [-94.5802975, 39.0448652],
       [-94.580277, 39.0448645], [-94.5802681, 39.0450295], [-94.5802958, 39.0450304], [-94.5802874, 39.0451866],
       [-94.5804773, 39.0451928], [-94.5804784, 39.0451714], [-94.5807903, 39.0451815], [-94.5807892, 39.0452015],
       [-94.5808357, 39.045203], [-94.5808347, 39.0452217], [-94.5810494, 39.0452287], [-94.5810505, 39.045208],
       [-94.5810989, 39.0452096], [-94.5810999, 39.0451905], [-94.5814198, 39.0452007], [-94.5814187, 39.0452211],
       [-94.5816019, 39.0452269], [-94.5816098, 39.0450759], [-94.5816391, 39.0450768], [-94.5816482, 39.0449033],
       [-94.5816246, 39.0449026], [-94.5816325, 39.044751]]
LOBBY = [[-94.5801187, 39.044997], [-94.5800052, 39.0450082], [-94.5800369, 39.0452336], [-94.5800418, 39.0452685],
         [-94.5800108, 39.0456941], [-94.5802179, 39.0457025], [-94.5802438, 39.0453548], [-94.5801392, 39.0450982],
         [-94.5801187, 39.044997]]
LENSES = [
    [[-94.5799375, 39.0445203], [-94.5799131, 39.0444215], [-94.5799473, 39.0444214], [-94.5801087, 39.0444211],
     [-94.5802469, 39.0443783], [-94.5802824, 39.0444652], [-94.5802543, 39.0444775], [-94.5801375, 39.0445289],
     [-94.5799876, 39.0445225], [-94.5799375, 39.0445203]],
    [[-94.5799677, 39.0442696], [-94.5798943, 39.0442131], [-94.5799124, 39.0441653], [-94.5799401, 39.0441477],
     [-94.5799949, 39.0441366], [-94.5801431, 39.0441316], [-94.5802101, 39.0441294], [-94.5802097, 39.0441986],
     [-94.5799871, 39.0442385], [-94.5799677, 39.0442696]],
    [[-94.5798341, 39.0439511], [-94.5797888, 39.0438613], [-94.5798484, 39.0438215], [-94.5800975, 39.0438143],
     [-94.580134, 39.0438133], [-94.580181, 39.0438038], [-94.580205, 39.0438946], [-94.5801443, 39.0439068],
     [-94.5801296, 39.0439098], [-94.5798997, 39.0439269], [-94.5798341, 39.0439511]],
    [[-94.5802123, 39.043597], [-94.5801397, 39.0435911], [-94.579941, 39.043575], [-94.5797707, 39.0435987],
     [-94.5797599, 39.0435845], [-94.5797354, 39.0435632], [-94.5797009, 39.0435344], [-94.579688, 39.0434873],
     [-94.5797135, 39.0434648], [-94.5797287, 39.0434599], [-94.579924, 39.0434468], [-94.5802347, 39.0434797],
     [-94.5802123, 39.043597]],
]


def draw(h):
    s = h.site(92.4, 39.04497, -94.58096)
    part = h.part
    p = []
    # The old building to its cornice, on the mapped outline.
    p.append([[OLD], 0, 20.0, 0, '', None, 0])
    # The central spine over Kirkwood Hall: the tall attic over the south portico (seen from the lawn), the lower block
    # behind the north entrance, and between them the hall's glass roof, ridged east to west.
    p.append(part(s.box(-13.5, 12.5, 10.5, 29.5), 20.0, 25.0))
    p.append(part(s.box(-13.0, 14.0, -28.0, -12.5), 20.0, 22.5))
    p.append(part(s.box(-13.0, 13.5, -12.5, 10.5), 20.0, 23.0, 3.0, 'gabled'))
    # Rozzelle Court to the west: a copper roof sloping up to a flat glass top.
    p.append(part(s.box(-42.0, -13.5, -15.0, 14.0), 20.0, 23.5, 3.5, 'mansard'))
    # The small court to the east under its skylight.
    p.append(part(s.box(28.5, 36.0, -4.5, 7.0), 20.0, 21.5))
    # The middles of the two end facades, raised a little over their engaged columns.
    p.append(part(s.box(-59.0, -55.0, -11.5, 7.0), 20.0, 21.5))
    p.append(part(s.box(55.0, 59.5, -6.5, 11.5), 20.0, 21.5))

    # The Bloch Building: the lobby lens beside the old building, stepping down to the south, cut from its mapped outline.
    n = h.site(0, 39.04497, -94.58096)       # along = north, out = east, metres from the pin
    lobby = [n.of(q) for q in LOBBY[:-1]]

    def cut(poly, lo, hi):
        """The piece of a polygon (along, out) between along = lo and along = hi."""
        for bound, keep in ((lo, lambda a: a >= lo), (hi, lambda a: a <= hi)):
            out = []
            for i, c in enumerate(poly):
                d = poly[i - 1]
                if keep(c[0]) != keep(d[0]):
                    t = (bound - d[0]) / (c[0] - d[0])
                    out.append((bound, d[1] + t * (c[1] - d[1])))
                if keep(c[0]):
                    out.append(c)
            poly = out
        return n.ring(poly)
    p.append(part(cut(lobby, 45.0, 90.0), 0, 13.5))
    p.append(part(cut(lobby, 25.0, 45.0), 0, 10.5))
    p.append(part(cut(lobby, 0.0, 25.0), 0, 7.0))
    # The four lenses down the slope, each about 9 m above the lawn.
    for ring in LENSES:
        p.append([[ring], 0, 9.0, 0, '', None, 0])
    # Its mark: the south front, the attic over the six-column portico, and the steps.
    mark = ['...#####...',
            '...#####...',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '.#########.',
            '###########']
    # Seen from the lawn to the south, as in the photographs: the camera looks north at the portico.
    return {'o': [OLD, LOBBY] + LENSES, 'p': p, 'v': 2, 'g': mark}
