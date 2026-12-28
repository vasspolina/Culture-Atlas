"""Museo Mandralisca, Via Mandralisca 13, Cefalu: the baron's palace, one long three-storey house along the south side of the narrow street, with a
small light court and a short wing at the back.

Measured: Sicily's open 1:2,000 map (outline, eaves 13.0 m above the street at the middle of the front), its 2 m terrain model (the street climbs from
10.2 m above the sea at the west end to 12.8 at the east end; heights here count from the middle, 11.5) and its 20 cm aerial of 2019 (ridge line).
Photographs seen: the street front from the west, twice (frammentirivista.it, artsupp.com); no open view of the back, which is drawn from the aerial.
Estimated: the ridge (1.9 m above the eaves) and the fall of the back wing's roof.
Left out: the block with grey roofs and white walls behind, and the glazed passage beside it, since no source says they belong to the museum.

Frame: h.site(80.6, 38.03965833, 14.02099444): `along` runs east up the street, `out` south; the front faces `-out`.
"""


def draw(h):
    s = h.site(80.6, 38.03965833, 14.02099444)
    r = lambda pts, *a: h.part(s.ring(pts), *a)

    def lean(ring, high, low, falls):
        q = r(ring, 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    P = [
        r([(-19.9, -5.7), (21.2, -5.7), (21.5, 1.1), (15.7, 1.4), (15.7, 3.2), (4.7, 4.1), (4.4, 1.1), (2.6, 1), (2.8, 4.1), (-17.2, 4.1), (-17.7, 2.2), (-18.7, 2.3)], 0, 13),
        lean([(-19.9, -5.7), (21.2, -5.7), (21.4, -.8), (-19.1, -.8)], 14.9, 13, 350.6),        # roof slopes
        lean([(-19.1, -.8), (21.4, -.8), (21.5, 1.1), (-18.8, 1.1)], 14.9, 14.2, 170.6),
        lean([(-17.9, 1.1), (2.6, 1.1), (2.8, 5.2), (-4.6, 5.7), (-16.8, 6.2)], 14.2, 12.3, 170.6),
        lean([(4.4, 1.1), (15.7, 1.1), (15.7, 3.2), (4.7, 4.1)], 14.2, 13, 170.6),
        lean([(-10.8, 5.9), (-4.6, 5.7), (-4.2, 11.4), (-10.7, 12)], 12.3, 11, 170.6),          # back wing
    ]
    return {
        'o': [s.ring([(-19.9, -5.7), (21.2, -5.7), (21.5, 1.1), (15.7, 1.4), (15.7, 3.2), (4.7, 4.1), (4.4, 1.1), (2.6, 1), (2.8, 5.2), (-4.6, 5.7), (-4.2, 11.4), (-10.7, 12),
                      (-10.8, 5.9), (-16.8, 6.2), (-17.7, 2.2), (-18.7, 2.3)])],
        'p': P,
        'v': 145,
        'g': ['###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#######.#'],
    }
