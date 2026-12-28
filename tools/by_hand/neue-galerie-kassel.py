"""Neue Galerie, Schoene Aussicht 1, Kassel: a long two-storey picture gallery of red sandstone on the edge of the
Karlsaue. Four corner pavilions stand a little forward of the long sides, each with a small pediment; the entrance front
at the north-east end and the opposite end have one as well. A low hipped roof, its middle glazed.

Measured: Hesse's open 1 m surface and terrain models (heights above the garden path: eaves 14.9 m, ridge 18.8, tops of
the pediments 15.9 to 16.2, entrance terrace 1, porch 6.8) and the walls from the state's building model (LoD2,
DEHE06180000xb22). OpenStreetMap way 69907606 has the same shape. Photographs seen: the entrance front, the garden side
square on, both garden corners, the street side from both ends. Estimated: the columns of the porch (to 5.8 m; places
read off the photograph of the front) and the height of the garden door. Left out: statues at the garden door,
mouldings, windows.

Frame: h.site(45.9, 51.3094, 9.493): `along` runs north-east to the entrance front, `out` south-east to the garden.
"""


def draw(h):
    s = h.site(45.9, 51.3094, 9.493)
    P = []

    def box(a0, a1, o0, o1, *more, falls=None):
        q = h.part(s.box(a0, a1, o0, o1), *more)
        q[5] = falls
        P.append(q)

    box(-37, 52.7, -11.9, 10.8, 0, 18.8, 3.9, 'hipped')
    # Pavilions on the garden side; on the street side only their pediments stand out.
    for a0, a1, g in ((-37, -12.4, -30.1), (28, 52.7, 35.1)):
        box(a0, a1, 8.6, 13.2, 0, 16.2, 1.3, 'skillion', falls=135.9)
        box(g, g + 10.7, 9.4, 13.5, 0, 16.2, 1.3, 'gabled', falls=45.9)
        box(g, g + 10.7, -12.3, -8.4, 0, 16, 1.1, 'gabled', falls=45.9)
    box(-37.4, -33.4, -4.9, 5.7, 0, 15.9, 1, 'gabled', falls=135.9)
    box(49, 53.1, -4.5, 6.2, 0, 16.1, 1.2, 'gabled', falls=135.9)
    # Entrance: terrace with steps, and the porch.
    box(52.7, 56.4, -4.8, 6.5, 0, 1)
    box(56.4, 57.6, -4.8, 6.5, 0, .7)
    box(57.6, 58.8, -4.8, 6.5, 0, .35)
    for o in (-1.7, -.7, 2.4, 3.4):
        P.append(h.part(s.circle(53.8, o, .35, 10), 1, 5.8))
    for o in (-4.1, 4.9):
        box(53.1, 54.4, o, o + .9, 1, 5.8)
    box(53.1, 54.4, -4.1, 5.8, 5.8, 6.8)
    box(5.7, 9.9, 10.8, 11.5, 0, 6.3)             # garden door
    o = s.ring([(-37, -11.9), (-29.9, -11.9), (-29.9, -12.3), (-19.2, -12.3), (-19.2, -11.9), (35.1, -11.9), (35.1, -12.3), (45.8, -12.3), (45.8, -11.9),
                (52.7, -11.9), (52.7, -4.8), (58.8, -4.8), (58.8, 6.5), (52.7, 6.5), (52.7, 13.2), (45.8, 13.2), (45.8, 13.5), (35.1, 13.5), (35.1, 13.2),
                (28, 13.2), (28, 10.8), (9.9, 10.8), (9.9, 11.5), (5.7, 11.5), (5.7, 10.8), (-12.4, 10.8), (-12.4, 13.2), (-19.4, 13.2), (-19.4, 13.5),
                (-30.1, 13.5), (-30.1, 13.2), (-37, 13.2), (-37, 5.7), (-37.4, 5.7), (-37.4, -4.9), (-37, -4.9)])
    return {
        'o': [o],
        'p': P,
        'v': 272,           # from the garden at the entrance end: the porch and the long side together
        'g': ['.....#.....',
              '..#######..',
              '###########',
              '####...####',
              '#.##...##.#',
              '###########',
              '###########',
              '##.#.#.#.##',
              '##.#.#.#.##',
              '###########'],
    }
