"""Fórum Cultural Guanajuato, León: a cultural quarter of separate buildings round a paved walk. Drawn are its museum of art
and history with the auditorium (east), the Teatro del Bicentenario (south), the state library with its tall white pergola
(north-west) and the University of Guanajuato's building between them (west).

The outlines are OpenStreetMap's, checked on Esri's aerial picture, on which each building leans about 0.42 m for a metre of
height; that lean, with fourteen photographs, gives the heights against one another. No height is published. The museum,
library and university building come to 13 or 14 m and the theatre's stage tower to about 26 m, good to about 2 m. From the
photographs: the museum's curved wall and its covered passage, the pergola's five bays and slender posts, and the theatre's
north front: a thin roof on a white slab standing in a pool, a raised box and a curved glass foyer beneath it, and the stage
tower. Estimated: the depth of what stands under the theatre's roof, the columns there, and the back of the auditorium.
Not drawn: the fountains, the car park and the terraces.

`along` runs east, square to the walk (91.5 degrees); `out` runs south. Zero is the pin, on the walk.
"""
import math


def draw(h):
    s = h.site(91.5, 21.115933, -101.660606)
    en = lambda e, n: (e * 0.99966 - n * 0.02618, -e * 0.02618 - n * 0.99966)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    poly = lambda pts, top, base=0: p.append(h.part(s.ring(pts), base, top))

    # MUSEUM. The south block, the middle block and its eastern wing.
    south = [en(*q) for q in ((36.8, 47.5), (35.5, -6.5), (52.5, -6.9), (52.5, -3.5), (76.5, -4.1), (76.5, -7.5), (108.2, -8.3), (109.4, 41.4), (54.3, 47.1))]
    middle = [en(*q) for q in ((54.3, 41.5), (55.4, 92.8), (114.1, 92.2), (113.3, 59.3), (98.2, 59.7), (97.8, 41.0))]
    poly(south, 14.0)
    poly(middle, 13.5)
    # The round and the crescent rooflights.
    a, o = en(68.6, 51.5)
    p.append(h.part(s.circle(a, o, 4.8, 24), 13.5, 14.1))
    poly([en(*q) for q in ((73.0, 41.5), (74.6, 31.0), (69.5, 18.0), (57.0, 8.8), (65.0, 26.0))], 14.5, 14.0)
    # The curved wall to the walk, rising to the south, and the glass roof behind it.
    wall = [(37.6, 55.6), (38.6, 64.2), (41.6, 73.6), (48.2, 83.6), (55.2, 88.6)]
    inner = [(39.0, 55.6), (40.0, 63.9), (42.9, 73.0), (49.1, 82.4), (55.2, 86.9)]
    for i, top in enumerate((13.0, 12.2, 11.4, 10.6)):
        poly([en(*q) for q in (wall[i], wall[i + 1], inner[i + 1], inner[i])], top)
    poly([en(*q) for q in inner + [(54.4, 55.6)]], 9.5)
    # The covered passage: a high roof on two walls, a bridge at the upper floor.
    hall = lambda e0, e1, n0, n1: s.ring([en(e0, n0), en(e1, n0), en(e1, n1), en(e0, n1)])
    p.append(h.part(hall(55.4, 81.8, 92.4, 118.0), 10.5, 13.5))
    p.append(h.part(hall(55.4, 58.4, 92.4, 97.0), 0, 10.5))
    p.append(h.part(hall(78.8, 81.8, 92.4, 97.0), 0, 10.5))
    p.append(h.part(hall(78.8, 81.8, 111.0, 118.0), 0, 10.5))
    p.append(h.part(hall(60.0, 78.8, 92.4, 98.0), 4.6, 5.8))
    # The auditorium beyond it, and the lower curved wall that carries the museum's name.
    poly([en(*q) for q in ((56.0, 113.2), (67.6, 124.1), (75.2, 124.3), (79.6, 128.6), (69.4, 134.8), (62.0, 136.5), (54.7, 135.5), (49.9, 140.1), (41.4, 131.1))], 10.5)
    poly([en(*q) for q in ((52.0, 109.0), (56.0, 113.2), (41.4, 131.1), (37.6, 127.6), (43.0, 118.0))], 4.5)

    # THEATRE. The back of house, its southern annex, the stage tower.
    q = lambda e0, e1, n0, n1, top, base=0: p.append(h.part(hall(e0, e1, n0, n1), base, top))
    q(-62.5, -28.8, -159.5, -240.8, 12.5)
    q(-64.2, -50.3, -240.8, -265.3, 10.0)
    q(-46.0, -30.0, -177.5, -211.5, 26.0)
    q(-51.0, -46.0, -174.0, -208.0, 22.0)
    # The great roof.
    q(-28.8, 63.5, -173.0, -229.5, 16.4, 15.0)
    # The auditorium's drum, the glass foyer curving round it to the north, the southern terrace.
    a, o = en(-6.0, -205.0)
    p.append(h.part(s.circle(a, o, 19.0, 36), 0, 15.0))
    arc = [en(-3.0 + 29.0 * math.cos(math.radians(t)), -213.0 + 34.0 * math.sin(math.radians(t))) for t in range(10, 151, 10)]
    poly(arc + [en(-28.8, -226.0), en(25.5, -226.0)], 12.0)
    q(-28.8, 9.5, -226.0, -247.5, 6.0)
    # The raised box, its columns and those that hold the roof; the white slab in the pool.
    q(23.0, 57.0, -184.0, -221.0, 13.0, 4.2)
    q(26.0, 40.0, -190.0, -216.0, 4.2)
    for e in (30.0, 41.0, 52.0):
        for n in (-187.0, -218.0):
            a, o = en(e, n)
            p.append(h.part(s.circle(a, o, 0.8, 12), 0, 15.0))
    q(45.5, 53.0, -175.5, -179.0, 15.0)

    # LIBRARY. The square block with its rooflight, the link, the stair tower, the small south pergola.
    q(-100.3, -60.0, 95.0, 62.5, 14.0)
    q(-89.0, -72.5, 83.5, 66.5, 14.7, 14.0)
    q(-60.0, -45.5, 76.5, 54.0, 9.5)
    q(-55.5, -47.3, 85.0, 76.5, 13.0)
    q(-93.0, -69.0, 62.5, 54.6, 8.6, 8.1)
    for e in (-92.6, -84.8, -77.0, -69.4):
        q(e - 0.2, e + 0.2, 55.2, 54.8, 8.1)
    # The great pergola on its low platform: posts, long beams, cross beams.
    q(-40.0, -14.6, 94.0, 52.2, 1.2)
    es, ns = (-39.2, -31.2, -23.2, -15.2), [93.2 - 8.05 * i for i in range(6)]
    for n in ns:
        for e in (-39.2, -15.2):
            a, o = en(e, n)
            p.append(h.part(s.circle(a, o, 0.3, 8), 1.2, 13.4))
        q(-39.5, -14.9, n + 0.25, n - 0.25, 14.0, 13.4)
    for e in es:
        q(e - 0.25, e + 0.25, 93.4, 52.8, 14.0, 13.4)

    # UNIVERSITY BUILDING. The taller northern part, the lower southern part, the eastern strip, the louvred west side.
    q(-52.5, -28.0, 28.9, -22.0, 13.0)
    q(-57.3, -52.5, 28.9, -21.0, 11.0)
    q(-59.0, -30.5, -22.0, -54.5, 10.0)
    q(-59.2, -30.5, -54.5, -64.8, 7.0)
    q(-28.0, -22.3, 9.5, -20.5, 8.0)
    q(-30.5, -17.6, -20.5, -54.0, 10.0)
    q(-30.0, -17.8, -54.0, -70.4, 5.0)

    o = [s.ring(south), s.ring(middle), hall(-28.8, 63.5, -173.0, -229.5), hall(-62.5, -28.8, -159.5, -240.8),
         hall(-100.3, -45.5, 95.0, 54.0), hall(-40.0, -14.6, 94.0, 52.2), hall(-59.2, -17.6, 28.9, -64.8)]
    mark = ['........##.',
            '........##.',
            '###########',
            '###########',
            '.#......###',
            '.#.###.####',
            '.#.########',
            '.#.########',
            '.#..#.#####',
            '.#..#.#####']
    # Seen from the north-north-west, down the walk: the museum to the left, the library to the right, the theatre behind.
    return {'o': o, 'p': p, 'v': 165, 'g': mark}
