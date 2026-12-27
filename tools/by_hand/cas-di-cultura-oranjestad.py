"""Cas di Cultura, the theatre and cultural centre at Vondellaan 2, Oranjestad. To the street it shows a long box of painted
murals carried over a recessed glass foyer, held at the east by a plain tower with the name; the hall and stage lie
behind, with lower wings on both sides.

Sources: OpenStreetMap way 38483286 (outline); Esri aerial view (the roofs within the outline); one Flickr photograph of the street
front, square on.

From the map: the plan. Estimated from the photograph, against the tower's door and its mapped width: the tower 9.8 m, the box
from 4 to 8 m, the wings 5.2 m, the band above the hall 10.2 m where it shows over the front. The stage house is known only
from the aerial view, where its shadow is long: 10.5 m is a guess, and so are the heights of the workshops at the back. The
renovation under way is not drawn.

Frame: h.site(115.8) at the point below: `along` runs east-south-east with the front, `out` runs to the street, in metres.
"""


def draw(h):
    s = h.site(115.8, 12.50956, -70.02702)
    part = h.part
    p = [
        # the front: foyer set back, the mural box over it, the terrace, the tower
        part(s.box(-20.9, 2.7, -4.6, 11), 0, 4.0),
        part(s.box(-20.9, 2.7, -4.6, 12.6), 4.0, 7.7),
        part(s.box(-21.6, 2.7, 12.6, 13.6), 3.9, 8.0),
        part(s.box(-21.6, 2.7, 11, 14.2), 0, .5),
        part(s.box(2.7, 9.6, -2.3, 14.5), 0, 9.8),
        part(s.box(-9.6, -9.2, 12.9, 13.3), .5, 3.9),
        # the wings
        part(s.box(-33.2, -20.9, -5.3, 7.9), 0, 5.2),
        part(s.box(-27, -20.9, 7.9, 11.6), 0, 5.2),
        part(s.box(9.6, 19.4, -12.7, 5.1), 0, 5.4),
        part(s.box(9.6, 19.4, 4.6, 5.1), 5.4, 5.9),
        # the hall, widening to the back of the house, between its two raised bands
        part(s.ring([(-18.9, -2.1), (-14.3, -17.5), (5.7, -18.9), (2.4, -17.8), (7.5, -2.3)]), 0, 8.4),
        part(s.ring([(-16.4, -4.6), (-14.9, -13.6), (4.2, -13.6), (6.6, -4.6)]), 8.4, 9.6),
        part(s.ring([(-16.4, -4.4), (-16.2, -5.6), (6.4, -5.6), (6.7, -4.4)]), 8.4, 10.2),
        part(s.ring([(-15.1, -12.6), (-14.9, -13.8), (4.2, -13.8), (4.5, -12.6)]), 8.4, 10.2),
        # the stage, and what stands round it
        part(s.box(-17.5, 5.6, -34, -17.5), 0, 10.5),
        part(s.box(-17.7, 5.5, -37.3, -34), 0, 4.5),
        part(s.box(-36, -17.5, -31.2, -20.6), 0, 4.5),
        part(s.box(-31.9, -28.8, -24.1, -20.6), 0, 4.5),
        part(s.box(5.6, 28.6, -35.4, -21), 0, 5.6),
        [[s.box(5.6, 28.6, -35.4, -21)], 5.6, 6.8, 1.2, 'gabled', None, 0],
    ]
    o = [s.ring([(-14.3, -17.5), (-17.4, -20.6), (-36, -20.6), (-36, -31.2), (-17.7, -31.3), (-17.7, -37.3), (5.5, -37.3), (5.5, -35.4),
                 (28.6, -35.4), (28.6, -21), (5.7, -20.8), (2.4, -17.8), (7.5, -2.3), (9.6, -2.3), (10.1, -12.7), (19.4, -12.7),
                 (19.4, 5.1), (9.6, 5.1), (9.6, 14.5), (2.7, 14.5), (2.7, 13.6), (-21.6, 13.6), (-20.9, 11.6), (-27, 11.6),
                 (-27, 7.9), (-33.2, 7.9), (-33.2, -5.3), (-20.9, -5.3), (-18.9, -2.1)])]
    # Its mark: the mural box over the dark foyer, the tower with the name.
    mark = ['........###',
            '###########',
            '#.#.#.#.#.#',
            '##.#.#.####',
            '#.#.#.#.#.#',
            '###########',
            '........###',
            '.######.###',
            '.######.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
