"""Freer Gallery of Art (National Museum of Asian Art), Washington: Charles A. Platt's granite palazzo on the south side of
the National Mall, Jefferson Drive at 12th Street SW, built 1916-21 and opened in 1923.

A single block of Milford pink granite around an open courtyard: one tall gallery storey on a raised basement, a cornice
and a balustrade parapet, and in the middle of the north (Mall) front a slightly projecting entrance bay with one large
arched doorway and a solid attic. The gallery ranges are top-lit; their low glazed and metal roofs sit behind the
parapet and are hardly seen from the street.

The Arthur M. Sackler Gallery (1987) is mostly underground; its granite entrance pavilion with six small pyramidal roofs
stands apart in the Enid A. Haupt Garden, about 30 m east of the Freer, and joins it only below ground. The pin sits on
the Freer, so only the Freer is drawn here.

Sources: the OpenStreetMap outline of the Freer (relation 1029355, from DC GIS: about 70 m east-west by 62 m north-south,
with the courtyard as an inner ring, about 19 by 20 m), which is kept for positions; Wikipedia (architect, dates,
materials); a frontal Commons photograph of the north front (Freer_Gallery_of_Art.jpg). Heights are estimated from that
photograph against the mapped 70 m width: cornice about 13 m, top of the balustrade about 15 m, central attic about 16 m.
The width of the entrance bay (about 20 m) is measured from the photograph; the skylight roofs are estimated.

Frame: bearing 90 at the pin, so `along` runs east along the Mall front and `out` runs south; in this file positions are
written as east and north metres from the pin, `n` below, and turned into the frame with out = -north.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    W, E, S, N = -12.5, 57.0, -32.0, 26.5          # main block (east, north metres from the pin)
    cw, ce, cs, cn = 12.7, 31.7, -15.8, 4.6         # open courtyard
    eave, rail = 13.0, 15.0                         # cornice, top of the balustrade

    p = []
    # the four gallery ranges around the courtyard, walls to the cornice
    ranges = [(W, E, cn, N), (W, E, S, cs), (W, cw, cs, cn), (ce, E, cs, cn)]
    for e0, e1, n0, n1 in ranges:
        p.append(part(box(e0, e1, n0, n1), 0, eave))
    # balustrade parapet: a thin band on the outer edge and round the courtyard
    t = 0.6
    for e0, e1, n0, n1 in [(W, E, N - t, N), (W, E, S, S + t), (W, W + t, S, N), (E - t, E, S, N),
                           (cw - t, ce + t, cn, cn + t), (cw - t, ce + t, cs - t, cs), (cw - t, cw, cs, cn), (ce, ce + t, cs, cn)]:
        p.append(part(box(e0, e1, n0, n1), eave, rail))
    # the north front steps forward a little where the mapped outline does, and the entrance bay with its attic
    p.append(part(box(0.8, 42.5, N, 29.4), 0, rail))
    p.append(part(box(12.0, 32.0, N - 1.0, 29.9), 0, 16.2))
    # low top-lit roofs over the gallery ranges, set back behind the parapet
    for e0, e1, n0, n1 in ranges:
        a, b, c, d = e0 + 3, e1 - 3, n0 + 3, n1 - 3
        if e0 == W and e1 == E:
            p.append(part(box(a, b, c, d), eave, 16.0, 3.0, 'hipped'))
        else:
            p.append(part(box(a, b, n0, n1), eave, 16.0, 3.0, 'gabled'))

    outline = [s.ring([(e, -n) for e, n in [(W, S), (E, S), (E, N), (42.5, N), (42.5, 29.4), (32.0, 29.4), (32.0, 29.9),
                                             (12.0, 29.9), (12.0, 29.4), (0.8, 29.4), (0.8, N), (W, N)]])]
    return {
        'o': outline,
        'p': p,
        'v': 180,
        'g': [
            '#.#.###.#.#',
            '###########',
            '#.........#',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########',
        ],
    }
