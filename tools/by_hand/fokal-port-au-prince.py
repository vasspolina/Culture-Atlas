"""FOKAL, Port-au-Prince: the foundation's own building, its Centre culturel at 143 Avenue Christophe, Bas Peu de Choses.

FOKAL (Fondasyon Konesans ak Libète) chose the site in 2001 and opened the building in 2003; it was designed by the
Haitian architect Gaylord Esper (fokal.org, "Centre culturel" and "30 ans de FOKAL - Le Centre culturel"). It holds the
foundation's offices, the Monique Calixte library, the 130-seat FOKAL-Unesco hall, a cybercafé and exhibition rooms,
with a car park of about forty places beside it. Gangs broke into it in the last week of March 2025; FOKAL had moved to
remote work a year before. No source says the building was destroyed, so it is drawn as it stood.

The building is a block of four storeys: a ground floor behind broad front steps, three upper floors of louvred bands,
a tall orange blade wall at the north-east end of the front carrying the FOKAL banner, and a white steel space frame
that runs along the top of the front, down its south-west corner and over a strip of the roof along the car-park side.

Where it stands: OpenStreetMap way 203161601 (name Fondasyon Konesans ak Libète (FOKAL)), a block about 36 by 25 to 27 m whose
short north-west side faces Avenue Christophe. Bing and Esri aerial views show its flat roof on that outline, with two
square skylights, a striped band along the south-west side (the space frame) and the car park to the south-west. The
record's pin (18.532001, -72.335187) lies on the roof.

Sources: the OSM outline (used for the footprint and wall lines); Bing and Esri World Imagery tiles; FOKAL's own
photographs "couverture_fokal_site.jpg" (the front from the Avenue Christophe gate, looking south-east, buses in the car
park on the right), "FOKAL_Site.jpg" (low view of the orange wall and the space frame) and "BITT.jpg" (the orange
banner wall from the street). Published: architect, date, footprint. Estimated from the photographs (storeys counted,
the 27 m front as scale): main block 15.5 m, orange wall 18 m, space frame 15.5 to 17 m, the orange wall about 9 m
wide, the ground floor set back about 2 m under the floors above, the skylights placed from the aerial views.

Frame: origin at the mapped west corner; `along` runs north-east (bearing 46) along the front on Avenue Christophe,
`out` runs south-east into the depth of the building. The mapped block is a little skewed, so `box` lays
metres along the front (0..27) and into the depth (0..36) onto its four corners.
"""


def draw(h):
    s = h.site(46, 18.5320498, -72.3353948)
    P = h.part
    o = [[-72.3353948, 18.5320498], [-72.3351659, 18.531806], [-72.334984, 18.5319517],
         [-72.3352083, 18.5322193], [-72.3353948, 18.5320498]]
    # the mapped block is not quite square (front 27 m, back 25 m, depth 36 to 38 m), so a position is given as
    # metres along the front (0..27) and metres into the depth (0..36) and laid onto the mapped corners
    w, n, so, e = (0.0, 0.0), s.of(o[3]), s.of(o[1]), s.of(o[2])
    W, D = 27.0, 36.0

    def pt(a, d):
        u, v = a / W, d / D
        fa = w[0] + (n[0] - w[0]) * u, w[1] + (n[1] - w[1]) * u
        ba = so[0] + (e[0] - so[0]) * u, so[1] + (e[1] - so[1]) * u
        return (fa[0] + (ba[0] - fa[0]) * v, fa[1] + (ba[1] - fa[1]) * v)

    def box(a0, a1, d0, d1):
        return s.ring([pt(a0, d0), pt(a1, d0), pt(a1, d1), pt(a0, d1)])

    B = W - 9                # where the orange wall begins
    parts = [
        # ground floor set back behind the front steps, glazed bay
        P(box(0, B, 2, D), 0, 4.5),
        # the three upper floors over it, out to the front line
        P(box(0, B, 0, D), 4.5, 15.5),
        # behind the orange wall: the north-east range at the block's height
        P(box(B, W, 3, D), 0, 15.5),
        # the orange blade wall, standing forward of the front and above the roof
        P(box(B, W, -1, 3), 0, 18),
        # the broad front steps up to the entrance, and the entrance canopy
        P(box(1, B - 1, -4, 2), 0, 1.2),
        P(box(0, B, -1.5, 2), 4.0, 4.4),
        # the white space frame: corner column at the south-west end of the front
        P(box(-1.5, 0.5, -1.5, 0.5), 0, 15.5),
        # its beam along the top of the front
        P(box(-1.5, B, -1.5, 0.5), 15.5, 17),
        # and the band of frame over the roof along the car-park side
        P(box(-1.5, 5, 0.5, D), 15.5, 17),
        # rear corner column of the frame
        P(box(-1.5, 0.5, D - 2, D), 0, 15.5),
        # the two square skylights on the roof
        P(box(13, 20, 7.5, 14.5), 15.5, 16.6),
        P(box(13.5, 20.5, 20, 27), 15.5, 16.6),
        # stair and plant room on the roof by the orange wall
        P(box(B - 1, W - 1, 30, D - 1), 15.5, 18),
    ]
    g = ['.###.......',
         '.###.......',
         '.##########',
         '.###.#.#.##',
         '.##########',
         '.###.....##',
         '.##########',
         '.###.....##',
         '.##########',
         '.###......#',
         '###########']
    return {'o': [o], 'p': parts, 'v': 136, 'g': g}
