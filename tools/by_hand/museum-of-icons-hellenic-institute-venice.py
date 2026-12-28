"""Museum of Icons, Hellenic Institute, Campo dei Greci, Venice: the Scoletta di San Nicolo, whose upper floor is the museum, set back behind its small court,
and the Institute's own Collegio Flangini, which joins it on the canal. Both are by Baldassare Longhena (Web Gallery of Art; captions of the photographs).

Plan: OpenStreetMap's outline, where the two stand as one, checked against Veneto's 1:5,000 survey and its 2024 aerial. No survey of heights is open for
Venice. Heights are worked out from four photographs whose camera was found from corners on the plan: the Collegio 11.2 m at the eaves (two pictures: 10.7
and 11.3), the Scoletta 9.6 (three: 8.6, 9.9 and 10.2), its cornice between the floors 4.9. The roofs are laid out from the aerial: a long hipped one over
the Scoletta, a hip and a gable round a flat roof over the Collegio.
Estimated: how far the roofs rise, and the Collegio's rear house at the east end (9 m), which no photograph shows.
Left out: the church and its bell tower beside it, the court walls and gates.

`along` runs east, `out` south; the Collegio's front stands on the canal at along -17.5, the Scoletta's at -10.5.
"""


def draw(h):
    s = h.site(90, 45.43565, 12.3447)
    r, part = s.ring, h.part

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    C, S = 11.2, 9.6
    p = [part(r([(-17.3, -13.1), (7.5, -10.5), (6.3, -1.7), (-4.4, -2.6), (-4.7, 1.7), (-10.2, 1.5), (-17.8, 1.2)]), 0, C)]
    a, b, c = (-13.6, -7.2), (-13.9, -2.3), (7.2, -6)
    p += [lean([(-17.3, -13.1), a, b, (-17.8, 1.2)], C, 12.8, 270), lean([(-17.8, 1.2), (-10.2, 1.5), (-10.2, -2.2), b], C, 12.8, 180),
          lean([(-17.3, -13.1), (7.5, -10.5), c, a], C, 12.8, 5), lean([(-4.4, -2.6), (6.3, -1.7), c, (-4.6, -6.7)], C, 12.8, 175)]
    # rear house
    p += [part(r([(7.5, -10.5), (7.7, -11.7), (19.7, -10.1), (18.5, -1.6), (11.6, -2.4), (11.2, -.1), (6.2, -.7)]), 0, 9),
          lean([(11.8, -11.2), (15.7, -10.6), (14.9, -2), (11.4, -2.4)], 9, 10.2, 278), lean([(15.7, -10.6), (19.7, -10.1), (18.5, -1.6), (14.9, -2)], 9, 10.2, 98)]
    # Scoletta, its two cornices and its roof
    N, F, G, H = (-10.2, 1.5), (-10.9, 10), (14.6, 12.4), (16.2, .5)
    p += [part(r([N, F, G, H, (11.2, -.1), (9.3, -.4), (9, 2.8), (-4.7, 1.8)]), 0, S),
          part(r([(-10.8, 1.5), (-11.5, 10.1), (-10.7, 10.1), (-10, 1.5)]), 4.7, 5.1), part(r([(-10.9, 1.5), (-11.7, 10.6), (-10.7, 10.6), (-10, 1.5)]), 9, S)]
    e, f = (-6.3, 6.1), (11, 7.2)
    p += [lean([N, F, e], S, 11, 275), lean([F, G, f, e], S, 11, 185), lean([G, (15.9, 2.8), f], S, 11, 98), lean([(-10.2, 1.5), e, f, (15.9, 2.8)], S, 11, 5)]
    o = [(-17.3, -13.1), (7.5, -10.5), (7.7, -11.7), (19.7, -10.1), (18.5, -1.6), (11.6, -2.4), (11.2, -.1), H, G, F, N, (-17.8, 1.2)]
    return {'o': [r(o), r([(-4.4, -2.6), (6.3, -1.7), (6.2, -.7), (9.3, -.4), (9, 2.8), (-4.7, 1.8)])], 'p': p, 'v': 100,
            'g': ['###########',
                  '#.........#',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '.#.#...#.#.',
                  '.#.#.#.#.#.',
                  '.#.#.#.#.#.',
                  '.#.#.#.#.#.',
                  '###########']}
