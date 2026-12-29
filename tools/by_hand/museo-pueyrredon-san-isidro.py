"""Museo Pueyrredon, San Isidro: a low white country house round a patio, with a Tuscan gallery to the river and a lookout.

The main house of the chacra of Juan Martin de Pueyrredon; the eight-columned gallery and the lookout as they stand are
credited to his son, the painter Prilidiano Pueyrredon (press and municipal accounts); restored in the 1940s. The outline and
the patio are OpenStreetMap's; ranges, lean-tos, parapets and the column line are placed from Esri's aerial picture. The
south-east range is partly under trees there and follows the outline. Heights are estimated from photographs of the river
front and the patio: columns 3.6 m, front 5 m, lookout 7 and 8.2 m. The two smaller buildings in the park are left out.

`along` runs north-east to the river bluff, `out` runs south-east.
"""


def draw(h):
    B = 41.7
    s = h.site(B, -34.470111, -58.503211)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def lean(a0, a1, o0, o1, top, rise, fall, base=0):
        p.append([[s.box(a0, a1, o0, o1)], base, top, rise, 'skillion', round(fall % 360, 1), 0])

    # The range on the river, and the gallery before it: eight columns between a pier and the blind end.
    box(8.4, 14.6, -12.4, 11.6, 5.1)
    box(14.6, 18.0, -10.4, 11.6, 4.7, 3.7)
    box(14.4, 18.3, -10.7, 11.6, 5.0, 4.7)
    box(14.6, 18.0, -10.4, 11.6, 0.15)
    box(17.1, 17.9, -10.3, -9.5, 3.7)
    for i in range(8):
        p.append(h.part(s.circle(17.5, -7.6 + i * 2.5, 0.36, 12), 0.15, 3.7))
    # The south-east range, with its white end wall beside the gallery.
    box(11.0, 18.0, 11.6, 14.3, 5.1)
    box(-10.0, 11.0, 8.4, 14.3, 4.7)
    # The south-west range, higher on the patio side, with the outer rooms under a lower roof.
    lean(-12.0, -7.2, -12.4, 8.4, 5.0, 0.5, B + 180)
    lean(-17.0, -12.0, -9.0, 8.4, 4.3, 0.6, B + 180)
    # The north-west range, the outside stair and the stepped lookout with its corner finials.
    box(-7.2, 8.4, -13.0, -6.6, 4.8)
    box(-5.4, -3.0, -12.6, -7.0, 6.2, 4.8)
    box(-3.0, 2.6, -13.0, -7.0, 8.2, 4.8)
    box(2.6, 6.4, -12.8, -7.0, 7.0, 4.8)
    for a, o in ((-2.7, -12.7), (-2.7, -7.3), (2.3, -12.7), (2.3, -7.3)):
        p.append(h.part(s.circle(a, o, 0.25, 8), 8.2, 9.0))
    for o in (-12.5, -7.3):
        p.append(h.part(s.circle(6.1, o, 0.25, 8), 7.0, 7.8))
    # The lean-to roof along the patio, on wooden posts.
    lean(5.2, 8.4, -6.6, 8.4, 3.4, 0.7, B + 180, 2.6)
    for o in (-6.2, -2.6, 1.0, 4.6, 8.0):
        box(5.4, 5.6, o - 0.1, o + 0.1, 2.6)
    # The well in the patio.
    p.append(h.part(s.circle(-0.3, 1.3, 0.8, 12), 0, 1.0))
    outer = s.ring([(-17, -9), (-12, -9), (-12, -12.4), (-7.2, -12.4), (-7.2, -13), (8.4, -13), (8.4, -12.4), (14.6, -12.4),
                    (14.6, -10.7), (18.3, -10.7), (18.3, 11.6), (18.0, 14.3), (-10, 14.3), (-10, 8.4), (-17, 8.4)])
    patio = s.box(-7.2, 5.2, -6.6, 8.4)
    mark = ['.......#.#.',
            '.......###.',
            '......#####',
            '......#####',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the lawn on the river side, to the east.
    return {'o': [outer, patio], 'p': p, 'v': 248, 'g': mark}
