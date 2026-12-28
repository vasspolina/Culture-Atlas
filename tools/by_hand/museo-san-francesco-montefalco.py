"""Museo di San Francesco, Montefalco: the deconsecrated church of the Franciscans (1335-38) and the convent wing beside it.

A broad stone church under one lopsided roof: the short slope covers the north side of the nave, the long one runs on to
the south over the row of side chapels, so the gabled front is stone to the left and plastered to the right. At the
east end are the choir and a square belfry. The museum is entered from the plastered convent wing to the south.

Measured on Esri's aerial of 21 September 2025, set against OpenStreetMap's outline: walls and ridge lines, corrected
for the picture's lean. No survey heights are open for Umbria, so the heights are worked out: how far the nave's ridge
and two eaves shift between two aerials taken from different angles gives their proportions, and the door and a
passer-by in a street photograph give the scale (north eaves about 11 m, ridge about 14.6 m, within about 1.5 m). The
belfry's place, width and eaves (about 21 m) come from its shadow on the roofs, the sun being 46 degrees high.
Estimated from photographs: the choir roof, the convent wing (eaves 8 m, ridge 10.3 m).
Left out: the low arcaded houses along the north side and the stone house south-east of the entrance, which no source
gives to the museum, and the cross.

Frame: `along` runs from the front eastward to the choir, `out` to the south. Heights from the street at the church door.
"""


def draw(h):
    s = h.site(87.2, 42.8945, 12.65335)
    t = h.site(90, 42.8945, 12.65335)

    def lean(ring, top, fall, way, base=0):
        return [[ring], base, top, fall, 'skillion', way, 0]
    wing = [(-27.6, 22.3), (-18.7, 27.8), (-12.3, 12.6), (-26.2, 13.1)]
    p = [
        lean(s.box(-20.5, 10.3, -11.1, -2.6), 14.6, 3.8, 357.2),        # nave, north slope
        lean(s.box(-20.5, 10.3, -2.6, 11.3), 14.6, 6.0, 177.2),         # nave and side chapels
        lean(s.box(-10.5, -5, -15, -11.1), 10.8, 1.7, 357.2),           # north chapel
        h.part(s.box(2, 21.7, -10.5, 2.5), 0, 12.8, 2.6, 'hipped'),     # choir
        lean(s.box(10.3, 21.7, 2.5, 11.3), 12.4, 3.8, 177.2),
        h.part(s.box(11.6, 16.4, 0.9, 5.8), 0, 22.3, 1.0, 'hipped'),    # belfry
        [[t.ring(wing)], 0, 10.3, 2.3, 'gabled', 160, 0],               # convent wing, the entrance
    ]
    o = [s.ring([(-20.5, -11.1), (-10.5, -11.1), (-10.5, -15), (-5, -15), (-5, -11.1), (10.3, -11.1), (10.3, -10.5), (21.7, -10.5),
                 (21.7, 11.3), (-20.5, 11.3)]), t.ring(wing)]
    return {'o': o, 'p': p, 'v': 80, 'g': [
        '...#.......',
        '..###......',
        '.#####.....',
        '########...',
        '###.######.',
        '###.#######',
        '###########',
        '##...######',
        '##...####.#',
        '##...####.#']}
