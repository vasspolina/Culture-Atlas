"""Palais Rohan, 2 place du Chateau, Strasbourg, which houses the Musee des Beaux-Arts: designed by Robert de Cotte and
built 1732 to 1742 under Joseph Massol for the prince-bishops (city of Strasbourg).

The whole palace is drawn. It is one building with three city museums in it: fine arts, decorative arts and archaeology.
A curved entrance screen between two square pavilions faces the cathedral; behind it a court with arcaded walls; the main
range stands across the far end and shows its long front, with four giant columns and a pediment, to the river Ill.

Measured: roof heights from the national lidar survey (IGN LiDAR HD, height above ground), the outline and its divisions
from OpenStreetMap, which fit the lidar and the air photograph. Seen in photographs: the river front, the court front, and
the whole from the cathedral tower (Flickr); all roofs from above (IGN). Estimated from the photographs: the height of the
cornices, of the columns and pediments, and of the chimneys, and the place of the river range's chimneys. The two bays
beside the river portico are drawn as in the photographs: the lidar has a gap over their front edge.

`along` runs east-north-east with the river front (bearing 58.5), `out` south-south-east, to the river.
"""


def draw(h):
    s = h.site(58.5, 48.5808, 7.7524)
    part, box = h.part, s.box
    p = []

    def roofed(a0, a1, o0, o1, cornice, knee, top, inset=.9):
        """Walls, a steep lower slope with the dormers in it, and the low hipped roof above."""
        p.append(part(box(a0, a1, o0, o1), 0, cornice))
        p.append(part(box(a0 + inset * .4, a1 - inset * .4, o0 + inset * .4, o1 - inset * .4), cornice, (cornice + knee) / 2))
        p.append(part(box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), (cornice + knee) / 2, top, top - knee, 'hipped'))

    # The main range: its court side, the flat copper roofs in the middle, and the river side.
    roofed(-13.2, 17.2, -13.3, -2, 14.8, 16.8, 20.8)
    p.append(part(box(-3.5, 6.5, -13.9, -11.5), 0, 17.6, 2.8, 'gabled'))
    p[-1][6] = 1
    p.append(part(box(-9.5, 28, -2.2, 2.8), 0, 18.4))
    for a0, a1 in ((-9.4, 3.3), (14.6, 27.4)):
        p.append(part(box(a0, a1, 2.5, 9.6), 0, 16.2))
        p.append(part(box(a0, a1, 9.1, 9.6), 16.2, 17.2))
        p.append(part(box(a0, a1, 2.5, 8.2), 16.2, 20.4, 3.4, 'hipped'))
    # The middle of the river front: four giant columns, the pediment and the tall roof.
    p.append(part(box(3.2, 14.6, -2.3, 10.2), 0, 16.2))
    p.append(part(box(3.0, 14.8, 10.2, 11.3), 0, 5.4))
    for i in range(4):
        p.append(part(s.circle(4.1 + 3.2 * i, 10.8, .5, 10), 5.4, 14.6))
    p.append(part(box(3.0, 14.8, 10.2, 11.4), 14.6, 16.2))
    p.append(part(box(3.0, 14.8, 9.2, 11.4), 16.2, 19.4, 3.2, 'gabled'))
    p[-1][6] = 1
    p.append(part(box(3.6, 14.2, -2.0, 9.4), 16.2, 19.6))
    p.append(part(box(4.2, 13.6, -1.2, 8.8), 19.6, 21.6))
    p.append(part(box(5.6, 12.2, .4, 7.4), 21.6, 23.2))
    # The west pavilion on the river, and the lower wing beside it.
    roofed(-21.2, -9.4, -3, 10, 16.2, 18.6, 22.2)
    p.append([[s.ring([(-32, -8.9), (-22.4, -9.5), (-21.4, 10), (-30.8, 9.9)])], 0, 14, 2.3, 'hipped', None, 0])
    # The two wings that come forward along the court, and the blocks outside them.
    roofed(-32.6, -14, -21.9, -9.2, 15.2, 17.8, 21.3)
    roofed(-22.9, -13.4, -24.2, -7.3, 14.8, 16.8, 20.4)
    p.append(part(box(-19, -13, -7.4, -2), 0, 18.4))
    roofed(15.6, 27.3, -24.5, -4, 14.8, 16.8, 20.9)
    roofed(17, 38.5, -16.9, -2, 15.2, 18, 21)
    p.append(part(s.ring([(28.1, -17), (40.9, -16.7), (38.5, 9.4), (27.2, 9.4)]), 0, 16.2))
    p.append([[s.ring([(28.8, -16.2), (40, -16), (37.7, 8.6), (28, 8.6)])], 16.2, 22.3, 3.4, 'hipped', None, 0])
    # The flat-roofed porches at the corners of the court and its arcaded walls.
    p.append(part(box(15.7, 25.4, -32.2, -24.5), 0, 8.0))
    p.append(part(s.ring([(-25.7, -29.3), (-13.9, -30.4), (-13.9, -24.2), (-25.4, -21.9)]), 0, 7.6))
    p.append(part(s.ring([(-27.2, -49.7), (-14, -50.6), (-14, -42.1), (-26.6, -40.9)]), 0, 7.9))
    p.append(part(box(15.7, 25, -51, -41.8), 0, 7.9))
    p.append(part(box(25, 34.2, -51.8, -46.8), 0, 8.8))
    p.append(part(box(-14.4, -13.6, -42.1, -30.4), 0, 7.6))
    p.append(part(box(15.4, 16.2, -41.8, -32.2), 0, 7.6))
    # The stable and kitchen wings along the streets on either side.
    p.append([[s.ring([(-25.3, -21.8), (-33, -21.7), (-35.1, -50.8), (-27.3, -51.2)])], 0, 13.1, 4, 'hipped', None, 0])
    p.append([[s.ring([(34.6, -52.3), (45.1, -50.9), (40.9, -16.9), (30.2, -16.9)])], 0, 13.5, 3.2, 'hipped', None, 0])
    # The entrance: the curved screen, its gateway with columns, and the two pavilions with their chimneys.
    screen = [(-13.5, -64.4), (-12.2, -62.4), (-11, -60.7), (-9, -59.5), (-6.9, -58.5), (8.4, -58.5), (10.4, -59.8), (12.3, -60.9), (13.5, -62.6), (14.4, -64.8), (15.4, -64.8)]
    p.append(part(s.ring(screen + [(15.4, -52.2), (-13.6, -52.0)]), 0, 8.6))
    p.append(part(box(-3.9, 5.3, -60, -51.6), 0, 9.6))
    for a in (-2.6, 4.1):
        p.append(part(box(a - 1.1, a + 1.1, -59.9, -57.6), 9.6, 11.4))
    roofed(-29.5, -13.6, -65.4, -50.4, 14.2, 16.6, 21.3)
    roofed(15.4, 30.9, -66.1, -51.1, 14.2, 16.8, 22.0)
    for a, o in ((-20.2, -63), (-23.5, -53.2), (-28.3, -60.5), (21.6, -62.8), (25.5, -53), (16.6, -60.6)):
        p.append(part(box(a - .6, a + .6, o - 1.1, o + 1.1), 15, 23))
    # Chimneys behind the river front.
    for a in (-9.2, 2.4, 15.4, 27.4):
        p.append(part(box(a - .6, a + .6, -.6, 1.4), 18, 24.2))

    outline = s.ring([(-30.8, 9.9), (3, 9.7), (3, 11.4), (14.8, 11.4), (14.8, 9.6), (38.5, 9.4), (40.9, -16.7), (45.1, -50.9), (34.6, -52.3), (30.9, -52), (30.9, -66.1)]
                     + screen[::-1] + [(-13.6, -65.4), (-29.5, -65.4), (-29.5, -51.2), (-35.1, -50.8), (-33, -21.7), (-32, -8.9)])
    # The river front: end pavilions, and four columns under a pediment in the middle.
    mark = ['.....#.....',
            '.#..###..#.',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 328, 'g': mark}
