"""Kenwood House, Hampstead Heath, London (Robert Adam, 1764 to 1779; north wings George Saunders, 1790s; service wing 1790s).

Measured: the plan is OpenStreetMap's; the heights are read from the Environment Agency's 1 m lidar surface model, each
taken from the ground beside that part (the service wing stands about 3 m lower down the slope than the house). Shapes are
from photographs on Wikimedia Commons (the south front from the heath, the portico on the north side, the service wing's
cupola) and a satellite view. Estimated: the chimneys, the pediments, and the number of veranda posts. `along` runs with
the south front to the east-north-east; `out` runs down the slope to the south-south-east.
"""


def draw(h):
    s = h.site(67, 51.571388888, -0.1675)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The house: three storeys to the south with a low hipped roof and a shallow pediment, a lower part to the north.
    box(-24.1, 0.4, 0.5, 10.0, 0, 14.0, 2.6, 'hipped')
    p.append([[s.box(-17.5, -6, 4.0, 10.5)], 0, 13.6, 2.0, 'gabled', 67, 0])
    box(-26.8, -2, -7.2, 0.5, 0, 12.6, 2.4, 'hipped')
    # The north portico: four columns under a pediment.
    p.append([[s.box(-20.6, -7.9, -10.6, -7.0)], 8.6, 11.4, 1.9, 'gabled', 67, 0])
    for a in (-20.0, -16.2, -12.3, -8.5):
        p.append(part(s.circle(a, -10.0, 0.55, 10), 0, 8.6))
    for a, o in ((-26.0, -6.0), (-2.8, -6.0), (-19.8, 1.6), (-4.2, 1.6), (-22.6, 5.5), (-1.0, 5.5)):
        box(a - 0.8, a + 0.8, o - 0.6, o + 0.6, 9, 15.0)
    # The two brick wings that enclose the forecourt on the north.
    box(-37.8, -27, -19.3, 1.5, 0, 12.0, 3.0, 'hipped')
    box(-2, 8.2, -19.0, 0.5, 0, 12.0, 3.0, 'hipped')
    # The orangery to the west and Adam's library to the east, each joined to the house by a lower link.
    box(-48.2, -28.7, 1.6, 9.7, 0, 8.4, 2.4, 'hipped')
    box(-28.7, -24.1, 1.5, 8.6, 0, 5.5)
    box(4.8, 25.4, 0.8, 10.4, 0, 8.4, 2.4, 'hipped')
    box(0.4, 4.8, 0.5, 9.4, 0, 5.8)
    # The service wing: a range beside the library, a slanting range, a square block with a cupola, and a yard behind.
    box(8.2, 30.4, -16.9, -9.5, 0, 7.8, 3.0, 'gabled')
    box(8.2, 30.4, -9.5, -0.5, 0, 6.8, 2.6, 'gabled')
    p.append(part(s.ring([(26.6, -16.7), (42.5, -28.4), (47.0, -20.5), (32.5, -10.5)]), 0, 7.6, 3.2, 'gabled'))
    p.append(part(s.ring([(43.5, -29.0), (53.3, -28.9), (56.5, -24.0), (54.0, -17.0), (46.0, -16.5), (42.0, -21.5)]), 0, 10.4, 3.2, 'pyramidal'))
    box(47.6, 50.0, -23.9, -21.5, 9.4, 12.6)
    p.append(part(s.circle(48.8, -22.7, 1.4, 12), 12.6, 14.0, 1.4, 'dome'))
    for a, o in ((44.5, -26.5), (54.0, -22.0)):
        box(a - 0.8, a + 0.8, o - 0.5, o + 0.5, 7, 12.0)
    p.append(part(s.ring([(53.3, -28.9), (65.5, -38.2), (66.5, -31.0), (54.5, -20.5)]), 0, 8.0, 3.0, 'gabled'))
    p.append(part(s.ring([(65.5, -38.2), (69.9, -38.2), (69.9, -5.5), (63.5, -9.5), (63.0, -30.0)]), 0, 8.0, 3.0, 'gabled'))
    p.append(part(s.ring([(54.0, -20.5), (63.5, -22.0), (66.0, -9.5), (60.0, -11.5)]), 0, 7.6, 2.8, 'gabled'))
    # The veranda along its south side, on thin posts.
    p.append([[s.box(38, 66, -12.6, -7.4)], 2.6, 4.0, 1.0, 'skillion', 157, 0])
    for i in range(7):
        a = 39 + i * 4.3
        box(a - 0.25, a + 0.25, -8.2, -7.7, 0, 2.6)
    box(38, 54, -16.5, -12.6, 0, 3.4)
    outline = [(25.4, 10.6), (25.4, 0.8), (30.4, 0.8), (30.5, -4.9), (69.9, -4.4), (69.9, -38.2), (65.5, -38.2), (53.3, -28.9),
               (43.5, -29.1), (26.6, -16.7), (8.2, -17.0), (8.2, -19.0), (-1.9, -19.1), (-2.0, -7.1), (-7.9, -7.3), (-7.9, -10.6),
               (-20.6, -10.6), (-20.7, -7.3), (-26.8, -7.3), (-26.6, -19.3), (-37.9, -19.3), (-38.7, 1.5), (-48.3, 1.5), (-48.4, 9.6),
               (-24.1, 9.6), (0.4, 10.2)]
    # Its mark: the tall house under its pediment, with the orangery and library low on each side.
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###.#.#.###',
            '#.#######.#',
            '###.#.#.###',
            '###########']
    # Seen from the heath, the south front: the camera looks north-north-west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 337, 'g': mark}
