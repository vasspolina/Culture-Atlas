"""Fondation Clement, Habitation Clement, Le Francois, Martinique: the three exhibition halls at the north end of the old distillery.

Reichen & Robert & Associes, 2011-2016, with T/E/S/S for steelwork and facades (tess.fr; GBH press kit). The halls, about 200 m2 each,
stand like petals round a glazed hall: the old vat house (cuverie) under its metal frame; the square hall behind a pierced concrete
skin; the nave, an irregular block of stainless steel above the old lava-stone walls, with a hanging wall 8 m by 30 m inside (published).
Measured: the plan, from IGN's aerial photograph; roof levels from IGN's surface model (its level less 23.5 m, the ground on the drive):
square hall 10.7 m at the eaves and 12.4 m at the ridge, nave 8.5 falling to 5.5 m, vat house 8.4 m. From photographs (press kit,
The Art Newspaper): the south-west corner with the square hall and entrance, the nave above its wall. Estimated: the glazed hall
(6.6 m), the flat annexe west of the vat house and the stone wall. The ground falls to the east; it is drawn level.
Left out: the distillery to the south and the flat-roofed building to the south-east.
`along` runs north, `out` runs east, from a point 49 m east and 36 m north of the pin.
"""


def draw(h):
    s = h.site(0, 14.60235, -60.9072)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        p.append([[ring], base, top, roof, shape, down, 0])

    r = lambda pts: s.ring([(n, e) for e, n in pts])
    square = [(25.1, 7.3), (39.2, 7.9), (39.2, -11.4), (24.8, -11.2)]
    nave = [(44.2, -4.9), (51.6, -15.4), (52.7, -24.2), (43.6, -37.0), (38.4, -36.9), (42.2, -11.5)]
    vat = [(27.0, -17.6), (38.6, -19.5), (34.6, -41.8), (23.0, -39.4)]
    annex = [(20.4, -22.0), (25.8, -22.8), (23.2, -38.4), (17.6, -37.2)]
    hall = [(28.6, -11.4), (39.2, -11.4), (39.4, -4.9), (44.0, -5.4), (42.0, -12.0), (38.3, -36.0), (35.8, -36.0), (38.6, -19.6), (30.6, -18.2)]
    add(r(hall), 0, 5.2)
    add(r(hall), 5.2, 6.6)                                          # its deep band with the name
    # Square hall: a sharp-edged gabled block, ridge north to south.
    add(r(square), 0, 12.4, 1.8, 'gabled')
    # Nave: the steel polyhedron, its roof falling to the east.
    add(r(nave), 0, 8.5, 3.0, 'skillion', 98)
    # Vat house with its ridge, and the flat annexe on the drive.
    add(r(vat), 0, 8.4, 2.2, 'gabled')
    add(r(annex), 0, 3.6)
    # The old lava-stone wall round the foot of the nave.
    add(r([(45.6, -2.6), (53.9, -14.6), (55.0, -24.6), (54.4, -24.6), (53.3, -14.8), (45.1, -3.0)]), 0, 3.0)
    # Terrace wall before the entrance.
    add(r([(24.9, -13.6), (28.4, -13.9), (28.4, -14.3), (24.9, -14.0)]), 0, 1.0)
    # Its mark: the pierced gabled block, the glazed hall beside it.
    mark = ['..##.......',
            '.####......',
            '######.....',
            '#.#.##.....',
            '##.#.#.....',
            '#.#.#######',
            '##.#.######',
            '#.#.##.#.#.',
            '##.#.#.#.#.',
            '######.#.#.']
    outline = [r(square), r(nave), r(vat), r(annex), r(hall)]
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
