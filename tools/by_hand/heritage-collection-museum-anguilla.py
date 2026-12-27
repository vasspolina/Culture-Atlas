"""Heritage Collection Museum, East End, Anguilla: a bungalow by the salt pond. It closed in March 2024.

Measured: the plan's size and place, from OpenStreetMap's outline at the coordinates Wikipedia gives for the museum. From
photographs (The Anguillian, Flickr, afar.com): one storey, a low gabled roof with a lower lean-to beside it at one end,
a porch of two arches before that end wall, and an open shed on timber posts along one long side. Which way they face is
inferred, not seen on a map: the porch is set at the east end and the shed on the north, where the outline has its
projection and the imagery its brightest roof. Estimated: heights, from the doors, and the shed's length. The south and
west sides were not seen.
`along` runs east from the house's south-west corner, `out` runs south; the house lies at out < 0.
"""


def draw(h):
    k = h.site(0).k
    s = h.site(80, h.pin[0] - 7.8 / 111320, h.pin[1] - 11.0 / k)
    part = h.part
    E = 13.9                          # the end wall behind the porch
    p = []
    p.append(part(s.box(0, E, -8.9, 0), 0, 3.0))
    p.append(part(s.box(0, E, -6.2, 0), 3.0, 3.7))
    p.append([[s.box(-0.4, E + 0.5, -6.4, 0.3)], 3.7, 4.8, 1.1, 'gabled', 170, 0])
    p.append([[s.box(-0.4, E + 0.4, -9.2, -6.2)], 3.0, 3.7, 0.6, 'skillion', 350, 0])
    # The porch: floor, step, piers with the arches' shoulders, a flat roof.
    p.append(part(s.box(E, 16.3, -7.8, -1.4), 0, 0.5))
    p.append(part(s.box(E + .3, E + 1.8, -1.4, -0.7), 0, 0.3))
    p.append(part(s.box(E, 16.4, -7.9, -1.3), 2.9, 3.25))
    for o in (-7.8, -4.8, -1.8):
        p.append(part(s.box(15.9, 16.3, o, o + .4), 0.5, 2.9))
        p.append(part(s.box(15.9, 16.3, max(-7.8, o - .4), min(-1.4, o + .8)), 2.5, 2.9))
    p.append(part(s.box(E, 16.3, -7.8, -7.6), 0.5, 1.2))
    # The shed.
    p.append([[s.box(3.8, 13.0, -12.4, -8.9)], 2.75, 3.1, 0.25, 'skillion', 350, 0])
    for a in (4.0, 6.9, 9.8, 12.7):
        p.append(part(s.box(a - .1, a + .1, -12.2, -12.0), 0, 2.75))
    o = s.ring([(0, 0), (E, 0), (E, -1.4), (16.3, -1.4), (16.3, -7.8), (E, -7.8), (E, -8.9), (13.0, -8.9), (13.0, -12.4),
                (3.8, -12.4), (3.8, -8.9), (0, -8.9)])
    mark = ['...###.....',
            '.#######...',
            '#########..',
            '###########',
            '.#######.##',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#######..#']
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
