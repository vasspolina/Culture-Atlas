"""Faberge-Museum, Sophienstrasse 30, Baden-Baden: a town house of yellow sandstone on the avenue, three storeys over a basement.

The house stands with one side against number 32; that neighbour and the flat-roofed block behind it are left out.

Measured: walls and roof from the state survey's building model (LoD2, basemap.de): eaves 13.7 m to the street and 11.5 m
at the back, ridge 17.6 m. OpenStreetMap's outline agrees to within half a metre. Seen in photographs: the whole street
front (smartergerman.com) and its entrance (Flickr, Wikipedia), and the roof from above (Esri World Imagery). Estimated from
these: the four dormers, the shallow end bay on the right of the front, and the band under the roof. The back was seen
from the air only.

`along` runs east-north-east with the street front (bearing 60), `out` south-south-east, away from the street.
"""


def draw(h):
    s = h.site(60)
    part, box = h.part, s.box
    p = []
    # The house, its two unequal roof slopes meeting at the ridge.
    p.append([[box(-10.6, 8.8, -6.1, -1.7)], 0, 17.6, 3.9, 'skillion', 330, 0])
    p.append([[box(-10.6, 8.8, -1.7, 5.7)], 0, 17.6, 6.1, 'skillion', 150, 0])
    # The end bay on the right, the band under the roof, and the plinth.
    p.append(part(box(-10.7, -6.3, -6.5, -6.1), 0, 13.4))
    p.append(part(box(-10.9, 8.8, -6.8, -6.1), 13.1, 13.7))
    p.append(part(box(-10.7, 8.8, -6.6, -6.1), 0, 1.4))
    # Four dormers to the street.
    for a in (5.6, 1, -4, -8):
        p.append([[box(a - .8, a + .8, -5.7, -2.9)], 13.8, 16.6, .7, 'gabled', None, 1])
    # The small bays at the back.
    p.append(part(box(-5.1, -4.3, 5.7, 6.8), 0, 10.7))
    p.append(part(box(-2.9, 1, 5.7, 6.7), 0, 10.7))

    outline = s.ring([(-10.6, 5.7), (-2.9, 5.7), (-2.9, 6.7), (1, 6.7), (1, 5.7), (8.8, 5.7), (8.8, -6.1), (-6.3, -6.1), (-6.3, -6.5), (-10.6, -6.5)])
    # The street front: dormers in the roof, windows in pairs, the arched door in the middle.
    mark = ['.#..#..#.#.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 150, 'g': mark}
