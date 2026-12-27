"""Yaroslavl Art Museum, main building: the Governor's House, 23 Volzhskaya Embankment, Yaroslavl.

A yellow three-storey house of the 1820s on the Volga embankment, with a hipped roof, a small look-out lantern on the
ridge, low attics on the river front, and on the garden side a glazed two-storey bay between two short wings, from which
two curved arcaded stairs run down into the Governor's Garden.

Sources: OpenStreetMap way 99952869 (the outline, without the bay and the stairs); photographs of the river front and of
the garden front (artmuseum.yar.ru, putevka.com); Esri World Imagery from above. Date: putevka.com and tripster.ru
(1821-1823 or 1821-1826).
Measured: the outline (42.3 x 27.8 m, OSM). Read off the photographs with the 42.3 m front as the scale: eaves 12.2 m,
bay 7.9 m, lantern 17.8 m. Bay and stairs are placed from the aerial picture. Estimated: the roof's rise (3 m), the
stairs' slope, the attics' depth.

`along` runs down the river front from its north corner (bearing 149); `out` goes through the house to the garden.
"""


def draw(h):
    c = h.site(0, 57.628135, 39.897176).at(35.6, 6.7)
    s = h.site(149.1, c[1], c[0])
    P = h.part
    L, M, D, E = 42.3, 21.15, 23.8, 12.2
    w0, w1 = 11.3, 31.0
    out = s.ring([(0, 0), (L, 0), (L, 27.8), (w1, 27.8), (w1, D), (w0, D), (w0, 27.8), (0, 27.8)])
    p = [P(out, 0, E)]
    p.append(P(s.box(-0.5, L + 0.5, -0.5, D + 0.4), E, E + 3.0, 2.7, 'hipped'))
    for a0, a1 in ((-0.5, w0 + 0.4), (w1 - 0.4, L + 0.5)):
        p.append(P(s.box(a0, a1, 12.0, 28.3), E, E + 2.4, 2.1, 'hipped'))
    # attics on the river front: a wider one in the middle, one over each end bay
    p += [P(s.box(M - 4.2, M + 4.2, -0.4, 0.5), E, E + 1.3), P(s.box(M - 2.0, M + 2.0, -0.4, 0.5), E + 1.3, E + 2.1),
          P(s.box(0.3, 4.6, -0.4, 0.5), E, E + 1.3), P(s.box(L - 4.6, L - 0.3, -0.4, 0.5), E, E + 1.3),
          P(s.box(1.5, 3.4, -0.4, 0.5), E + 1.3, E + 2.0), P(s.box(L - 3.4, L - 1.5, -0.4, 0.5), E + 1.3, E + 2.0)]
    # the look-out lantern
    p += [P(s.circle(M, 12, 2.7, 8), E + 1.5, 16.9), P(s.circle(M, 12, 3.0, 8), 16.9, 17.2), P(s.circle(M, 12, 1.9, 8), 17.2, 17.8)]
    # the glazed bay on the garden, its corners cut
    bay = [(w0, D), (w1, D), (w1, 28.0), (28.6, 32.8), (13.7, 32.8), (w0, 28.0)]
    p += [P(s.ring(bay), 0, 7.5), P(s.ring([(M + (a - M) * 1.03, o + (0.4 if o > 30 else 0)) for a, o in bay]), 7.5, 7.9)]
    # landings and the two curved stairs, falling away from the bay
    for q in (-1, 1):
        def X(d):
            return M + q * d
        p.append(P(s.ring([(X(7.6), 32.8), (X(w1 - M), 28.0), (X(13.6), 28.0), (X(13.6), 31.6), (X(8.6), 33.8)]), 0, 3.8))
        inner = [(10.0, 33.2), (10.4, 36.0), (11.2, 38.8), (12.4, 41.4), (14.0, 43.8), (16.0, 46.0)]
        outer = [(13.6, 31.6), (13.6, 34.6), (14.2, 37.4), (15.2, 39.8), (16.6, 42.0), (18.4, 44.0)]
        for i in range(5):
            p.append(P(s.ring([(X(inner[i][0]), inner[i][1]), (X(inner[i + 1][0]), inner[i + 1][1]),
                               (X(outer[i + 1][0]), outer[i + 1][1]), (X(outer[i][0]), outer[i][1])]), 0, 3.6 - 0.68 * i))
    return {
        'o': [out, s.ring(bay)],
        'p': p,
        'v': 48,
        'g': ['.....#.....',
              '....###....',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '###.#.#.###',
              '###########',
              '##.#.#.#.##',
              '#.#######.#'],
    }
