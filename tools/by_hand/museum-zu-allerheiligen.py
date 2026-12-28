"""Museum zu Allerheiligen, Schaffhausen: the west part of the former abbey, turned into a museum in the 1920s and 30s. Tiled ranges stand round the
Pfalzhof, with a tall house at the south-west corner, a glass foyer along the south side of the court, and the entrance range on the north, carried
over a passage between a corner pier and the street.

Measured: plan and every roof height, from swisstopo's lidar surface (2024) less its terrain model; OpenStreetMap's outline agrees with it. Heights are
above the paving of the court at the museum's glass door (391.7 m above sea): tall house 22.8 m at the ridge, south range 17.2, east range 16.9,
north block 16.6, entrance range 14.6, street range 14.1, foyer 8.4. The street before the passage lies 2.3 m higher than the court.
Estimated from photographs: the underside of the passage (6 m), its opening widths and the depth of the porch beside it, the corner pier's top (12 m).
Left out: the minster, its cloister and the wings round it, the bridge to the Kammgarn factory, the statue on the pier, chimneys.

`along` runs north (bearing 356.1), `out` east.
"""
import math

B = 356.1


def draw(h):
    s = h.site(B, 47.69470, 8.63575)
    p = []

    def wall(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(a0, a1, o0, o1, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.box(a0, a1, o0, o1), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def across(a0, a1, o0, o1, ridge, south, top, north):
        """A gabled roof whose ridge runs along `out`: eaves heights to the south and the north of it."""
        plane(a0, ridge, o0, o1, south, top, -1, 0)
        plane(ridge, a1, o0, o1, north, top, 1, 0)

    def lengthwise(a0, a1, o0, o1, ridge, west, top, east):
        """The same with the ridge along `along`."""
        plane(a0, a1, o0, ridge, west, top, 0, -1)
        plane(a0, a1, ridge, o1, east, top, 0, 1)

    # the tall house and the south range, with its cross gable over the lane
    wall(-7.3, 5, -27, -13, 18.2)
    across(-7.6, 5.3, -27.3, -12.8, -1.1, 18, 22.8, 18)
    wall(-7.3, 5, -13, 16.5, 13)
    across(-7.6, 5.3, -12.8, 16.7, -1.2, 12.9, 17.2, 12.9)
    wall(-7.3, -5.5, 11.6, 15.2, 15.4, 13)
    lengthwise(-7.9, -2.2, 11.2, 15.6, 13.4, 15.3, 16.7, 15.3)
    # the glass foyer
    wall(5, 9.8, -13, 6.3, 8.4)
    # the street range and the low rooms before it
    wall(5, 33, -22.3, -13.2, 10.7)
    lengthwise(5, 36.2, -22.6, -12.9, -18, 10.4, 14.1, 10.4)
    wall(5, 14.7, -26.2, -22.3, 3.6)
    wall(14.7, 22.5, -24.5, -22.3, 7)
    # the east range
    wall(5, 33.5, 6.6, 16.4, 13.1)
    lengthwise(5, 33.7, 6.3, 16.7, 11.3, 12.9, 16.9, 12.9)
    # the entrance range: over the passage and the porch, then on to the north block
    wall(32.8, 40, -26.6, -13, 10.4, 6)
    wall(32.8, 34.5, -21.6, -13, 6)
    wall(34.5, 40, -14.6, -13, 6)
    wall(37.5, 40, -21.6, -20.4, 6)
    wall(32.8, 40, -26.6, -26.2, 6)
    wall(39.9, 40.2, -26.6, -16, 7.6, 6)
    wall(27, 40, -13, -1.4, 8.6)
    wall(33, 40, -13, -1.4, 10.4, 8.6)
    across(32.6, 40.4, -26.8, -12.9, 36.2, 10.7, 14.6, 10.3)
    across(26.7, 40.4, -12.9, -1.4, 36.2, 8.6, 14.6, 10.3)
    wall(40.4, 41.5, -16, -14.4, 12)
    # the north block and the range beyond it
    wall(27, 44.8, -1.4, 6.3, 10.2)
    wall(27, 42.8, -1.4, 6.3, 11.2, 10.2)
    across(26.6, 45.2, -1.6, 6.5, 35, 11.1, 16.6, 9.9)
    wall(41.9, 50.4, 6.3, 16.4, 8.1)
    wall(44.8, 50.4, 2.8, 6.3, 8.1)
    across(41.6, 50.7, 6.3, 16.6, 46.2, 7.9, 11.8, 7.9)
    plane(46.2, 50.7, 2.6, 6.3, 7.9, 11.8, 1, 0)
    # the low range on the north side of the cloister
    wall(33.5, 39.7, 6.3, 16.4, 10.4)
    across(33.5, 40, 6.3, 16.6, 36, 11.2, 13.4, 9.6)
    outer = [(-7.3, -27), (5, -27), (5, -26.2), (14.7, -26.2), (14.7, -24.5), (22.5, -24.5), (22.5, -22.3), (32.8, -22.3), (32.8, -26.6), (40, -26.6),
             (40, -1.4), (44.8, -1.4), (44.8, 2.8), (50.4, 2.8), (50.4, 16.4), (-7.3, 16.4)]
    return {'o': [s.ring(outer), s.box(9.8, 27, -13.2, 6.6), s.box(39.7, 41.9, 6.3, 16.4)], 'p': p, 'v': 150,
            'g': ['........##.',
                  '.......####',
                  '.......####',
                  '##..#..####',
                  '##########.',
                  '##########.',
                  '###########',
                  '##.#.#.#.##',
                  '##########.',
                  '#..#..#####',
                  '#..#..#####']}
