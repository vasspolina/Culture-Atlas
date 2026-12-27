"""Villa Lina, the Museo de Arte Sacro of Asuncion: an Italianate villa behind a raised terrace with balusters.

An early 20th-century house on the Cerro Antequera, at Manuel Dominguez and Paraguari, bought by the Fundacion Nicolas Dario
Latourrette Bo in 2008 and opened as the museum in 2010 (ABC Color, La Nacion, Portal Guarani).
Measured: the plan, from Esri's satellite picture, moved 2 m south to agree with OpenStreetMap's outline of the villa.
Estimated: every height, from the one photograph of the garden front (Portal Guarani), taking the terrace balustrade as 0.95 m;
the north-east wing and the porch on the street are known from above only. The large sheds north-west of it, which
OpenStreetMap also labels with the museum's name, are not the villa and are left out.

`along` runs north-east with the garden front, `out` runs south-east, away from the garden.
"""


def draw(h):
    s = h.site(31.5, -25.289738, -57.632733)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The terrace, its balustrade, and the stair to the garden.
    box(-7.9, 6.7, -13.3, -5.6, 1.4)
    for a0, a1, o0, o1 in ((-7.9, -3.0, -13.3, -12.9), (0.1, 6.7, -13.3, -12.9), (-7.9, -7.5, -12.9, -6.2)):
        box(a0, a1, o0, o1, 2.35, 1.4)
    for i in range(4):
        box(-2.6, -0.3, -13.3 - 0.6 * (4 - i), -13.3 - 0.6 * (3 - i), 0.3 + 0.3 * i)
    for a in (-2.8, -0.1):
        box(a - 0.25, a + 0.25, -15.7, -13.3, 1.5)
        box(a - 0.35, a + 0.35, -16.0, -15.3, 2.0)
    # The rooms behind the open gallery, and the wing at each end of it.
    box(-6.8, 6.7, -2.8, 9.0, 6.0)
    box(-6.8, -5.2, -5.6, -2.8, 6.0)
    box(5.2, 6.7, -5.6, -2.8, 6.0)
    # The gallery: columns under a deep entablature, with the taller balustrade over it.
    for a in (-5.0, -2.5, 0, 2.5, 5.0):
        w = 0.4 if abs(a) == 5 else 0.22
        box(a - w, a + w, -6.5, -6.5 + 2 * w, 5.4, 1.4)
    box(-5.4, 5.4, -6.1, -2.8, 6.0, 5.4)
    box(-5.4, 5.4, -6.7, -6.1, 6.4, 5.4)
    box(-5.4, 5.4, -6.6, -6.2, 7.3, 6.4)
    # The parapets round the roof, and the low tiled roof behind them.
    for a0, a1, o0, o1 in ((-6.8, -5.4, -5.6, -5.2), (5.4, 6.7, -5.6, -5.2), (-6.8, -6.4, -5.2, 9.0), (6.3, 6.7, -5.2, 9.0), (-6.4, 6.3, 8.6, 9.0)):
        box(a0, a1, o0, o1, 6.9, 6.0)
    p.append([[s.box(-5.2, 6.2, -5.0, 6.4)], 6.0, 7.2, 1.1, 'gabled', 121.5, 0])
    # The north-east wing and the porch on the street.
    p.append(h.part(s.ring([(6.7, -3.0), (11.7, -3.0), (13.2, -2.1), (13.2, 0.9), (11.9, 5.8), (6.7, 6.2)]), 0, 5.4))
    box(-9.1, -6.8, -0.9, 3.8, 6.6)
    box(-10.4, -9.1, -3.0, -0.9, 0.9)
    o = [s.ring([(-7.9, -13.3), (-2.9, -13.3), (-2.9, -15.7), (0, -15.7), (0, -13.3), (6.7, -13.3), (6.7, -3.0), (11.7, -3.0), (13.2, -2.1),
                 (13.2, 0.9), (11.9, 5.8), (6.7, 6.2), (6.7, 9.0), (-6.8, 9.0), (-6.8, 3.8), (-9.1, 3.8), (-9.1, -0.9), (-6.8, -0.9), (-7.9, -6)])]
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##...#.#.#.',
            '#.....#####',
            '......#####']
    # Seen from the garden, a little from the right, as in the photograph.
    return {'o': o, 'p': p, 'v': 105, 'g': mark}
