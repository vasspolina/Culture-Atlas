"""Kunstforum Wien, in the former head office of the Oesterreichische Creditanstalt fuer Handel und Gewerbe, Freyung 8 /
Renngasse 2 / Tiefer Graben 1-5 (Ernst Gotthilf and Alexander Neumann, dated MCMXXI on the front; the exhibition rooms
fitted out by Gustav Peichl, 1989, with the gilt ball over the door). The Constitutional Court shares the building.

One block of the bank quarter on the Freyung: a stone palazzo of five storeys with a heavy bracketed cornice, a
parapet with balustrades above it and a slate mansard roof with copper dormers set behind the parapet; the
Constitutional Court's front faces the square (south-west), the Kunstforum's door with the ball is on the
Freyung/Renngasse front (south-east). The pin, OpenStreetMap's node for the Kunstforum, stands inside this building,
which OpenStreetMap outlines well (way 438990968, Wikidata Q116152007) at one height of 33 m with no roof. Sources:
the views from the Freyung on Wikimedia Commons ("Wien-Innere Stadt - Verfassungsgerichtshof und Kunstforum.jpg",
"BA-CA Kunstforum 2020.jpg") and the City of Vienna's orthophoto (30 cm), which shows the roof: mansard wings round
the three street sides, a square glazed court roof near the middle, a block of plant to its north-east and flat roofs
with roof lights towards the neighbouring house on the Renngasse.

Published: the overall height of 33 m (the city's survey, as OpenStreetMap carries it); the plan is OpenStreetMap's
outline, and the court, the plant and the wings' inner edges were measured on the orthophoto. Estimated from the
photograph, scaled by the 37 m front on the square: the main cornice from 23 to 25 m, the parapet to 27.5 m, the
mansard to 32 m; the court left open above the cornice underside (23 m) under a glass roof to 24 m, and the plant to 28.5 m.

`along` runs north-east along the Freyung/Renngasse front (bearing 52.5) from the south corner; `out` runs square to
it, so the building lies at negative out: the front on the square runs from (0, 0) to (-10, -36), the Tiefer Graben
front from (-10, -36) to (29.2, -44.8), and the Renngasse front ends at along = 47.7, where the next house begins.
"""

CORNICE = 23.0     # underside of the main cornice
EAVES = 25.0       # top of the cornice
PARAPET = 27.5     # top of the parapet and its balustrades
ROOF = 32.0        # top of the mansard


def _meet(p1, d1, p2, d2):
    """Where two lines, point and direction, cross."""
    det = d1[0] * (-d2[1]) - d1[1] * (-d2[0])
    t = ((p2[0] - p1[0]) * (-d2[1]) - (p2[1] - p1[1]) * (-d2[0])) / det
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])


def _band(pts, w_out, w_in):
    """A band along an open run of street fronts, w_out outside the line and w_in inside it (the run as given goes
    round the building with it on the side of negative out), mitred at each corner."""
    def shift(a, b, d):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = (dx * dx + dy * dy) ** 0.5
        nx, ny = dy / n, -dx / n          # outside: positive out for the first front
        return (a[0] + nx * d, a[1] + ny * d), (dx, dy)
    def line(d):
        segs = [shift(pts[i], pts[i + 1], d) for i in range(len(pts) - 1)]
        out = [segs[0][0]]
        for i in range(len(segs) - 1):
            out.append(_meet(segs[i][0], segs[i][1], segs[i + 1][0], segs[i + 1][1]))
        last = segs[-1]
        out.append((last[0][0] + last[1][0], last[0][1] + last[1][1]))
        return out
    return line(w_out) + list(reversed(line(-w_in)))


def draw(h):
    s = h.site(52.5, 48.2113677, 16.3663282)
    part = h.part
    # The three street fronts, simplified: the Renngasse end, the south corner, the west corner, the north corner.
    fronts = [(47.7, 0.0), (0.0, 0.0), (-10.0, -36.0), (29.2, -44.8)]
    # The glazed court, from the orthophoto, and the two lines through its sides that split the block around it.
    cl, ct, cr, cb = (6.6, -22.6), (20.3, -25.3), (21.5, -14.3), (8.4, -12.8)
    o = s.ring([(29.2, -44.8), (28.6, -44.7), (28.4, -45.5), (18.9, -43.1), (19.1, -42.4), (-0.2, -37.6), (-0.4, -38.4),
                (-9.0, -36.3), (-10.0, -36.0), (-9.8, -35.0), (-9.8, -33.9), (-7.2, -24.9), (-8.3, -24.2), (-7.5, -22.0),
                (-6.3, -22.0), (-0.4, -1.6), (0.0, 0.0), (47.7, 0.0), (47.1, -12.2), (39.5, -11.6), (38.0, -19.4),
                (37.5, -19.3), (32.8, -17.9), (31.0, -25.4), (35.2, -26.2), (35.1, -26.8), (34.2, -29.8)])
    p = []
    # The block to the cornice's underside, on the whole outline.
    p.append(part(o, 0, CORNICE))
    # From there to the cornice top, four pieces round the court, which stays open: the wing on the square, the wing on
    # the Tiefer Graben between the court lines, the wing on the Renngasse between them, and the rest to the north-east.
    p.append(part(s.ring([(10.8, 0.0), (0.0, 0.0), (-0.4, -1.6), (-6.3, -22.0), (-7.5, -22.0), (-8.3, -24.2),
                          (-7.2, -24.9), (-9.8, -33.9), (-9.8, -35.0), (-10.0, -36.0), (-9.0, -36.3), (-0.4, -38.4),
                          (3.7, -39.4), cl, cb]), CORNICE, EAVES))
    p.append(part(s.ring([(3.7, -39.4), (18.4, -43.0), ct, cl]), CORNICE, EAVES))
    p.append(part(s.ring([cb, cr, (23.1, 0.0), (10.8, 0.0)]), CORNICE, EAVES))
    p.append(part(s.ring([(23.1, 0.0), (47.7, 0.0), (47.1, -12.2), (39.5, -11.6), (38.0, -19.4), (37.5, -19.3),
                          (32.8, -17.9), (31.0, -25.4), (35.2, -26.2), (35.1, -26.8), (34.2, -29.8), (29.2, -44.8),
                          (28.6, -44.7), (28.4, -45.5), (18.9, -43.1), (18.4, -43.0), ct, cr]), CORNICE, EAVES))
    # The court: the old banking hall, under a low glass roof.
    p.append(part(s.ring([cl, ct, cr, cb]), CORNICE, 24.2, 1.2, 'hipped'))
    # The cornice, standing 1 m proud of the three street fronts.
    p.append(part(s.ring(_band(fronts, 1.0, 1.5)), CORNICE, EAVES))
    # The parapet with its balustrades, on the fronts.
    p.append(part(s.ring(_band(fronts, 0.0, 0.8)), EAVES, PARAPET))
    # The mansard wings behind the parapet: on the square (the whole side, both corners), on the Renngasse and on the
    # Tiefer Graben, overlapping at the corners.
    p.append(part(s.ring([(1.4, -1.0), (10.6, -1.0), (3.9, -38.3), (-8.7, -35.3)]), EAVES, ROOF, ROOF - EAVES, 'mansard'))
    p.append(part(s.ring([(5.0, -1.0), (46.6, -1.0), (46.2, -11.8), (6.5, -12.6)]), EAVES, ROOF, ROOF - EAVES, 'mansard'))
    p.append(part(s.ring([(1.5, -24.0), (20.3, -26.2), (33.6, -28.3), (28.8, -43.6), (0.5, -37.9)]), EAVES, ROOF,
                  ROOF - EAVES, 'mansard'))
    # The plant on the flat roof north-east of the court.
    p.append(part(s.ring([(23.6, -27.5), (30.5, -27.5), (32.5, -19.3), (23.3, -16.7)]), EAVES, 28.5))
    # Its mark: the front on the Freyung, mansard over parapet over the deep cornice, the rows of windows, the tall
    # openings of the ground floor, and the gilt ball at the corner.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.##',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the Freyung, as in the photographs: the court's front to the square and the Kunstforum's front both in
    # view, the camera looking a little east of north.
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
