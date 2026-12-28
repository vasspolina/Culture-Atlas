"""Museu Nacional de la Ciencia i de la Tecnica de Catalunya (MNACTEC), Rambla d'Egara 270, Terrassa: the wool mill Vapor Aymerich,
Amat i Jover, by Lluis Muncunill, 1907-08, with a later entrance block on the Rambla.

The one great weaving hall has a saw-tooth roof of brick vaults: 23 rows, each a run of seven arched lights that face north. On
the west court stand the engine house, under a segmental vault with a double outside stair, its two lower wings with scalloped tops, and
the brick chimney. Low sheds and an arched gate close the court on the Rambla. North of them is the white entrance block with its tall
porch on thin columns.

Sources: photographs of the court, the roofs and the Rambla front on arquitecturacatalana.cat, the national aerial, the cadastre
(parcel 7324450), OpenStreetMap (chimney: place and 42 m), the Catalan 1 m lidar of 2021-23. Measured above the court: roof valleys 7.0 m, crests
9.7, where two vaults meet about 8.9; the spacing of the rows (8.22 m) and vaults (8.1 m); engine house 14.4, its wings 9.3, entrance
block 10.4, porch 10.7, sheds 5.4, gate 8.6. Estimated: how the chimney narrows, the stair, the gate's opening, the places of the porch
columns. The lights are drawn with stepped, not curved, heads. Left out: the gable-roofed sheds and tanks on the uphill east side, which no
photograph shows to be the museum's.

Frame: h.site(72.6) at 41.565414, 2.008052: `along` runs across the hall away from the Rambla, `out` to the right, down its length, in metres.
"""


def draw(h):
    s = h.site(72.6, 41.565414, 2.008052)
    P, r, x = h.part, s.ring, s.box
    p = []
    W, E, S = -22.4, 36.2, 112.6

    def falls(ring, base, top, roof):
        q = P(ring, base, top, roof, 'skillion')
        q[5] = 162.6           # down toward the south end
        return q

    # The saw-tooth hall.
    p.append(falls(r([(-24.4, -76), (37.6, -80.6), (37, -73.2), (W, -73.2)]), 0, 7.8, 0.8))
    for i in range(-8, 15):
        a = round(-7.4 + 8.22 * i, 2)
        b = min(round(a + 8.22, 2), S)
        roof = (b - a) / 8.22
        p.append(falls(x(W, E, a, b), 0, 8.9, 1.9 * roof))
        comb = [(W, b)]
        for k in range(7):
            c = -18.2 + 8.12 * k
            comb += [(c - 2.7, b - 0.15), (c - 2.7, a), (c + 2.7, a), (c + 2.7, b - 0.15)]
        p.append(falls(r(comb + [(E, b)]), 7, 9.7, 2.7 * roof))
    # Engine house and its two wings.
    q = P(x(-38.5, W, 14.3, 27), 0, 14.4, 1.5, 'round')
    p.append(q)
    for o0, o1 in ((-0.1, 4.7), (4.7, 9.5), (9.5, 14.3), (27, 31.3), (31.3, 35.6), (35.6, 39.9)):
        p.append(P(x(-38.5, W, o0, o1), 0, 9.3, 0.8, 'round'))
    p += [P(x(-41.3, -38.5, 19.2, 22.2), 0, 2.8), P(x(-41.3, -38.5, 17.2, 19.2), 0, 1.4), P(x(-41.3, -38.5, 22.2, 24.2), 0, 1.4)]
    # The chimney.
    ca, co = -32.1, 52.2
    p += [P(s.circle(ca, co, 2.6, 8), 0, 6.8)]
    p += [P(s.circle(ca, co, rad, 16), lo, hi) for rad, lo, hi in ((1.9, 6.8, 18), (1.7, 18, 29), (1.5, 29, 40.4), (1.75, 40.4, 42))]
    # Entrance block.
    p += [P(x(-61, -24, -30.6, -18.8), 0, 10.4), P(x(-54.5, -24, -18.8, -10.8), 0, 6.5)]
    p.append(P(r([(-64.9, -10.7), (-67.4, -24.1), (-54.7, -26.3), (-54.2, -10.8)]), 10.1, 10.7))
    p += [P(s.circle(-58.3, -14.2, 2.1, 20), 0, 10.1), P(x(-63.8, -54.5, -11.6, -10.9), 0, 10.1)]
    p += [P(s.circle(a, o, 0.25, 8), 0, 10.1) for a, o in ((-66.4, -22), (-65.8, -18.6), (-65.2, -15.2))]
    # Sheds and gate on the Rambla.
    p.append(P(r([(-59.9, 15.5), (-64.1, -6.5), (-59.3, -7.4), (-44.5, -7.5), (-44.2, 0.3), (-57.5, 0.3), (-54.9, 14.3)]), 0, 5.4))
    p.append(P(r([(-58, 25.3), (-53, 24.3), (-47.4, 54.2), (-52.3, 55.1)]), 0, 5.4))
    p += [P(r([(-60.4, 15.6), (-54.1, 14.2), (-53.6, 17), (-59.9, 18.3)]), 0, 4.8), P(r([(-59.2, 22), (-52.9, 20.7), (-52.2, 24.2), (-58.5, 25.4)]), 0, 4.8)]
    g = P(r([(-60.4, 15.6), (-54.1, 14.2), (-52.2, 24.2), (-58.5, 25.4)]), 4.8, 8.6, 1.6, 'round')
    g[6] = 1                   # the vault runs through the gate
    p.append(g)
    o = [(-24.4, -76), (37.6, -80.6), (E, -73.2), (E, S), (W, S), (W, 39.9), (-38.5, 39.9), (-38.5, -0.1), (W, -0.1), (W, -10.8), (-54.2, -10.8),
         (-64.9, -10.7), (-67.4, -24.1), (-61, -25.2), (-61, -30.6), (W, -30.6)]
    sheds = [(-60.4, 15.6), (-64.1, -6.5), (-59.3, -7.4), (-44.5, -7.5), (-44.2, 0.3), (-57.5, 0.3), (-54.9, 14.3), (-47.4, 54.2), (-52.3, 55.1)]
    return {'o': [r(o), r(sheds), s.circle(ca, co, 2.6, 8)], 'p': p, 'v': 112, 'g': [
        '.........#.',
        '.........#.',
        '.........#.',
        '...###...#.',
        '..#####..#.',
        '..#####..#.',
        '##.#.#.##.#',
        '##.#.#.####',
        '###########',
        '#.##.##.#.#',
        '#.##.##.#.#']}
