"""The Mesdag Collection, Laan van Meerdervoort 7-F, The Hague: built in 1886-1887 for the picture collection of the painter Hendrik
Willem Mesdag, to the right of the house where Mesdag lived (Dutch monuments register, no. 477399).

A flat-roofed block of three storeys set back behind a front garden, with a slightly forward middle, a raised roof over that middle, a
many-sided bay on the garden behind and a lower strip at the east end with the way in.

The former house on the street, no. 9, and the link to it are left out: the buildings register draws them as one building with
the museum, the monuments register as the house next door.

Sources: a small photograph of the street front and one of the garden side (both cvent.com, from the museum's venue page), the national
aerial photograph (PDOK), the national height survey (AHN) and the buildings register (BAG). Measured: the plan and every roof height,
counted from the front garden, which lies 0.7 m above the street. Estimated from the photographs: how far the middle of the front stands out.

Frame: h.site(64.3, 52.085952, 4.297666): `along` runs east-north-east with the street, `out` south-south-east towards it. The record's pin
lay about 28 m east, on the next house.
"""


def draw(h):
    s = h.site(64.3, 52.085952, 4.297666)
    P, box = h.part, s.box

    def light(a0, a1):
        q = P(box(a0, a1, -8.6, -5.6), 12.6, 13.9, 1.2, 'skillion')
        q[5] = 334.3
        return q

    p = [
        # the block, its middle a little forward, the bay on the garden
        P(box(-.5, 16.4, -12.6, -3.5), 0, 12.6),
        P(box(4.1, 11.3, -3.5, -3.1), 0, 12.6),
        P(s.ring([(4.5, -12.6), (5.8, -14.6), (9.9, -14.7), (11.1, -12.6)]), 0, 12.6),
        # the raised roof over the middle and the two sloping rooflights
        P(s.ring([(5.4, -4.5), (5.4, -12.8), (6.2, -13.6), (9.4, -13.6), (10.1, -12.8), (10.1, -4.5)]), 12.6, 14.9),
        light(.5, 3.6),
        light(11.9, 14.6),
        # the lower east end, its splayed corner, the way in
        P(box(16.4, 19.4, -13.0, -3.6), 0, 12.0),
        P(s.ring([(15.5, -12.6), (15.5, -13.7), (16.3, -14.7), (17.9, -14.7), (19.4, -13.2), (19.4, -13.0), (16.4, -13.0), (16.4, -12.6)]), 0, 9.7),
        P(box(16.3, 18.6, -3.6, -1.8), 0, 4.4),
    ]
    o = [s.ring([(-.5, -12.6), (4.5, -12.6), (5.8, -14.6), (9.9, -14.7), (11.1, -12.6), (15.5, -12.6), (15.5, -13.7), (16.3, -14.7), (17.9, -14.7),
                 (19.4, -13.2), (19.4, -3.6), (18.6, -3.6), (18.6, -1.8), (16.3, -1.8), (16.3, -3.5), (11.3, -3.5), (11.3, -3.1), (4.1, -3.1), (4.1, -3.5),
                 (-.5, -3.5)])]
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 320, 'g': mark}
