"""Museo Provincial de Bellas Artes Rosa Galisteo de Rodriguez, 4 de Enero 1552, Santa Fe: two Corinthian porches joined by a
gallery wall with statues in its windows. Opened in 1922 (press).

Measured: OpenStreetMap's outline, 65 m along the square and 25 to 36 m deep, with the cut corner. The roof lights are placed
from an aerial photograph (Esri World Imagery), moved 1.5 m north and 2.5 m west to fit the outline. Read from photographs on
Flickr: the south porch with four columns and a pediment, the north porch with four columns between two bays under a
balustrade, the wall between them, a low attic set back above it. Heights are scaled by the width of the
south porch, 12.3 m: columns of 8.9 m on a 1.2 m base, cornice at 12.2 m, pediment 14.8 m, balustrade 13.6 m. Estimated: the
heights of the roof lights and of the lower sheds at the back, which are seen only from above.

`along` runs north-north-east with the long front, `out` runs east-south-east, away from it: the front faces west.
"""


def draw(h):
    s = h.site(14.5, -31.65691, -60.714886)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1, base, top, rise, shape, fall):
        p.append([[s.box(a0, a1, o0, o1)], base, top, rise, shape, fall, 0])

    # The south end with the cut corner, and the gallery behind the wall of statues.
    p.append(h.part(s.ring([(-32.2, -9.5), (-27.1, -15.1), (-25.4, -15.1), (-25.4, -12.8), (-13.2, -12.8), (-13.2, 7.5), (-31.3, 7.5)]), 0, 11.4))
    p.append(h.part(s.ring([(-32.6, -9.6), (-27.2, -15.5), (-13.2, -15.3), (-13.2, 7.7), (-31.7, 7.7)]), 11.4, 12.2))
    p.append(h.part(s.ring([(-29.5, -8.5), (-25.8, -12.4), (-13.2, -12.4), (-13.2, 6.5), (-29.0, 6.5)]), 12.2, 13.4))
    box(-13.2, 13.5, -15.1, 7.5, 11.4)
    box(-13.2, 13.5, -15.5, 7.6, 12.2, 11.4)
    box(-13.2, 13.5, -12.2, 6.5, 13.4, 12.2)
    # The south porch.
    box(-25.4, -13.1, -17.3, -12.8, 1.2)
    box(-22.6, -15.9, -18.3, -17.3, 0.6)
    for a in (-24.75, -21.1, -17.45, -13.8):
        p.append(h.part(s.circle(a, -16.5, 0.55, 12), 1.2, 10.1))
    box(-25.5, -13.0, -17.4, -12.8, 12.2, 10.1)
    roof(-25.8, -12.7, -17.8, -11.8, 12.2, 14.8, 2.6, 'gabled', 14.5)
    # The north block, its porch between two bays.
    box(13.5, 18.0, -16.0, -12.6, 12.0)
    box(28.9, 33.4, -16.0, -12.6, 12.0)
    box(18.0, 28.9, -16.0, -12.6, 1.0)
    for a in (18.8, 21.9, 25.0, 28.1):
        p.append(h.part(s.circle(a, -15.3, 0.55, 12), 1.0, 9.9))
    box(18.0, 28.9, -16.0, -12.6, 12.0, 9.9)
    box(13.5, 33.4, -12.6, 7.5, 12.0)
    box(13.2, 33.7, -16.5, 7.6, 12.5, 12.0)
    box(17.8, 29.1, -16.0, -15.6, 13.6, 12.5)
    box(13.5, 17.8, -16.0, -12.0, 13.6, 12.5)
    box(29.1, 33.4, -16.0, -12.0, 13.6, 12.5)
    # Roof lights.
    roof(-12.5, 5.0, -7.0, -0.5, 13.4, 14.8, 1.0, 'hipped', 104.5)
    box(-14.2, -2.5, -11.6, -10.0, 14.0, 13.4)
    box(0.6, 10.5, -11.6, -10.0, 14.0, 13.4)
    box(-23.5, -19.6, -7.5, 0.8, 14.0, 13.4)
    box(22.2, 26.5, -3.0, 3.5, 13.3, 12.5)
    # The lower sheds along the back.
    box(-31.0, -18.5, 7.5, 15.2, 7.5)
    roof(-18.5, 14.0, 7.5, 15.4, 0, 7.0, 1.4, 'skillion', 104.5)
    roof(14.0, 34.4, 7.5, 20.8, 0, 9.0, 1.8, 'gabled', 104.5)
    ground = s.ring([(33.4, -16.0), (34.5, 20.7), (14.1, 20.9), (14.0, 15.5), (-30.7, 15.2), (-32.2, -9.5), (-27.1, -15.1),
                     (-25.4, -15.1), (-25.4, -17.3), (-13.1, -17.3), (-13.1, -15.4), (13.5, -15.3), (13.5, -16.1)])
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#########.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # Seen from the square, from the south-west.
    return {'o': [ground], 'p': p, 'v': 75, 'g': mark}
