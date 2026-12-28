"""Museo de Bellas Artes Gravina (MUBAG), Alicante: the palace of the counts of Lumiares, built between 1748 and 1808
(alicanteturismo.com), a plain stone block 45 m long with three storeys of windows and balconies on Calle Gravina.

The tiled roof rises from the long street front and from both side streets to flat roofs in the middle, and stops there against the
taller flats behind.

Sources: photographs of the front from both ends (tourism, press); the Catastro's outline, where the block is two parcels, 13 and 15;
IGN's aerial photograph and lidar heights. Measured, to about a metre: the plan, eaves 14.6 m, flat roofs 18.5 to 18.8 m, roof terrace
19.3 m. Estimated: the line of the hips. Left out: balconies, doorways, plant on the terrace. OpenStreetMap maps only the eastern
two thirds of the block.

Frame: h.site(56) at 38.345556, -0.479667: `along` runs north-east with the front, `out` south-east to Calle Gravina, in metres.
"""


def draw(h):
    s = h.site(56, 38.345556, -0.479667)
    P, b, r = h.part, s.box, s.ring

    def lean(ring, down):
        q = P(r(ring), 14.6, 18.4, 3.8, 'skillion')
        q[5] = down
        return q
    A, B, C, D = (-20.5, 14.4), (24.8, 14.3), (23.7, -7), (-22.1, -3.2)               # corners of the block
    a, c, d, e = (-15.5, 2.4), (12.8, 2.4), (12.6, -6.5), (-16.4, -3)                 # inner edge of the slopes
    block = [A, B, C, (-7, -5.7), (-7, -2.7), D]
    p = [
        P(r(block), 0, 14.6),
        lean([A, B, c, a], 146), lean([B, C, d, c], 56), lean([D, A, a, e], 236),
        P(r([a, c, d, (-7, -5.7), (-7, -2.7), e]), 14.6, 18.4),
        P(b(5.8, 13.4, -5.8, 4), 14.6, 18.8),
        P(b(-17.8, -9, -2.6, 4.8), 14.6, 18.5),
        P(b(-5.7, -.4, -5.4, 7.4), 14.6, 19.3)]
    return {'o': [r(block)], 'p': p, 'v': 305, 'g': [
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.........#',
        '#.#.###.#.#',
        '#...###...#',
        '#...###...#']}
