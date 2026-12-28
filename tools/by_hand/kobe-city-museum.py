"""Kobe City Museum, Kobe: the 1935 Yokohama Specie Bank, a stone block with six Doric columns set into its long front.

By Kotaro Sakurai's office, 1935; enlarged by Sakakura Associates and opened as the museum in 1982 (BELCA prize text).
The enlargement stands behind, to the west, under a long copper vault. The outline is OpenStreetMap's and agrees with
two aerial pictures, which give the vault's plan and the raised roof room. The heights are estimates: the front, 16.3 m, and its columns and end blocks
are measured in a straight-on photograph against the mapped width of 52 m; the vault (20 m) and the roof under it
(14 m) are guesses, since no photograph from the street shows them. The west side is drawn as plain walls. The plant
on the roof and the statues at the door are left out.
`along` runs east (91.9 degrees) towards the front; `out` runs south.
"""
import math


def draw(h):
    s = h.site(91.9, 34.68722222, 135.19305556)
    a0, a1, o0, o1, top, low = -38.9, 14.7, -32.2, 19.8, 16.3, 12
    p = [
        h.part(s.box(-16, a1 - 1.8, o0, o1 - .8), 0, low),                 # the old bank, behind its columns
        h.part(s.box(a0, -16, 9, o1 - .8), 0, low),
        h.part(s.ring([(-16, o0), (a1 - .5, o0), (a1 - .5, o1 - .3), (a0, o1 - .3), (a0, 9), (-16, 9)]), low, top),
        h.part(s.box(a0, -16, o0, 9), 0, 14),                             # the enlargement
        h.part(s.box(a1 - 8.5, a1, 11.8, o1), 0, top),                    # the end blocks of the two fronts
        h.part(s.box(a1 - 8.5, a1, o0, -24.6), 0, top),
        h.part(s.box(a0, a0 + 8.5, 11.8, o1), 0, top),
        h.part(s.box(a1 - 1.8, a1 - .1, -24.6, 11.8), 0, .9),             # the step under the columns
        h.part(s.box(-17, -11, -23, -12), 14, 18),                        # the roof room
    ]
    for o in (6.7, 1.5, -3.7, -8.9, -14.1, -19.4):
        p.append(h.part(s.circle(a1 - 1.1, o, .85, 16), .9, low))
    x0, x1 = a0 + 8.5, a1 - 8.5
    for i in range(1, 7):                                                 # the piers of the south front
        a = x0 + (x1 - x0) * i / 7
        p.append(h.part(s.box(a - .7, a + .7, o1 - .8, o1 - .3), 0, low))
    # The copper vault, in steps.
    n = 7
    for i in range(n):
        c = math.sqrt(1 - ((i + .4) / n) ** 2)
        p.append(h.part(s.box(-27 - 8 * c, -27 + 8 * c, -29 + 8 * (1 - c), 8 - 8 * (1 - c)), round(14 + 6 * i / n, 2), round(14 + 6 * (i + 1) / n, 2)))
    mark = ['###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 305, 'g': mark}
