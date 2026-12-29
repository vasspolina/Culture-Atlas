"""Nakhon Si Thammarat National Museum (opened 1974): a chain of white two-storey halls under red Thai roofs, turning
from east-west to north-south and back: the entrance hall, tall, with a two-tier roof and a carriage porch on its west
end; a broad hall north of it and another to the south-east; a second long hall at the south end; at the north an open
pavilion for stone pieces with a small gabled house beside it.

Plan: OpenStreetMap's outlines, moved 1.5 m west to the mean of six dated Esri satellite pictures (2018 to 2025), on
which the roofs and terraces are read; good to about 2 m. The entrance hall, the north hall, the walled block with its
terrace and the pavilion are drawn from five photographs. No height is published: the entrance hall's eaves (8.8 m) and
ridge (15.4), the north hall's ridge (13) and the pavilion (5.2 and 9.6) are scaled there from the storeys and lamp posts
and may be 1.5 m out. The two southern halls are seen only from above and are given the heights of the two northern ones.
`along` runs 82 degrees, east; `out` runs 172 degrees, south. The entrance end looks west, to the main road.
"""


def draw(h):
    s = h.site(82, 8.4002, 99.96985)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def long_hall(a0, a1, o0, o1):
        """A hall running east-west: slab eaves, a lower roof, a strip of windows, the steep upper roof."""
        m = (o0 + o1) / 2
        add(a0 + 1, a1 - 1, o0 + 1.2, o1 - 1.2, 0, 8.6)
        add(a0 - .6, a1 + .6, o0 - .4, o1 + .4, 8.5, 8.9)
        add(a0 + .6, a1 - .6, o0 + .6, o1 - .6, 8.9, 14, 4.4, 'gabled')
        add(a0 + .8, a1 - .8, m - 3.1, m + 3.1, 9, 12)
        add(a0, a1, m - 3.7, m + 3.7, 11.8, 15.4, 3.4, 'gabled')

    def broad_hall(a0, a1, o0, o1):
        """A hall running north-south: slab eaves, a low sloping skirt, a short raised roof along the middle."""
        m = (a0 + a1) / 2
        add(a0 + 1.2, a1 - 1.2, o0 + 1.2, o1 - 1.2, 0, 8.6)
        add(a0, a1, o0, o1, 8.5, 8.9)
        add(a0 + .4, a1 - .4, o0 + .4, o1 - .4, 8.9, 11.6, 2.7, 'hipped')
        add(m - 2.8, m + 2.8, o0 + 4.6, o1 - 4.6, 9, 10.7)
        add(m - 3.2, m + 3.2, o0 + 4, o1 - 4, 10.6, 13, 2.3, 'gabled')

    # The entrance hall and the carriage porch on its west end.
    long_hall(-26.6, .4, -28, -16.7)
    add(-35.5, -26.5, -27.4, -17.6, 4.2, 4.9)
    for a in (-34.8, -28.6):
        for o in (-26.6, -18.8):
            add(a - .35, a + .35, o - .35, o + .35, 0, 4.2)
    # North: the broad hall, the walled block with a terrace on top, the small gabled link behind it.
    broad_hall(-5.4, 10.3, -57, -33.7)
    add(-13, -4.5, -45.6, -28, 0, 4.4)
    add(-5.2, 3, -34.5, -27, 0, 7.8)
    add(-5.6, 3.4, -35, -27, 7.7, 8.1)
    add(-3.6, 1.6, -34.8, -23, 8, 11.8, 3.2, 'gabled')
    # South-east: a low link, the second broad hall with a low terrace on its west side, the second long hall.
    add(.4, 10, -21, -10.5, 0, 4.4)
    broad_hall(7, 24.3, -11.2, 15.5)
    add(-3.5, 8, 4.5, 15.5, 0, 4.4)
    long_hall(-2.6, 22, 15.6, 27)
    # The open pavilion at the north: plinth, pillars, a deep flat roof; the little gabled house beside it.
    add(-17.8, -5.4, -78.3, -61.2, 0, 1)
    for i in range(5):
        for a in (-17.3, -6.1):
            add(a - .3, a + .3, -77.9 + 4.08 * i - .3, -77.9 + 4.08 * i + .3, 1, 3.9)
    add(-18.2, -5, -78.7, -60.8, 3.9, 5.2)
    add(-3.4, 10.6, -73.6, -63.6, 0, 5.4)
    add(-3.6, 9, -71.8, -65.5, 5.4, 9.6, 3.6, 'gabled')
    # The entrance end from the west: steep gable in two tiers, slab eaves, the porch.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#...#...',
            '..###.###..',
            '.####.####.',
            '###########',
            '..#.#.#.#..',
            '.#########.',
            '..#..#..#..',
            '..#..#..#..']
    o = [s.box(-25.6, -.6, -26.8, -17.9), s.box(-4.2, 9.1, -55.8, -34.9), s.box(-13, -4.5, -45.6, -28), s.box(8.2, 23.1, -10, 14.3),
         s.box(-1.6, 21, 16.8, 25.8), s.box(-17.8, -5.4, -78.3, -61.2), s.box(-3.4, 10.6, -73.6, -63.6)]
    return {'o': o, 'p': p, 'v': 105, 'g': mark}
