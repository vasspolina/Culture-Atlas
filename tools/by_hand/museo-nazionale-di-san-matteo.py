"""Museo Nazionale di San Matteo, Pisa: a former convent round a cloister, with a small white entrance block on the piazza.

Plan: Regione Toscana's building survey, close to OpenStreetMap's outlines. Heights: the region's 1 m surface model of
2021 above the survey's ground level: roof ridges 12.2 m, falling to 9.4 m round the cloister and 7.4 m on the garden
side to the east; the raised south-west range 14.6 m; the entrance block 8.7 m. Photographs seen: the entrance front with
its pediment (Wikimedia Commons), the group from across the Arno (Flickr), and the region's view from above. Estimated
from the first of them: the pediment, 8 m wide and 9.9 m high. The range behind the entrance is drawn because
OpenStreetMap maps the two as one building. The church of San Matteo, between the cloister and the river, and the
Prefettura next door are other buildings and are left out. `along` runs east-south-east, down the Arno; `out` runs
south-south-west, to the river.
"""


def draw(h):
    s = h.site(117, 43.71491, 10.4077)
    part = h.part
    E, S, W, N = 117, 207, 297, 27

    def slope(pts, base, top, roof, down):
        return [[s.ring(pts)], base, top, roof, 'skillion', down, 0]
    court = s.ring([(13, 39.1), (12.6, 7.1), (35, 3.7), (38.3, 38.8)])
    cloister = s.ring([(.4, -10.3), (8.9, -12.1), (9.9, -7), (37, -10.9), (44.6, -15.6), (42.9, -22.1), (52.7, -24.4),
                       (57.3, 1), (60, 22.7), (51.2, 23.8), (53, 38.4), (48.1, 39.4), (47.9, 46.6), (32.5, 44.6),
                       (10.2, 45.7), (10.2, 43.3), (2.3, 43.8), (2.4, 34.3), (1.5, 8.3)])
    entrance = s.ring([(-16.1, 8.3), (-6.9, 8.5), (-6, 34.5), (2.4, 34.3), (2.3, 43.8), (-14.6, 44.9), (-15.1, 34.7)])
    p = [[[cloister, court], 0, 7.2, 0, '', None, 0],
         # west range: a short slope out, a long one to the cloister, and the raised part at the river end
         slope([(.4, -10.3), (4.6, -11.2), (5, 18), (1.7, 18)], 7, 12.2, 1.8, W),
         slope([(4.6, -11.2), (8.9, -12.1), (9.9, -7), (12.6, 7.1), (13, 39.1), (4.6, 39.1)], 7, 12.2, 2.9, E),
         part(s.ring([(1.6, 17.5), (8.6, 17.5), (9, 43.4), (2.3, 43.8)]), 7, 14.6, .9, 'gabled'),
         # north range, along the garden
         slope([(5, -2), (9.9, -7), (37, -10.9), (45, -14), (45, -6)], 7, 12.2, 1.2, N),
         slope([(5, -2), (45, -6), (35, 3.7), (12.6, 7.1)], 7, 12.2, 2.8, S),
         # east range: up from the cloister, then the long slope down to the garden
         slope([(35, 3.7), (43.5, -12), (46.5, 39), (38.3, 38.8)], 7, 12.3, 2.9, W),
         slope([(43.5, -15.9), (54.2, -16.2), (57.3, 1), (60, 22.7), (51.2, 23.8), (53, 38.4), (46.5, 39)], 7, 12.3, 5, E - 5),
         part(s.ring([(44.4, -16), (42.9, -22.1), (52.7, -24.4), (54.2, -16.2)]), 7, 10.8),
         # south side, against the church
         slope([(9, 39.1), (31.8, 38.9), (32.5, 44.6), (9, 45.7)], 7, 14.7, 1, N),
         part(s.ring([(31.8, 38.8), (48.1, 39.4), (47.9, 46.6), (32.5, 44.6)]), 0, 7.7),
         # the entrance block with its pediment, and the range behind it
         part(entrance, 0, 8.4),
         part(s.ring([(-11.8, 43.6), (-3.6, 43.1), (-3.5, 44.3), (-11.7, 44.8)]), 8.2, 8.5),
         [[s.ring([(-11.8, 43.6), (-3.6, 43.1), (-3.5, 44.3), (-11.7, 44.8)])], 8.5, 9.9, 1.4, 'gabled', E, 1],
         part(s.ring([(-16.1, 8.3), (-6.9, 8.5), (-6, 34.5), (-15.1, 34.7)]), 0, 12.3, .5, 'gabled')]
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '###########',
            '#.........#',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#...###...#',
            '#...###...#',
            '###########']
    # Seen from the river side, looking north-north-east at the entrance.
    return {'o': [cloister, entrance], 'p': p, 'v': 27, 'g': mark}
