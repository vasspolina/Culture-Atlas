"""The Harris (museum, art gallery and library), Market Square, Preston: a Greek Revival block with a raised lantern.

The whole building belongs to the one institution. Measured: every roof, parapet and terrace height, from the
Environment Agency's open 1 m lidar (first return), counted from the Market Square pavement (35.8 m above sea) and
shifted 0.5 to 1.5 m onto the OpenStreetMap outline (way 73584906). The survey also corrects two things in that outline:
the terrace runs the full width of the front, and the back has two short wings with a recess between them.
Seen in photographs: the front with its six-column portico and open piers on both sides, the two sides, and the roofs
from above. Estimated: column thickness, where the capitals end (19.2 m) and the depth of the recess behind the piers.
The stairs inside the terrace could not be made out and are left out.
`along` runs at 344.2 degrees (north along the front), `out` at 74.2 degrees (away from Market Square).
"""


def draw(h):
    s = h.site(344.2, 53.75914, -2.69842)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)
    p = [
        # the main block and the lower cornice strip along its front
        B(-20.4, 19.4, -12.2, 26.6, 0, 24.2),
        B(-20.4, 19.4, -14.2, -12.2, 19.2, 22.6),
        B(-20.4, 19.4, -14.2, -12.2, 0, 6.0),
        # two short wings at the back
        B(-20.4, -7, 26.6, 31, 0, 22.6),
        B(8.4, 19.4, 26.6, 31, 0, 22.6),
        # the terrace: solid under the portico, walls round the areas on both sides
        B(-12.2, 11, -26.3, -20.8, 0, 4.8),
        B(-20.4, 19.4, -27.2, -26.3, 0, 4.8),
        B(-12.2, 11, -22.6, -14.2, 0, 6.0),
        B(-20.4, -19.5, -26.3, -14.2, 0, 4.8),
        B(18.5, 19.4, -26.3, -14.2, 0, 4.8),
        # the lantern over the central hall
        B(-10.8, 9.8, -1, 18, 24.2, 35.6),
        B(-5.2, 4.6, 3.2, 12.6, 35.6, 37.5, 1.9, 'pyramidal'),
        # glazed roofs behind the parapet
        B(-18, -11.6, -9.6, -3.2, 24.2, 25.8, 1.6, 'pyramidal'),
        B(10.6, 17, -9.6, -3.2, 24.2, 25.8, 1.6, 'pyramidal'),
        B(-18, -11.6, 0, 15, 24.2, 26.0, 1.8, 'hipped'),
        B(10.6, 17, 0, 15, 24.2, 26.0, 1.8, 'hipped'),
        B(-18, -11.6, 18.6, 24.6, 24.2, 25.6, 1.4, 'pyramidal'),
        B(10.6, 17, 18.6, 24.6, 24.2, 25.6, 1.4, 'pyramidal'),
        B(-7.8, 7, 18.8, 24.6, 24.2, 25.9, 1.7, 'hipped'),
    ]
    # the portico: entablature and pediment, its roof running back over the front rooms
    roof = B(-11.4, 10.6, -20.6, -10, 19.2, 25.6, 2.8, 'gabled')
    roof[5] = 344.2
    p.append(roof)
    for i in range(6):
        p.append(P(s.circle(-10.3 + i * 3.96, -19.6, 0.72, 14), 6.0, 19.2))
    for a in (-10.3, 9.5):
        p.append(P(s.circle(a, -16.4, 0.72, 14), 6.0, 19.2))
    # square piers in front of the rooms on both sides
    for a in (-19.7, -16.9, -14.1, 13.1, 15.9, 18.7):
        p.append(B(a - 0.65, a + 0.65, -14, -12.9, 6.0, 19.2))
    outer = [(-20.4, -27.2), (19.4, -27.2), (19.4, 31), (8.4, 31), (8.4, 26.6), (-7, 26.6), (-7, 31), (-20.4, 31)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 74,
            'g': ['...#####...',
                  '...#.#.#...',
                  '.....#.....',
                  '...#####...',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '###########']}
