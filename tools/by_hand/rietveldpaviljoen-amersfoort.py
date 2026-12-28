"""Rietveldpaviljoen (De Zonnehof), Amersfoort: Gerrit Rietveld's art pavilion of 1959, a square glass box on a lawn with
planes of white and dark blue brick set against it and a flat roof with a skylight.

Sources: the national building register (building 0307100000347785: outline), the AHN lidar surface and the national
aerial (PDOK); photographs of all but the south-west side (wijamersfoort.nl, plaece.nl, and image-search copies of
pictures on visitutrechtregion.com, ad.nl, tijdvooramersfoort.nl and Jan Versnel's of about 1959).
Measured: the square, 19.7 m a side, the roof at 6.7 m, the skylight and the chimney's top at 8.9 m. (Dutch Wikipedia
gives 18 by 18 by 6 m.) Read off the photographs: where each brick plane begins and ends, the band at the gallery floor.
Estimated: how far the glass lies behind the brick (0.35 m); the south-west side, seen only at its west corner, is drawn
as a plain wall.
`along` runs toward the lawn, north-east (bearing 45), the side with the entrance; `out` runs to the right, south-east.
"""


def draw(h):
    s = h.site(45, 52.1519, 5.38389)
    part = h.part
    p = []
    A0, A1, O0, O1, TOP = -18.4, 1.3, 4.1, 23.8, 6.7
    G, T = 0.35, 0.4

    def box(a0, a1, o0, o1, base, top):
        p.append(part(s.box(a0, a1, o0, o1), base, top))
    box(A0 + G, A1 - G, O0 + G, O1 - G, 0, 6.4)                  # the glass box
    box(A0, A1, O0, O1, 6.4, TOP)                                # the roof's edge
    # the band at the gallery floor, in front of the glass only
    box(A1 - G, A1 - 0.1, O0 + T, O1 - G, 3.1, 3.5)
    box(-10.4, -4.0, O1 - G, O1 - 0.1, 3.1, 3.5)
    box(A0 + T, -9.5, O0 + 0.1, O0 + G, 3.1, 3.5)
    # brick planes: lawn side
    box(A1 - T, A1, 13.9, 20.6, 0, 6.4)
    # south-east side: dark by the entrance, glass, then white
    box(-4.0, A1, O1 - T, O1, 0, 6.4)
    box(A0, -10.4, O1 - T, O1, 0, 6.4)
    # north-west side
    box(-9.5, A1, O0, O0 + T, 0, 6.4)
    # south-west side
    box(A0, A0 + T, O0, O1, 0, 6.4)
    # the chimney against the white wall
    box(-16.4, -14.6, O1, O1 + 0.9, 0, 8.9)
    # the skylight: three strips
    for a in (-14.6, -11.4, -8.1):
        box(a, a + 3.0, 13.1, 19.4, TOP, 7.4)
    o = [(A0, O0), (A1, O0), (A1, O1), (-14.6, O1), (-14.6, O1 + 0.9), (-16.4, O1 + 0.9), (-16.4, O1), (A0, O1)]
    mark = ['###########',
            '#.#####.#.#',
            '#.#####.#.#',
            '###########',
            '#.#####.#.#',
            '#.#####.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 250, 'g': mark}
