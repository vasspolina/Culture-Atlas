"""Canberra Museum and Gallery: the North Building of Civic Square, Canberra.

Two upper floors of closely spaced upright fins stand over a set-back ground floor behind square columns, on all four
sides of a court; the gallery's own lower block fills most of the court, reached by a passage from the square. University
of Melbourne Archives holds Yuncken Freeman's drawings for the North Building, made in 1960.

Measured: the outline and the court, from OpenStreetMap; the block in the court and the passage, from a satellite picture.
Estimated: 12 m to the roof and 3.9 m under the upper floors (three storeys; the photographs give the proportion), about
7 m between columns, the depth of the walk, the 8 m of the court block. The fins and the red canopy are left out.
Seen: photographs from Civic Square, from London Circuit and from the corner of Theatre Lane.

`along` runs with the side on Civic Square, towards London Circuit; `out` runs from the building to the square.
"""


def draw(h):
    s = h.site(65, -35.2807, 149.131)
    A0, A1, O0, O1 = -61.3, 4.0, -47.5, 11.6        # the outside
    C0, C1, D0, D1 = -47.7, -10.0, -33.5, -2.2      # the court
    G, T = 3.9, 12.0
    P0, P1 = -29.5, -22.5                           # the passage from the square
    p = []

    def box(a0, a1, o0, o1, b, t):
        p.append(h.part(s.box(a0, a1, o0, o1), b, t))

    w, q = 1.6, 3.2           # the walk is deeper on the square
    # ground floor, set back behind the columns
    box(A0 + w, P0, D1, O1 - q, 0, G)
    box(P1, A1 - w, D1, O1 - q, 0, G)
    box(A0 + w, A1 - w, O0 + w, D0, 0, G)
    box(A0 + w, C0, D0, D1, 0, G)
    box(C1, A1 - w, D0, D1, 0, G)
    # the two upper floors, as four wings round the court
    box(A0, A1, D1, O1, G, T)
    box(A0, A1, O0, D0, G, T)
    box(A0, C0, D0, D1, G, T)
    box(C1, A1, D0, D1, G, T)
    # columns
    c = 0.45
    for i in range(10):
        a = A0 + c + (A1 - A0 - 2 * c) * i / 9
        for o in (O0 + c, O1 - c):
            box(a - c, a + c, o - c, o + c, 0, G)
    for i in range(1, 8):
        o = O0 + c + (O1 - O0 - 2 * c) * i / 8
        for a in (A0 + c, A1 - c):
            box(a - c, a + c, o - c, o + c, 0, G)
    # the gallery block in the court
    box(-46.0, -12.0, -21.5, -6.0, 0, 8.0)
    o = [s.box(A0, A1, O0, O1)]
    g = ['###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#..#...#..#',
         '#..#...#..#']
    return {'o': o, 'p': p, 'v': 300, 'g': g}
