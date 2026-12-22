"""Greenland National Museum and Archives (Nunatta Katersugaasivia Allagaateqarfialu), Hans Egedesvej 8, Nuuk: the
museum has stood since 1978 in the old trading-company warehouses of Kolonihavnen, the colonial harbour, its main
house a warehouse of 1936, enlarged later. This file draws the one house the pin sits on, Hans Egedesvej 8.

It is a long warehouse of two storeys with white weatherboarding, under a grey gabled roof. The ridge runs
north-north-east to south-south-west, parallel to Hans Egedesvej on its east side, and the west slope carries a row of
small roof lights. Its twin, No. 10, stands to the west, and the larger dark-roofed range No. 12 stands to the south.
Neither is drawn here.

Sources: OpenStreetMap way 256787189 (addr:housenumber 8, which holds the museum's node 14068566886, Wikidata
Q3117388). Its outline is a rectangle of 21.5 by 11.2 m, and the Google aerial shows the same gabled roof, ridge and
size, a metre or two away, so the outline is kept. The Commons photograph "Greenland National Museum (25731327300)"
(August 2015) shows the entrance: two-storey white weatherboarded houses under grey gabled roofs, joined by a blue
entrance bay. No heights are published. From that photograph, scaled to two storeys, the estimates are eaves 6.3 m
and ridge 10.0 m.

Frame: h.site(27) at the pin, which lies inside the house: `along` runs with the ridge (27 degrees east of north),
`out` runs square to it towards the east-south-east, in metres. The pin is on the building.
"""


def draw(h):
    s = h.site(27)
    part = h.part
    p = []
    # The warehouse: two storeys under one gabled roof, its ridge running along.
    p.append(part(s.box(-8.7, 12.8, -4.3, 6.9), 0, 10.0, 3.7, 'gabled'))
    # Its mark: the gable end of the warehouse, two rows of windows under the steep roof.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the south-east, from Hans Egedesvej: the east side and the south gable.
    return {'o': [s.box(-8.7, 12.8, -4.3, 6.9)], 'p': p, 'v': 315, 'g': mark}
