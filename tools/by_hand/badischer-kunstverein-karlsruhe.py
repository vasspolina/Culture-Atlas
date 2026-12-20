"""Badischer Kunstverein, Waldstrasse 3, Karlsruhe (Friedrich Ratzel, after an open competition; opened 1900;
remodelled 1964, restored 2002-03).

The record's pin (49.008696, 8.395544) lies about 400 m south-west, on Waldstrasse 63; the building is OpenStreetMap way
91367125 ("Badischer Kunstverein", Waldstrasse 3), whose outline is kept here as the ground it covers. Sources: the
German Wikipedia article (three exhibition floors, a top-lit Lichthof, skylights renewed in 2003), the Wikimedia
Commons photographs "Karlsruhe-Kunstverein-Waldstr3.jpg" and "Waldstrasse 1 - 3 - Badischer Kunstverein - Karlsruhe
20220831 175744.jpg" (the street front: red sandstone, a tall ground floor, two upper floors, a slate mansard roof and
a wide pedimented gable over the middle bays) and an Esri aerial view (a slate front house on the street, a long
ribbed glass lantern over the rear hall). Plan dimensions are OpenStreetMap's (frontage 17.6 m, lot about 40 m deep);
every height is estimated from the photographs: cornice about 15 m, roof 20 m, gable top 23.5 m, rear halls 11-12 m.

`along` runs north-east down the Waldstrasse front from its western corner (along = 0) to the corner by the neighbour
at along = 17.6; `out` runs square to it, away from the street (south-east) into the block.
"""

OUTLINE = [[8.3995888, 49.011115], [8.3997706, 49.0112198], [8.3998904, 49.0111381], [8.3999896, 49.0110708],
           [8.4001245, 49.0109947], [8.4001484, 49.0109813], [8.3999651, 49.0108525], [8.3996878, 49.0110416],
           [8.3995888, 49.011115]]


def draw(h):
    s = h.site(49, 49.011115, 8.3995888)
    part = h.part
    p = []
    # The front house on Waldstrasse: three storeys of red sandstone to the cornice, under a slate mansard roof.
    p.append(part(s.ring([(0, 0), (17.6, 0), (17.9, 13), (0.1, 13)]), 0, 20.0, 5.0, 'mansard'))
    # The pedimented gable over the middle bays, its two arched attic windows facing the street.
    p.append(part(s.box(4.8, 12.8, -0.3, 8.6), 14.5, 23.5, 3.5, 'gabled'))
    # Behind it, the Lichthof wing, and the rear exhibition hall that widens to the back of the lot.
    p.append(part(s.ring([(0.1, 13), (17.9, 13), (18.5, 24), (0.5, 24)]), 0, 11.0))
    p.append(part(s.ring([(0.5, 24), (18.5, 24), (18.9, 22.9), (20.7, 35.8), (21.0, 38.0), (1.6, 40.1)]), 0, 12.0))
    # Glass roofs: a low lantern over the Lichthof and the long ribbed lantern over the rear hall.
    p.append(part(s.box(5, 13, 15, 22), 11.0, 12.8, 1.8, 'gabled'))
    p.append(part(s.box(4, 19, 28, 35), 12.0, 14.5, 2.5, 'gabled'))
    # Its mark: the street front, the pedimented gable rising over the mansard and the arched ground floor.
    mark = ['....#......',
            '...###.....',
            '..#####....',
            '.#######...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#.#.#.##',
            '#..#.#.#.##']
    # The camera looks south-east across Waldstrasse at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 139, 'g': mark}
