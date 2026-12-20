"""Jurkovic Villa (Jurkovicova vila), Jana Necase 2, Brno-Zabovresky: the house Dusan Jurkovic built for himself in
1906 (opened that August as an exhibition of his work, sold by him in 1919); restored for the Moravian Gallery by
TRANSAT architekti 2009 to 2010, open since 2011.

A compact two-storey house of roughly 17 by 16 m on a stone plinth, roofed in red tile as a cluster of steep gables
in the English cottage manner. The garden front, which faces north-west, is the one in every photograph: a stone
arcade of three arches (two more on its street side) carrying an open terrace, behind it a big gable with a fan of
timber in its peak, to its left a smaller gable with the projecting stair-hall porch in front of it, and at the
north-east end a hipped roof over a round first-floor oriel at the corner. Towards the street (south-west) stand two
gables: a narrow timber-framed one with tiled panels over the arcade, and a wider, low-eaved one over a bay window,
its four stepped windows lighting the stair. Behind them a hipped range runs across the north-east end.

Sources: the OpenStreetMap outline (way 51792548, from the Czech cadastre RUIAN), which matches the plan seen in the
CUZK orthophoto and is used as it is; Wikimedia Commons photographs of the garden front (2008 and 2011), the street
front with the gate (2005), the two street gables (2023), and the photographs of the garden and street fronts in
Der Architekt, 1907; Czech Wikipedia for the plan around a central stair hall. No heights are published: all are
estimated from the photographs against the arcade's arches (about 2 m wide) and the doors: arcade and terrace about
5.5 m, main eaves about 7 m, the big garden gable about 13 m, the other ridges 10.5 to 12 m, the low street gable
from eaves at about 4.5 m to 11 m. The positions of the gables and ridges inside the outline are read from the
photographs and the orthophoto, and are approximate.

along: from the west corner of the outline north-north-east along the garden front (bearing 28 degrees), 0 to 17 m.
out: from the garden front south-south-east into the house (bearing 118), 0 to 15.7 m; the street front is along 0.
"""


def draw(h):
    s = h.site(28.2, 49.2065899, 16.5759606)       # the west corner of the cadastral outline
    P = h.part
    outline = s.ring([(0, 0), (8.1, 0), (8.1, -0.33), (11.32, -0.32), (11.32, 2.05), (12.3, 2.04), (12.28, 1.76),
                      (15.59, 1.74), (15.58, 2.04), (16.97, 2.04), (16.97, 7.67), (16.53, 7.67), (16.51, 15.62),
                      (16.21, 15.63), (16.21, 16.83), (13.69, 16.81), (13.69, 15.69), (0, 15.67), (-0.25, 13.44),
                      (-0.8, 12.33), (-0.96, 10.32), (-0.12, 9.25)])
    parts = [
        # stone plinth and ground floor over the whole plan
        [[outline], 0, 4.2, 0, '', None, 0],
        # the arcade on the garden front, three arches, two more on the street side; an open terrace on top
        P(s.box(0, 8.1, 0, 4.6), 0, 5.6),
        # the south-west range under the narrow street gable, ridge along the garden front
        P(s.box(0, 11, 3, 8.6), 4.2, 12.0, 5.0, 'gabled'),
        # the big gable of the garden front, ridge running into the house
        P(s.box(2.6, 8.1, 2.4, 9.0), 4.2, 13.2, 5.8, 'gabled'),
        # the south-east range under the wide, low-eaved street gable
        P(s.box(-0.2, 10.6, 8.6, 15.67), 0, 11.0, 6.5, 'gabled'),
        # the hipped range across the north-east end
        P(s.box(10.6, 16.9, 2.04, 15.6), 4.2, 11.4, 4.4, 'hipped'),
        # the smaller gable over the stair hall
        P(s.box(8.1, 11.3, 1.0, 7.4), 4.2, 10.6, 3.6, 'gabled'),
        # the stair-hall porch projecting into the garden, its own little gable
        P(s.box(8.3, 11.2, -0.33, 3.4), 0, 8.2, 2.0, 'gabled'),
        # the round oriel at the north corner, first floor
        P(s.circle(15.9, 1.7, 1.05, 16), 4.0, 6.9),
        # the bay window under the wide street gable
        P(s.ring([(0, 9.25), (-0.96, 10.32), (-0.8, 12.33), (-0.25, 13.44), (0, 13.44)]), 0, 3.9),
        # chimneys either side of the big gable
        P(s.box(7.9, 8.7, 4.6, 5.4), 9.0, 13.6),
        P(s.box(1.6, 2.4, 5.4, 6.2), 9.0, 13.2),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 118,
        'g': [
            '.......#...',
            '......###..',
            '..#..#####.',
            '.###.#####.',
            '###########',
            '#.##.#.#.##',
            '###########',
            '#####.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
