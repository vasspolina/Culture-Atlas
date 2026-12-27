"""Museo Luis Alberto Solari, Fray Bentos: a hall of 1879 with a temple front on Plaza Constitucion.

Built in 1879 for the Sociedad Cosmopolita (Trip.com; the date is over the door), the museum since 1989.
Measured: plan and heights, from Uruguay's open 10 cm surface model and orthophoto (IDEuy): the hall is 19 by 31 m, its roof 6.3 m at the
eaves and 7.7 m at the ridge behind parapets of 7.7 m, the gable over the porch 8.9 m. OpenStreetMap has no outline here.
Estimated from a photograph of the front: floor level, steps, the four columns and the height of the beam over them.

`along` runs north-east with the front on Treinta y Tres; `out` runs south-east, to the square.
"""


def draw(h):
    s = h.site(44.5, -33.11614, -58.31361)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    A0, A1, O0, O1 = -13.2, 5.5, -32.4, -1.0
    box(A0, A1, O0, O1, 6.3)
    p.append([[s.box(A0 + 0.5, A1 - 0.5, O0 + 0.5, O1 - 0.4)], 6.3, 7.7, 1.4, 'gabled', 44.5, 0])
    # Parapets on all four sides, and the cornice of the front.
    box(A0, A1, O0, O0 + 0.5, 8.0, 6.3)
    box(A0, A0 + 0.5, O0, O1, 7.7, 6.3)
    box(A1 - 0.5, A1, O0, O1, 7.7, 6.3)
    box(A0, A1, O1 - 0.4, O1, 7.7, 6.3)
    box(A0 - 0.3, A1 + 0.3, O1, O1 + 0.4, 6.8, 6.3)
    # The porch: floor and steps, four columns, beam, pediment, and the taller gable that backs it.
    a0, a1, o1 = -7.6, 0.1, 2.4
    box(a0, a1, O1, o1, 0.75)
    for i in range(3):
        box(a0 + 1.4, a1 - 1.4, o1 + 0.4 * i, o1 + 0.4 * (i + 1), 0.6 - 0.18 * i)
    for a in (a0 + 0.45, a0 + 2.3, a1 - 2.3, a1 - 0.45):
        box(a - 0.45, a + 0.45, o1 - 0.95, o1 - 0.05, 1.1, 0.75)
        p.append(h.part(s.circle(a, o1 - 0.5, 0.36, 12), 1.1, 5.6))
    box(a0, a1, O1, o1, 6.8, 5.6)
    box(a0, a1, O1, o1 - 0.9, 7.4, 6.8)
    p.append([[s.box(a0 - 0.2, a1 + 0.2, o1 - 0.5, o1 + 0.2)], 6.8, 8.2, 1.4, 'gabled', 44.5, 0])
    p.append([[s.box(a0, a1, o1 - 1.0, o1 - 0.5)], 6.8, 8.9, 1.2, 'gabled', 44.5, 0])
    o = [s.ring([(A0, O0), (A1, O0), (A1, O1), (a1, O1), (a1, o1), (a0, o1), (a0, O1), (A0, O1)])]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '####.#.####',
            '####.#.####',
            '..#######..']
    return {'o': o, 'p': p, 'v': 332, 'g': mark}
