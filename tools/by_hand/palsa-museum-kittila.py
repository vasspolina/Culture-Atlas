"""Palsa Museum, Narikka, Kittilä: the home and the studio of the painter Kalervo Palsa (1947-1987), two small wooden houses in one yard.

The home is a red log cottage under a saddle roof with a lower boarded porch across its north-west end; the studio, which Palsa named
Getsemane, is the unpainted boarded shed under a red tin saddle roof, about 20 m to the east.
Measured, from the National Land Survey of Finland's open laser scans of 2017 and 2022, in metres above the yard (180.0 m above sea):
home eaves 3.2 and ridge 4.85, porch roof 2.85 to 3.5, studio eaves 2.65 and ridge 4.15, and the size of all roofs. OpenStreetMap's outlines
(ways 854927821 and 854927820) stand in the same places and are up to 1 m larger. The museum's own site, the city's and travel pages have
the photographs that tell the two apart. Estimated: walls 0.3 m inside the eaves, the steps.
Not drawn: the chimney, the fence, and the low sheds of the neighbours.

First frame: `along` runs south-south-east down the length of the home (bearing 155.9), `out` to the west-south-west, away from the yard.
Second frame: `along` runs east-north-east down the length of the studio (bearing 68.9), `out` towards the trees behind it.
"""


def draw(h):
    s = h.site(155.9, 67.654932, 24.905589)
    t = h.site(68.9, 67.654905, 24.906057)
    p = []

    def slope(f, pts, lo, hi, falls, edge=.15):
        p.append([[f.ring(pts)], lo, hi, round(hi - lo - edge, 2), 'skillion', falls % 360, 0])

    def saddle(f, bearing, a0, a1, o0, ridge, o1, eave, top):
        p.append(h.part(f.box(a0 + .3, a1 - .3, o0 + .3, o1 - .3), 0, eave - .1))
        slope(f, [(a0, o0), (a1, o0), (a1, ridge), (a0, ridge)], eave - .15, top, bearing - 90)
        slope(f, [(a0, ridge), (a1, ridge), (a1, o1), (a0, o1)], eave - .15, top, bearing + 90)
    # the home
    saddle(s, 155.9, -1.3, 4.5, -2.2, .8, 3.8, 3.2, 4.85)
    # its porch: a lean-to with sloping ends, and the steps to its door
    p.append(h.part(s.box(-3.6, -1.0, -1.7, 3.3), 0, 2.8))
    slope(s, [(-3.85, -2.0), (-1.0, -.7), (-1.0, 2.3), (-3.85, 3.6)], 2.7, 3.5, 335.9)
    slope(s, [(-3.85, -2.0), (-1.0, -2.0), (-1.0, -.7)], 2.7, 3.5, 65.9)
    slope(s, [(-3.85, 3.6), (-1.0, 3.6), (-1.0, 2.3)], 2.7, 3.5, 245.9)
    p.append(h.part(s.box(-3.1, -1.4, -2.8, -1.7), 0, .4))
    # the studio, Getsemane
    saddle(t, 68.9, -3.6, 3.4, -2.6, -.2, 2.2, 2.65, 4.15)
    outline = [s.ring([(-3.85, -2.0), (-1.3, -2.0), (-1.3, -2.2), (4.5, -2.2), (4.5, 3.8), (-1.3, 3.8), (-1.3, 3.6), (-3.85, 3.6)]),
               t.box(-3.6, 3.4, -2.6, 2.2)]
    # the studio with its door
    mark = ['...######..',
            '..########.',
            '.##########',
            '###########',
            '.#..#....#.',
            '.#.###...#.',
            '.#.###...#.',
            '.#.###...#.',
            '.#########.']
    return {'o': outline, 'p': p, 'v': 165, 'g': mark}
