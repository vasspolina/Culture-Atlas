"""Bristol Museum and Art Gallery, Queens Road, Bristol (Edwardian Baroque, designed by Frederick Wills, opened 1905; extended to the rear by 1930).

Measured: plan and heights are read from the Environment Agency's 1 m lidar surface model and agree with OpenStreetMap's
outline to about 1.5 m. Heights count from the pavement on Queens Road (47.3 m above datum); the ground climbs about 7 m
to the back, so the rear parts stand lower above their own ground than the figures here. Shapes are from photographs on
Wikimedia Commons (the porch and its three statues from across Queens Road, the front with the university tower beside it,
the roofs from Cabot Tower) and a satellite view. Estimated: the storeys of the porch, its columns, and the statue group,
which a 1 m grid blunts. Architect and dates: Wikipedia. The Wills Memorial Building next door is another building and is left out. `along` runs with the
front to the east-south-east; `out` runs towards Queens Road, to the south-south-west.
"""


def draw(h):
    s = h.site(107.5, 51.4561, -2.6053)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', face=None):
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, face, 0])
    # The front building: the tall glazed roof of the hall between two lower side ranges.
    box(-14.6, -6, -45, -10.4, 0, 19.7, 1.9, 'gabled')
    box(10, 19.6, -45, -10.4, 0, 19.7, 1.9, 'gabled')
    box(-6, 10, -40, -13, 0, 22.3, 3.7, 'gabled')
    box(-6, 10, -13, -10.4, 0, 18.2)
    # The centre of the front, stepping out to the porch: a rusticated ground floor, two pairs of columns, a pediment, and
    # three seated statues over it.
    box(-6, 10, -10.4, -5.2, 0, 18.4)
    box(-2.6, 6.8, -5.2, -2.6, 0, 7.2)
    box(-2.6, 6.8, -5.2, -4.2, 7.2, 15.2)
    for a in (-1.7, -0.1, 4.3, 5.9):
        p.append(part(s.circle(a, -3.4, 0.5, 10), 7.2, 15.2))
    box(-2.6, 6.8, -5.2, -2.6, 15.2, 16.4)
    box(-2.6, 6.8, -5.2, -2.6, 16.4, 18.6, 2.2, 'gabled', 107.5)
    box(-1.6, 5.8, -6.6, -4.6, 18.4, 19.6)
    box(1.2, 3.0, -6.4, -4.8, 19.6, 22.2, 1.4, 'pyramidal')
    for a in (-1.0, 3.7):
        box(a, a + 1.5, -6.4, -4.8, 19.6, 21.2, 1.0, 'pyramidal')
    # The link between the front building and the galleries behind.
    box(-6, 10, -49, -40, 0, 17.0)
    box(-12.5, -6, -49, -45, 0, 18.0)
    box(10, 20.5, -49, -45, 0, 18.6)
    # Three parallel top-lit galleries, the middle one lower.
    box(-14.6, -4.5, -73.5, -49, 0, 21.9, 1.8, 'gabled')
    box(-4.5, 9.8, -73.5, -49, 0, 20.7, 3.2, 'gabled')
    box(9.8, 20.2, -82, -49, 0, 21.9, 1.6, 'gabled')
    # The rear range, higher, across a small light well.
    box(-14.6, -3.2, -82, -73.5, 0, 21.0)
    box(-3.2, 9.8, -77, -73.5, 0, 20.5)
    box(-8.8, 22.6, -91.3, -82, 0, 25.6, 2.2, 'hipped')
    outline = [(-14.6, -10.4), (-6, -10.4), (-6, -5.2), (-2.6, -5.2), (-2.6, -2.6), (6.8, -2.6), (6.8, -5.2), (10, -5.2), (10, -10.4),
               (19.6, -10.4), (20.4, -82), (22.6, -82), (22.6, -91.3), (-8.8, -91.3), (-8.8, -82), (-14.6, -82)]
    # Its mark: the statues over the pediment, the porch with its arched door, and the plain walls on each side.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '####...####']
    # Seen from Queens Road: the camera looks north-north-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 17, 'g': mark}
