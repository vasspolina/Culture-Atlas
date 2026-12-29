"""Kimura Tea Ceremony Museum, among the maples of the Shounsanso garden.

A one-storey house in the manner of a tea house: plastered walls under wide eaves, one long tiled roof whose gable end carries the
name board over a small porch, a long side open to the garden, and a wing with its own ridge behind.
Plan: the 2009 aerial of the Geospatial Information Authority, where the whole roof shows between the trees, good to about 1 m.
OpenStreetMap's outline is about 8 m too far east and of another shape, so it was not used. No height is published: estimated off
photographs of the gable end and of the garden side, eaves 2.7 m, ridge 5.3 m, wing 4.6 m. Taken from the photographs and the
aerial together: that the porch is on the east end. Seen: the entrance corner and the garden side; the north side and the wing
only from above. Left out: the lanterns, the stepping stones, the arbour in the garden.
`along` runs a little north of east (bearing 78) down the long roof, `out` runs south to the garden.
"""


def draw(h):
    s = h.site(78, 37.35975, 138.545)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        p.append(q)

    # Walls.
    box(-18.2, 1.2, -2.2, 5.6, 0, 2.7)
    box(-8, 1.2, -6.7, -2.2, 0, 2.2)
    box(-11.9, -4.1, -12.7, -2.2, 0, 2.6)
    # The long roof: the garden slope, the short slope behind it, the deeper one on the east.
    box(-19, 2, .5, 6.5, 2.7, 5.3, 2.6, 'skillion', 168)
    box(-19, -8, -3, .5, 2.7, 5.3, 1.5, 'skillion', 348)
    box(-8, 2, -7.5, .5, 2.2, 5.3, 3.1, 'skillion', 348)
    # The wing.
    box(-12.7, -3.3, -13.5, -1, 2.6, 4.6, 2, 'gabled')
    # The porch on two posts.
    box(1.2, 4, 1.4, 5.6, 2.2, 2.8, .5, 'skillion', 78)
    box(3.5, 3.7, 1.8, 2, 0, 2.2)
    box(3.5, 3.7, 5, 5.2, 0, 2.2)
    o = [(-19, -3), (-12.7, -3), (-12.7, -13.5), (-3.3, -13.5), (-3.3, -7.5), (2, -7.5), (2, 1.4), (4, 1.4), (4, 5.6), (2, 5.6), (2, 6.5), (-19, 6.5)]
    # The gable end with its porch.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##...##..',
            '.#########.',
            '###########',
            '.#.#.###.#.',
            '.#.#.###.#.',
            '.#.#.#####.']
    return {'o': [s.ring(o)], 'p': p, 'v': 295, 'g': mark}
