"""Repin Memorial Art Museum, Chuhuiv: the single-storey house where Ilya Repin stayed with his parents in 1876-77.

Two whitewashed houses in one yard: the street house, a long gabled roof with its gable to Muzeina street, and behind
it a smaller hipped house with a timber porch on its east side.

Sources: Esri's aerials of 2020 to 2026 for the plan (OpenStreetMap maps neither house in its true place); a picture
from the block of flats opposite and three from the ground (find-way.com.ua, repin.in.ua, ppt-online.org). No damage
found reported.
Heights, no survey: solved from four of those photographs together, above the pavement: street house eaves 3.1 (to
0.15 m), ridge 6.3 (to 0.3 m). Estimated: the rear house (eaves 3.7, top 6.1: one photograph gives 4 to 4.5 and 6.5 to
7, its walls against its door less), its length under the trees, its porch and the lean-to beside the street house.

`along` runs east (bearing 87) along the street, `out` runs south, away from it.
"""


def draw(h):
    s = h.site(87, 49.83962, 36.68835)
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': h.part(s.box(a0, a1, o0, o1), b, t, r, k)
    lean = B(2.75, 5.7, -9.2, -5.2, 0, 3.1, 0.5, 'skillion')
    lean[5] = 87
    p = [
        # street house
        B(-5.15, 2.75, -14.4, -0.7, 0, 3.1),
        B(-5.5, 3.1, -14.8, -0.3, 3.1, 6.3, 3.2, 'gabled'),
        lean,
        # rear house and its porch
        B(-3.9, 3.4, 4.2, 12.8, 0, 3.7),
        B(-4.2, 3.7, 3.9, 13.1, 3.7, 6.1, 2.4, 'hipped'),
        B(3.4, 6.0, 9.0, 12.0, 0, 0.5),
        B(3.4, 6.2, 8.8, 12.2, 3.0, 4.2, 1.2, 'gabled'),
    ]
    p[6][5] = 87
    # porch posts
    for a, o in ((5.8, 9.1), (5.8, 11.9)):
        p.append(B(a - .1, a + .1, o - .1, o + .1, 0.5, 3.0))
    o = [s.box(-5.15, 2.75, -14.4, -0.7), s.box(-3.9, 3.4, 4.2, 12.8)]
    return {'o': o, 'p': p, 'v': 200, 'g': [
        '.....#.....',
        '...#####...',
        '..###.###..',
        '###########',
        '.#########.',
        '.#.##.##.#.',
        '.#.##.##.#.',
        '.#########.']}
