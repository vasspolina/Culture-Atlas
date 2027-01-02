"""Musée Robert Tatin, La Frénouse, Cossé-le-Vivien (Mayenne): the walled museum the artist Robert Tatin and his wife Lise built
round a garden court beside their stone house.

Low flat-roofed ranges round the court, a longer gallery running north-west, three raised façades (one on the outside
to the north-east, two on the court), and the old house with its steep slate roof at the south-west corner.

Sources: IGN LiDAR HD (surface less terrain) for heights; OpenStreetMap way 247898451 for the plan, which the aerial and the scan
correct for the gallery (12 m wide, not 7) and for a raised block on the court's east side; photographs (envolvers.com,
nuitsdelamayenne.com, alamy.com, destination-mayenne.com, monumentum.fr).
Measured above the ground at the entrance: gallery 3.0 (4.2 above its own foot, where the ground is lower); ranges 2.5 to 3.1; outer raised façade 4.3; the façade on the court's west side 4.5; house ridge 6.2, eaves 2.4 and 1.8.
Read from a photograph against the arcade beside it: the portal on the court's north side, 4.0; the porch of the house, 3.2.
Left out: the dragon at the entrance, the statues and the reliefs, and the farm buildings 80 m south with the ticket desk.

`along` runs north-east, `out` south-east (the side with the dragon and the house's front), from the pin in the court.
"""


def draw(h):
    s = h.site(31.6, 47.9331, -0.896706)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the gallery to the north-west
    box(-17.3, -5, -27, -10.7, 3.0)
    # ranges round the court
    west = [(-17.3, -10.7), (-11, -10.7), (-11.1, 2.6), (-12.3, 2.6), (-12.2, 5.8), (-11.3, 5.8), (-11.5, 9.3), (-15.6, 9.2), (-15.8, 6.3), (-17, 6.2), (-17, 2.6), (-17.9, 2.5), (-18.2, -3.4)]
    p.append(h.part(s.ring(west), 0, 2.9))
    north = [(-11, -10.7), (4, -10.7), (7.5, -5.8), (7.4, -1.5), (0.5, -1.4), (0.4, -8.2), (-11, -8.2)]
    p.append(h.part(s.ring(north), 0, 3.1))
    p.append(h.part(s.ring([(-8.1, -8.2), (-2.7, -8.2), (-2.8, -3.9), (-8, -4)]), 0, 2.7))
    east = [(7.2, -1.5), (11.1, -1.5), (12.5, -0.1), (12.4, 8.6), (8.3, 9.6), (5.2, 9.6), (5.2, 1.5), (7, 1.5)]
    p.append(h.part(s.ring(east), 0, 3.0))
    box(1.4, 5.2, 2.2, 7.6, 4.3)
    south = [(-3.3, 9.3), (11.2, 9.6), (11, 15.1), (6.9, 14.8), (6.9, 13.2), (0.9, 13), (0.7, 14.8), (-3.2, 14.6)]
    p.append(h.part(s.ring(south), 0, 2.5))
    # raised façades: outside, court north, court west
    box(11.3, 13.3, 0.2, 8, 4.3)
    box(-6.8, -4, -3.9, -2.4, 4.0)
    box(-12.5, -11.3, 1, 7.5, 3.4)
    box(-12.5, -11.3, 3, 5.6, 4.5)
    # the house: ridge off centre, a long slope to the north-east, a porch on two columns in front
    A, R, B, N, S = -17.9, -14.4, -8.3, 9.2, 18.2
    p.append(h.part(s.box(A, B, N, S), 0, 1.8))
    p.append(h.part(s.box(A, R, N, S), 1.8, 2.4))
    p.append(s.slope([(A, N), (A, S)], [(R, N), (R, S)], 2.4, 6.2))
    p.append(s.slope([(B, N), (B, S)], [(R, N), (R, S)], 1.8, 6.2))
    box(-16.2, -12.2, S, 20.4, 3.2, 2.5)
    for a in (-16, -12.9):
        box(a, a + 0.5, 19.8, 20.3, 2.5)
    o = [(-17.3, -27), (-5, -27), (-5, -10.7), (4, -10.7), (7.5, -5.8), (7.4, -1.5), (11.1, -1.5), (12.5, -0.1), (12.4, 8.6), (11.2, 9.6), (11, 15.1),
         (-3.2, 14.6), (-3.3, 9.3), (-8.3, 9.3), (-8.3, 18.2), (-17.9, 18.2), (-17.9, 9.2), (-15.6, 9.2), (-17, 6.2), (-18.2, -3.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 302, 'g': [
        '..#........',
        '.###.......',
        '#####......',
        '######.....',
        '#######.##.',
        '#.#.#######',
        '#.#.###.###',
        '#.#.###.###',
    ]}
