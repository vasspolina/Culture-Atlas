"""Museo Luigi Bailo, Borgo Cavour 24, Treviso: a former convent round two square cloisters, rebuilt by Studiomas and Heinz Tesar (archdaily.com),
whose white front on the forecourt carries a hanging slab and the tall end of a long skylit gallery.

Plan measured: Veneto's surveyed building outline and aerial, moved 0.9 m west and 2.7 m north to lie on OpenStreetMap's outline of the museum.
Heights read from the architects' published sections (archdaily.com, seen small) set to that plan, checked against square-on photographs of the front and
of the north side: eaves 8.8, ridges 11.3, skylit gallery 12.4, hanging slab 4.3 to 9.6 (within about half a metre). They count from the forecourt, which
stands five steps above the street.
The brick range on the north-east: eaves 13.3, read from the north-side photograph and, for its southern part, from the cloister; its roofs' rise is estimated.
Its room over an open porch on three columns is from the architects' plans; no photograph of that side was seen.
Photographs seen: the front (visitmuseumtreviso.com, archdaily.com), the north side (bettiolsrl.com), the side yard (pinterest), both cloisters (artribune.com).
Left out: the city library, the orange building on the right of the front, a separate institution.

Frame: h.site(82.3, 45.667803, 12.238215): `along` runs east along Borgo Cavour, `out` south; the front faces `out`.
"""


def draw(h):
    s = h.site(82.3, 45.667803, 12.238215)

    def across(ring, base, top, roof):
        q = h.part(ring, base, top, roof, 'gabled')
        q[6] = 1
        return q
    lean = h.part(s.box(12.9, 17, -22, -6), 0, 10.4, 1.6, 'skillion')     # the narrow cloister walk under the brick range, falling west
    lean[5] = 262.3
    return {
        'o': [s.ring([(-22.9, 26.2), (-20.2, 26.2), (-20.2, 26.9), (-6.7, 26.9), (-6.7, 26.2), (-.6, 26.2), (-.6, 21.9), (-3.1, 21.9), (-3.1, 5.8),
                      (12.9, 5.8), (12.9, 21.8), (23.4, 21.8), (23.4, -8.8), (29.1, -8.8), (29.1, -17.5), (21.5, -17.5), (21.5, -22), (20.6, -22),
                      (20.6, -34), (-14.5, -34), (-14.5, -2.6), (-17.8, -2.6), (-17.8, -4.2), (-22.9, -4.2)]),
              s.box(-3.1, 12.9, -21.9, -6)],
        'p': [
            h.part(s.box(-14.5, -3.1, -34, 26.2), 0, 11.3, 2.5, 'hipped'),         # west wing, front to back
            h.part(s.box(-8.8, 13.6, -34, -21.9), 0, 11.3, 2.5, 'gabled'),         # north wing
            h.part(s.box(-8.8, 18.2, -6, 5.8), 0, 11.3, 2.5, 'gabled'),            # wing between the cloisters
            h.part(s.box(12.9, 23.4, -6, 21.8), 0, 11.3, 2.5, 'hipped'),           # east wing
            lean,
            h.part(s.box(-3.1, -.6, 21.9, 26.2), 0, 8.8),                          # right end of the front
            h.part(s.box(-22.9, -17.8, 17, 26.2), 0, 8.8),                         # left end of the front
            h.part(s.box(-22.9, -17.8, -4.2, 17), 0, 7.6, 1.1, 'gabled'),          # low range behind it
            h.part(s.box(-17.8, -14.5, -2.6, 26.9), 0, 12.4),                      # skylit gallery
            h.part(s.box(-18.9, -13.8, 26.2, 26.9), 0, 4.3),                       # its foot, at the door
            h.part(s.box(-20.2, -6.7, 26.2, 26.9), 4.3, 9.6),                      # hanging slab
            h.part(s.box(-10.7, -6.3, -34, -28.5), 0, 11.5, 1.3, 'gabled'),        # gabled head on the north side
            across(s.box(13.6, 20.6, -34, -22), 0, 15, 1.7),                       # brick range: north end, gable to the west
            h.part(s.box(17, 21.5, -22, -8.8), 0, 14.4, 1.1, 'gabled'),            # its middle
            h.part(s.box(21.5, 25, -17.5, -8.8), 0, 4.5),                          # its garden room, ground floor
            h.part(s.box(21.5, 29.1, -17.5, -8.8), 4.5, 15, 1.7, 'hipped'),        # upper floors, over the porch
            *[h.part(s.box(28.3, 28.9, o - .3, o + .3), 0, 4.5) for o in (-17, -13.15, -9.3)],
        ],
        'v': 352,
        'g': ['...##......',
              '...##......',
              '.#########.',
              '.##..######',
              '.##..######',
              '.#########.',
              '###########',
              '#..........',
              '###########',
              '##..#..##.#',
              '##..#..##.#'],
    }
