"""Pensacola Museum of Art, 407 South Jefferson Street, Pensacola, Florida: the city's first permanent jail, built in 1906.

A two-storey Spanish Revival block on the corner of Main Street, with tiled eaves running round it between white corner
piers and a curved white gable over the door. A plain wing with a level parapet stands behind, with an
open porch along its north side.

Sources: the 2006 laser survey of Escambia County (USGS 3DEP, about one point a square metre): eaves, roofs and plan,
above the street corner, moved 1.1 m west to sit on the map. OpenStreetMap way 911111425. Esri aerial. Four photographs of
the front (Historic Pensacola, Enjoy Florida, Pensacola Museum) solved together for what the survey is too coarse to show:
the piers and the gable. Dates: Pensacola Museum of Art entries at Visit Pensacola and Pensapedia.
Measured: eaves 9.2, tiled roof 10.7, rear wing 10.4, its west strip 9.2, porch 4.8 falling to 4.5; from the photographs,
piers 11.0 (+-0.1) and gable 13.5 (+-0.2).
Estimated: how far the eaves stand out (1.1), the steps of the gable's curve, the porch posts.
Left out: the open steel trellis at the Main Street door, the brackets, a long piece of roof machinery (12.9).

`along` runs east to the Jefferson Street front (bearing 78.5), `out` runs south to Main Street.
"""


def draw(h):
    s = h.site(78.5, 30.407899, -87.213511)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def eaves(pts, falls):
        q = h.part(s.ring(pts), 9.2, 10.7, 1.4, 'skillion')
        q[5] = falls % 360
        p.append(q)

    W, E, N, S = 4.8, 13.7, -18.8, 5.2
    box(W, E, N, S, 9.2)
    box(W, E - 1, N + 1, S - 1, 10.5, 9.2)
    # tiled eaves, broken by the piers and the gable
    eaves([(E - 1, S - 1.9), (E + 1.1, S - 1.9), (E + 1.1, -4.2), (E - 1, -4.2)], 78.5)
    eaves([(E - 1, -9.3), (E + 1.1, -9.3), (E + 1.1, N + 1.9), (E - 1, N + 1.9)], 78.5)
    eaves([(W + 1.7, S - 1), (E - 1.9, S - 1), (E - 1.9, S + 1.1), (W + 1.7, S + 1.1)], 168.5)
    eaves([(W + 1.7, N - 1.1), (E - 1.9, N - 1.1), (E - 1.9, N + 1), (W + 1.7, N + 1)], 348.5)
    # corner piers
    for a0, a1 in ((W, W + 1.7), (E - 1.9, E)):
        box(a0, a1, S - 1.9, S, 11, 9.2)
        box(a0, a1, N, N + 1.9, 11, 9.2)
    # curved gable over the door, in steps
    for half, lo, hi in ((2.55, 9.2, 11.9), (1.9, 11.9, 12.6), (1.2, 12.6, 13.1), (0.5, 13.1, 13.5)):
        box(E - 0.9, E, -6.75 - half, -6.75 + half, hi, lo)
    # rear wing
    box(-15.2, W, -15.4, 2.8, 10.4)
    box(-17.4, -15.2, -12, 2.8, 9.2)
    # porch on its north side
    q = h.part(s.box(-13, -2, -18.1, -15.4), 4.2, 4.8, 0.3, 'skillion')
    q[5] = 348.5
    p.append(q)
    for a in (-12.9, -9.4, -5.9, -2.4):
        box(a, a + 0.3, -18, -17.7, 4.2)
    o = [(W, N), (E, N), (E, S), (W, S), (W, 2.8), (-17.4, 2.8), (-17.4, -12), (-15.2, -12), (-15.2, -15.4), (W, -15.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 285, 'g': [
        '.....#.....',
        '....###....',
        '##..###..##',
        '##.#####.##',
        '###########',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#...#.#.',
        '.###...###.']}
