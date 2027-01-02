"""Miyakonojo City Museum of Art: a tall white gallery block standing end-on to the street, a brick gallery block set back
beside it, and a deep brick porch along the front.

Plan: OpenStreetMap's outline, which fits the aerial picture of Japan's mapping agency; the blocks inside it are read from
that picture and from Esri's, which leans and so shows which roofs are high. No open height survey covers the city.
Heights are solved from two photographs together (allabout.co.jp across the street, bijutsutecho.com from nearer; 25 points against the
plan): white block 12.1 m, brick block 10.7 m, porch roof 4.0 to 5.7 m, each good to about half a metre. The porch floor
(1 m) is counted from its seven steps. Estimated: the low wings to the east (5.5 m), which reach nearly as high as the porch in
the photograph, and the roofs at the back (9.6 and 11.5 m), which no photograph shows from the ground.
`along` runs east (97.5 degrees), `out` runs south to the street.
"""


def draw(h):
    s = h.site(97.5, 31.719278, 131.063056)
    p = [
        h.part(s.box(-20.4, -10.5, -17.8, 16.2), 0, 12.1),
        # The brick block, and the stairs at its back.
        h.part(s.box(-10.5, 10.3, -12.3, 10.7), 0, 10.7),
        h.part(s.box(-10.5, 5, -17.5, -12.3), 0, 9.6),
        h.part(s.box(5, 11.5, -17.4, -12.3), 0, 11.5),
        # The low wings round it.
        h.part(s.ring([(10.3, -12.3), (11.5, -12.3), (11.5, -17.3), (25.3, -17), (25.2, -9.9), (21.5, -9.9), (21.1, 10.7), (10.3, 10.3)]), 0, 5.5),
        # The porch: floor, steps, posts, the room at its east end, and the roof.
        h.part(s.box(-10.5, 15.6, 10.3, 16), 0, 1),
        h.part(s.box(0, 10, 16, 16.5), 0, .75),
        h.part(s.box(0, 10, 16.5, 17), 0, .5),
        h.part(s.box(0, 10, 17, 17.5), 0, .25),
        h.part(s.box(9.8, 15.6, 10.3, 15.8), 1, 4),
        h.part(s.box(-10.7, 15.9, 10.3, 16.6), 4, 5.7),
    ]
    p += [h.part(s.box(a - .3, a + .3, 15.2, 15.8), 1, 4) for a in (-10.2, -5.1, 0, 5.1)]
    outer = [(-20.4, -17.8), (11.5, -17.4), (25.3, -17), (25.2, -9.9), (21.5, -9.9), (21.1, 10.7), (15.9, 10.7), (15.9, 16.6), (10, 16.6), (10, 17.5), (0, 17.5), (0, 16.6), (-10.5, 16.6), (-10.5, 16.2), (-20.4, 16.2)]
    mark = ['###.######.',
            '###.######.',
            '###.######.',
            '###........',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    return {'o': [s.ring(outer)], 'p': p, 'v': 345, 'g': mark}
