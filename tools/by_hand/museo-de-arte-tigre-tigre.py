"""Museo de Arte Tigre: the old Tigre Club, a slate-roofed casino with a lantern, joined by an arcade to a pavilion on the river.

Designed by Pablo Pater and Luis Dubois; opened in the early 1910s (Wikipedia gives 13 January 1912, La Nacion 1910); the
municipal art museum since 2006. The plan is OpenStreetMap's outline (gallery 9.8 m wide, river pavilion 31 m across) with the
roofs, terraces and slate slopes placed from Esri's aerial picture. Heights are estimates: the river pavilion, 9.4 m to the
top of its balustrade, is scaled from its mapped width in a photograph square to it, and the rest from that by proportion in
photographs from the garden and the river (terraces 8.4 m, cornice 13.2 m, slate roof about 20 m, tip of the lantern 30.5 m).
Arches are left as straight openings.

`along` runs north-east from the house to the river Lujan, `out` runs south-east to the garden.
"""


def draw(h):
    B = 45.6
    s = h.site(B, -34.409029, -58.590791)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def round_(a, o, r, base, top, roof=0, shape='', n=16):
        p.append(h.part(s.circle(a, o, r, n), base, top, roof, shape))

    def slopes(a0, a1, o0, o1, i0, i1, j0, j1, z0, z1):
        """A roof cut off level at z1: four mitred slopes round the flat i0..i1, j0..j1."""
        box(i0, i1, j0, j1, z1, z0)
        for pts, d in (([(a0, o0), (a1, o0), (i1, j0), (i0, j0)], B - 90), ([(a1, o0), (a1, o1), (i1, j1), (i1, j0)], B),
                       ([(a1, o1), (a0, o1), (i0, j1), (i1, j1)], B + 90), ([(a0, o1), (a0, o0), (i0, j0), (i0, j1)], B + 180)):
            if len({q[0] for q in pts}) == 1:
                continue   # no slope on the side that meets the other roof
            p.append([[s.ring(pts)], z0, z1, z1 - z0, 'skillion', round(d % 360, 1), 0])

    # The house: walls, cornice, the steep slate slopes and the low hipped cap over them.
    box(-41, -5, -10.6, 10.6, 12.6)
    box(-41.6, -4.4, -11.2, 11.2, 13.2, 12.6)
    slopes(-41.4, -19, -11, 11, -36.6, -19, -6.4, 6.0, 13.2, 18.6)
    p.append(h.part(s.box(-36.6, -17, -6.4, 6.0), 18.6, 19.6, 1.0, 'hipped'))
    # The river end of the roof rises a little higher, to the foot of the lantern.
    slopes(-20.5, -4.6, -11, 11, -15.4, -10.6, -3.0, 3.0, 13.2, 20.2)
    # The gable in the middle of the river front.
    p.append([[s.box(-12, -4.2, -4.4, 4.4)], 13.2, 17.4, 3.0, 'gabled', B + 90, 0])
    # The lantern: shaft, open stage on posts, flared cap and spire.
    round_(-13, 0, 2.0, 19.6, 22.8, n=8)
    round_(-13, 0, 1.2, 22.8, 25.2, n=8)
    for x, y in ((-1.5, -1.5), (-1.5, 1.5), (1.5, -1.5), (1.5, 1.5)):
        round_(-13 + x, y, 0.25, 22.8, 25.2, n=6)
    round_(-13, 0, 2.7, 25.2, 26.9, 1.6, 'cone', n=8)
    round_(-13, 0, 1.0, 26.2, 28.2, 1.3, 'dome', n=12)
    round_(-13, 0, 0.35, 28.0, 30.5, 2.4, 'cone', n=8)
    # The two round turrets at the river corners.
    for o in (-11, 11):
        round_(-5.4, o, 1.6, 0, 15.4)
        round_(-5.4, o, 1.8, 15.4, 17.4, 1.9, 'dome')
        round_(-5.4, o, 0.35, 17.2, 19.4, 2.1, 'cone', n=8)
    # The terraces: the back wing with its round bay, the arcaded side wings, and the porches beside the arcade.
    box(-51, -41, -10.2, 10.6, 8.4)
    round_(-51, 1.2, 3.4, 0, 8.4)
    box(-17.4, -4.7, -14.4, -10.6, 8.4)
    box(-19, -1, 10.6, 14.4, 8.4)
    box(-5, 2.6, -11.2, -4.9, 8.4)
    box(-5, 2.6, 4.8, 11.0, 8.4)
    # The arcade to the river: a deck on paired piers.
    box(-5, 33.6, -4.9, 4.8, 8.4, 6.4)
    for a in (7.6, 12.8, 18.0, 23.2, 28.4):
        for o in (-4.2, 4.1):
            box(a - 0.7, a + 0.7, o - 0.6, o + 0.6, 6.4)
    # The river pavilion: a deck with round ends, its porch over the water, the platform and the columns.
    deck = [(33.6, -12.6), (34.0, -13.6), (34.7, -14.4), (35.4, -14.9), (36.8, -15.4), (38.2, -15.4), (39.5, -15.1), (40.7, -14.4),
            (41.5, -13.4), (42.1, -12.0), (42.2, -3.9), (45.2, -3.9), (45.2, 4.7), (42.1, 4.7), (42.0, 13.0), (41.6, 14.0),
            (41.2, 14.7), (40.3, 15.4), (39.2, 15.8), (36.7, 15.9), (35.7, 15.5), (34.9, 14.9), (34.0, 13.9), (33.6, 12.9)]
    p.append(h.part(s.ring(deck), 0, 0.7))
    box(42, 46.6, -3.9, 4.7, 0.7)
    p.append(h.part(s.ring(deck), 7.2, 9.4))
    for a in (34.6, 41.3):
        for o in (-12.2, -8.6, 9.0, 12.6):
            round_(a, o, 0.45, 0.7, 7.2, n=8)
        for o in (-4.2, 4.8):
            box(a - 0.6, a + 0.6, o - 1.2, o + 1.2, 7.2, 0.7)
    for o in (-3.0, 3.8):
        box(43.8, 44.8, o - 0.8, o + 0.8, 7.2, 0.7)
    for o in (-14.6, 15.0):
        round_(37.9, o, 0.5, 0.7, 7.2, n=8)
    ring = s.ring([(-51, -10.2), (-17.4, -10.6), (-17.4, -14.4), (-4.7, -14.4), (-4.7, -11.2), (2.6, -11.2), (2.6, -4.9), (33.6, -4.9)]
                  + deck[:11] + [(46.6, -3.9), (46.6, 4.7)] + deck[13:]
                  + [(33.6, 4.8), (2.6, 4.8), (2.6, 11.0), (-1, 11.0), (-1, 14.4), (-19, 14.4), (-19, 10.6), (-51, 10.6), (-51, 4.6),
                     (-53.4, 3.6), (-54.4, 1.2), (-53.4, -1.2), (-51, -2.2)])
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '..#.###.#..',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden to the east, the river pavilion on the right.
    return {'o': [ring], 'p': p, 'v': 262, 'g': mark}
