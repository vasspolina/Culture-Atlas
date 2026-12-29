"""dot.ateliers, Accra: a studio and gallery for the painter Amoako Boafo, by Adjaye Associates.

A block of rammed earth three storeys high in a walled yard, with a concrete crown cut into three saw teeth: upright
glass to the north, roofs sloping down to the south. Two low pavilions stand on the street in front.
Seen: two aerial photographs, from the north-east and along the street, and the architect's section (adjaye.com and
aeworldmap.com), and Esri World Imagery from above, where the three teeth and the pavilions can be read.
Measured: proportions from the section; the width and place on the imagery. The section prints no scale: its size, from
the furniture and stair in it and the length on the imagery, is good to about 7 per cent: 14.7 m long, 13.8 m high.
The imagery leans, so the foot of the block is placed from the yard walls, to about 2 m. OpenStreetMap has no outline.
The lines round the block mark the concrete bands between the storeys.
`along` runs with the street (east-north-east), `out` towards it (south-south-east).
"""


def draw(h):
    s = h.site(69.7, 5.55311, -0.17090)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape='', fall=None):
        p.append([[s.box(a0, a1, o0, o1)], z0, z1, roof, shape, fall, 0])

    a0, a1, o0, o1 = -5, 7.4, -5.8, 8.9
    # Storeys, each on a slightly proud concrete band.
    box(a0, a1, o0, o1, 0, 3.1)
    box(a0 - .08, a1 + .08, o0 - .08, o1 + .08, 3.1, 3.5)
    box(a0, a1, o0, o1, 3.5, 6.6)
    box(a0 - .08, a1 + .08, o0 - .08, o1 + .08, 6.6, 7)
    box(a0, a1, o0, o1, 7, 11)
    # The crown: three teeth, high at the north.
    d = (o1 - o0) / 3
    for i in range(3):
        box(a0, a1, o0 + d * i, o0 + d * (i + 1), 11, 13.8, 2.1, 'skillion', 159.7)
    # The pavilions on the street, and the yard walls.
    box(-6.2, .2, 12.4, 17, 0, 2.8)
    box(4.9, 11.3, 12.1, 16.7, 0, 2.8)
    box(-6.6, 11.6, -13.4, -13.1, 0, 2.5)
    box(-6.6, -6.3, -13.1, 12.4, 0, 2.5)
    box(11.3, 11.6, -13.1, 12.1, 0, 2.5)
    # The east side: the saw-tooth crown over the banded earth walls.
    mark = ['#...#...#..',
            '##..##..##.',
            '###.###.###',
            '###########',
            '###########',
            '...........',
            '###########',
            '#######.###',
            '...........',
            '#.##.###.##',
            '#.##.###.##']
    return {'o': [s.box(a0, a1, o0, o1), s.box(-6.2, .2, 12.4, 17), s.box(4.9, 11.3, 12.1, 16.7)], 'p': p, 'v': 205, 'g': mark}
