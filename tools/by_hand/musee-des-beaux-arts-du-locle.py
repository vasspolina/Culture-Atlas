"""Musée des beaux-arts du Locle (MBAL), Rue Marie-Anne-Calame 6, Le Locle.

Three parts in one row on the street: a long gallery block of 1931 with a blank upper wall over shop-size windows, the entrance
pavilion with its tall curved roof, and a wing of arched windows whose roof is glazed. The pavilion and wing are of 1906 by the
architects Jean and Eugène Crivelli; the museum moved in in 1913 (the museum's own account, through a search summary).

Measured: all heights and edges, from swisstopo's lidar surface (2025), above the pavement at the entrance (921.1 m above sea),
read against the swisstopo aerial photograph and OpenStreetMap's outline, which is a metre short at the back and at the
north-east end. Photographs show the street front from the front and from both ends. Seen only from above: the back.
Estimated: the width of the dormer over the entrance.

`along` runs north-east with the street front, `out` south-east to the street.
"""


def draw(h):
    b = 47
    s = h.site(b, 47.059391, 6.750903)
    part, box = h.part, s.box

    def lean(pts, lo, hi, down):
        q = part(s.ring(pts), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = down % 360
        return q

    p = []
    # The gallery block: walls to the cornice, then a low gabled roof.
    p.append(part(box(-40.2, -14.6, -8, 7.1), 0, 12.2))
    p.append(part(box(-39.8, -14.6, -7.6, 6.5), 12.2, 13.1))
    p.append(part(box(-39.8, -14.6, -7.6, 6.5), 13.1, 15.1, 2, 'gabled'))
    # The entrance pavilion and its curved roof, flat on top, with a dormer.
    p.append(part(box(-14.7, -5.3, -9, 7.6), 0, 12.8))
    for d, lo, hi in ((.6, 12.8, 14.4), (1.1, 14.4, 15.6), (1.8, 15.6, 16.8), (2.6, 16.8, 18.0)):
        p.append(part(box(-14.7 + d, -5.3 - d, -9 + d, 7.6 - d), lo, hi))
    p.append(part(box(-11.2, -8.8, 5.2, 7.1), 12.8, 14.6))
    # The arched wing: a steep foot to the roof, then slopes to a ridge that ends in a hip at the north-east.
    p.append(part(box(-5.3, 12.5, -9, 7.3), 0, 12.1))
    p.append(part(box(-5.3, 12, -8.4, 6.8), 12.1, 13.6))
    p.append(part(box(-5.3, 11.5, -7.8, 6.3), 13.6, 15))
    p.append(lean([(-5.3, -.75), (4, -.75), (11.5, 6.3), (-5.3, 6.3)], 15, 18.1, b + 90))
    p.append(lean([(-5.3, -.75), (4, -.75), (11.5, -7.8), (-5.3, -7.8)], 15, 18.1, b - 90))
    p.append(lean([(4, -.75), (11.5, 6.3), (11.5, -7.8)], 15, 18.1, b))
    outer = s.ring([(-40.2, -8), (-14.7, -8), (-14.7, -9), (12.5, -9), (12.5, 7.3), (-5.3, 7.3), (-5.3, 7.6), (-14.7, 7.6), (-14.7, 7.1), (-40.2, 7.1)])
    mark = ['.....###...',
            '....#####..',
            '....#####..',
            '###########',
            '#####.#.###',
            '#####.#.#.#',
            '#####.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the street, looking north-west.
    return {'o': [outer], 'p': p, 'v': 325, 'g': mark}
