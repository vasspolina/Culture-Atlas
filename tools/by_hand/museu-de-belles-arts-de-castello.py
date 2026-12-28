"""Museu de Belles Arts de Castello: the museum by Mansilla + Tunon, opened in January 2001 (comunitatvalenciana.com, COAM's Arquitectura).

A tall metal-clad block of galleries stands at the east end, its roof cut into five parallel rooflight bars. A low glazed front with a
flat roof runs along the avenue before it, round an open court. The old school cloister with its cypresses lies in the middle under one
roof that falls to the garden, with a rooflight and a small chapel with a round apse; the workshops stand at the west end in a long
narrow block with a stepped roof of its own.

Sources: photographs from all four streets and the architects' plans and section (archiweb.cz); a photograph over the cloister roof
(the architects' blog); IGN's aerial photograph and lidar heights; the Catastro's outlines.
Read off the section, and agreeing with the lidar: gallery block 19.6 m, its bars 23.6 m, front 3.8 m, glazed strip at the back 5.2 m.
Measured by lidar: cloister about 5 m at the outer wall, chapel about 7.5 m, west block 10 to 13 m. The gallery block is placed from the
architects' plan and the aerial (the Catastro sets it about 4 m too far north).
Estimated: the lower west edge of the gallery block (16 m) and the boxes on it, the cloister's rooflight, the steps of the west block.
Left out: the letters in the front, plant on the west block, sun louvres.

Frame: h.site(108.2) at the pin: `along` runs east-south-east with the avenue, `out` south-south-west to the back street, in metres.
"""


def draw(h):
    s = h.site(108.2, 39.982305, -0.030194)
    P, b, r = h.part, s.box, s.ring

    def fall(pts, base, top, roof, bearing):
        return [[r(pts)], base, top, roof, 'skillion', bearing % 360, 0]

    N, S = -19.8, 18.2                                   # gallery block, north and south faces
    p = [P(b(20.4, 24.6, N, S), 0, 16), P(b(24.6, 51.8, N, S), 0, 19.6)]
    for i in range(5):                                   # rooflight bars and the boxes at their west ends
        o = N + 7.6 * i
        p += [P(b(24.6, 51.8, o, o + 4.3), 19.6, 23.6), P(b(20.4, 24.6, o, o + 4.3), 16, 19.6)]
    p += [
        P(b(20.4, 51.6, S, 23), 0, 5.2),                 # glazed strip at the back
        # low front round its court
        P(b(11.3, 26.7, -40.6, N), 0, 3.8), P(b(26.7, 48.7, -40.6, -36.2), 0, 3.8), P(b(48.7, 52.4, -40.6, N), 0, 3.8),
        P(b(11.3, 20.4, N, 23), 0, 3.8)]                 # between block and cloister
    # cloister, its roof falling to the garden
    A, B, C, D = (-39.8, -40.6), (11.3, -40.6), (11.3, 23), (-39.8, 23)
    a, c, d, e = (-26, -25.1), (-2.5, -25.1), (-2.5, 4), (-26, 4)
    p += [fall([A, B, c, a], 0, 5.2, 1.7, 198.2), fall([B, C, d, c], 0, 5.2, 1.7, 288.2),
          fall([C, D, e, d], 0, 5.2, 1.7, 18.2), fall([D, A, a, e], 0, 5.2, 1.7, 108.2),
          fall([(1.2, -29), (9.6, -29), (9.6, -18.3), (1.2, -18.3)], 3.6, 8, 3, 108.2),    # rooflight
          P(b(-43.4, -32, -2.6, 5.2), 0, 7.5), P(s.arc(-43.4, 1.3, .1, 3.9, 90, 270), 0, 7.5)]    # chapel
    # west block
    p += [P(b(-58.3, -48.9, -40.9, 22.7), 0, 10.2)] + [P(b(-58.3, -48.9, -40.9 + 7.2 * i, -37.3 + 7.2 * i), 10.2, 13) for i in range(6)]
    p += [P(b(-48.9, -39.8, 10.6, 22.7), 0, 3.9)]
    o = [(-58.3, -40.9), (-48.9, -40.9), (-48.9, 10.6), (-39.8, 10.6), (-39.8, 5.2), (-43.4, 5.2), (-46.7, 3.4), (-47.3, 1.3), (-46.7, -.8),
         (-43.4, -2.6), (-39.8, -2.6), (-39.8, -40.6), (52.4, -40.6), (51.8, 23), (-58.3, 22.7)]
    return {'o': [r(o)], 'p': p, 'v': 240, 'g': [
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '#.........#',
        '#.........#',
        '#.........#',
        '#.........#',
        '###########',
        '#.#.#.#.#.#',
        '###########']}
