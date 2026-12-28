"""Gallery of Fine Arts, Gift Collection of Rajko Mamuzić, Vase Stajića 1, Novi Sad: the villa of the Radulović family
by the architect Filip Smith (the city's tourist pages), a gallery since 1974.

A symmetrical house shaped like a square set on its corner, with the front and back corners cut off: two rounded bays swell
out on both sides of a recessed entrance, a porch with a balcony stands before it, and the back is a shallow
hollow over a raised terrace. Low metal roofs climb to an attic storey of the same outline, drawn in, under a roof of
its own; a low wing stands against each back side.

Measured: the outline from OpenStreetMap, whose place and turn agree with Esri's aerial pictures. Solved from three
photographs together (the front, a drone view of the front, the back), taking the plan as symmetrical: the main eaves
8.1 m, the attic's eaves 10.6 m (each about 0.5 m either way), the balcony 4.5 m, the low wings 6.5 m, the depth of the hollow at the
back, the attic's outline and the porch. Estimated: the rise of the attic roof (1.7 m) and the low wings' flat roofs.
The low wings were seen in part only; the two long sides at a slant.

`along` runs from left to right for someone looking out of the front (bearing 81), `out` runs back, away from the square.
"""
from math import atan2, degrees


def draw(h):
    s = h.site(81, 45.2521, 19.8453)
    part, c = h.part, 1.2     # c: the axis of the house

    def ring(pts):
        return s.ring([(c + x, y) for x, y in pts])

    def both(half):    # a symmetrical outline from its right half, front to back
        return ring(half + [(-x, y) for x, y in reversed(half)])

    def face(low1, low2, rest, base, top):    # a roof plane that falls to the edge low1-low2
        q = part(ring([low1, low2] + rest), 0, top, top - base, 'skillion')
        dx, dy = low2[0] - low1[0], low2[1] - low1[1]
        n = (dy, -dx)
        if (rest[0][0] - low1[0]) * n[0] + (rest[0][1] - low1[1]) * n[1] > 0:
            n = (-n[0], -n[1])
        q[5] = round((81 + degrees(atan2(n[1], n[0]))) % 360)
        return q

    eave, attic, top = 8.1, 10.6, 12.3
    F, D, K, M = (6.4, -11.5), (12.7, -4.2), (4.2, 4.1), (2.2, .5)
    bay = [(2.3, -11.2), (3.0, -11.4), (3.6, -12.0), (4.3, -12.4), (5.1, -12.5), (5.9, -12.1)]
    A, S, R, T = (3.1, -10.7), (8.1, -5.2), (2.6, -.4), (2.5, -5.6)    # the attic: front, side, back; T: its ridge
    body = bay + [F, D, K, M]
    p = [part(both(body), 0, eave), part(both([A, S, R]), 0, attic)]
    for m in (1, -1):
        f = lambda q: (m * q[0], q[1])
        # The roof round the attic: the long side, the slanting back.
        p += [face(f(F), f(D), [f(S), f(A)], eave, 9.6), face(f(D), f(K), [f(R), f(S)], eave, 9.8),
              # The attic's roof.
              face(f(A), f(S), [f(T)], attic, top), face(f(S), f(R), [f(T)], attic, top),
              # The low wing against the back side.
              part(ring([f(q) for q in ((10.7, -2.2), (13.2, .2), (7.8, 5.5), (5.3, 3.0))]), 0, 6.5),
              # A post of the porch.
              part(ring([f(q) for q in ((1.0, -15.8), (1.65, -15.8), (1.65, -15.1), (1.0, -15.1))]), 1.0, 4.0)]
    p += [face((-A[0], A[1]), A, [T, (-T[0], T[1])], attic, top), face((-R[0], R[1]), R, [T, (-T[0], T[1])], attic, top),
          # The porch: its floor with the steps at both sides, and the balcony.
          part(both([(1.8, -16.0), (3.4, -13.9), (3.6, -11.9), (2.3, -11.2)]), 0, .5),
          part(both([(1.8, -16.0), (2.6, -13.9), (3.1, -11.5), (2.3, -11.2)]), .5, 1.0),
          part(both([(1.9, -16.0), (2.0, -14.4), (3.2, -12.9), (3.3, -11.7), (2.3, -11.2)]), 4.0, 4.5),
          # The terrace at the back.
          part(both([(2.2, .5), (4.2, 4.1), (5.1, 3.4), (5.1, 4.5), (3.5, 5.3)]), 0, 1.6)]
    outline = both([(1.8, -16.0), (3.4, -13.9), (3.6, -12.0)] + bay[3:] + [F, D, (10.7, -2.2), (13.2, .2), (7.8, 5.5), (5.3, 3.0),
                                                                        (5.1, 4.5), (3.5, 5.3)])
    # The front: the attic, the two bays with their tall windows, the porch between them.
    mark = ['...#####...',
            '...#.#.#...',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.#####.##',
            '##.#...#.##',
            '####...####',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 171, 'g': mark}
