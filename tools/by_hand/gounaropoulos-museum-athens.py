"""Gounaropoulos Museum, Zografou, Athens: the painter's house and studio, a museum since 1979, and the Art and Culture
Centre the municipality built beside it in 1994, with a paved court between them.

The old house is a plain two-storey block under a flat roof, set back behind a front yard. The centre, to the south,
comes forward to the street: a raised gallery over a half basement, and an upper floor set back behind a roof terrace.

Measured: the plan from the floor plan in the museum's own virtual tour (gounaropoulos.gr), scaled and placed on the
Greek cadastre's orthophoto, where both flat roofs, the court and the front wall can be read. OpenStreetMap's outline
(way 320782652) lies partly over the block of flats behind and is not used. Heights are read from the street photographs
on the municipality's and onpodium.gr's pages against the gate and the steps: house 8.0 m, gallery front 5.3 m, its
upper floor 8.2 m, all above the street; good to about half a metre.

`along` runs down the street to the south-south-west (bearing 197.7); `out` runs west, towards the street.
"""


def draw(h):
    s = h.site(197.7, 37.97494, 23.76175)
    part, box = h.part, s.box
    p = [
        # The painter's house.
        part(box(-11.6, -.4, 3, 9.3), 0, 8),
        # The glazed canopy over its door side, on two posts.
        part(box(-.4, 1, 3.2, 9), 7, 7.2),
        part(box(.8, 1, 3.8, 4), 1.2, 7),
        part(box(.8, 1, 8.4, 8.6), 1.2, 7),
        # The front yard, the court and the steps up from the street.
        part(box(-11.6, 5.9, 9.3, 14.2), 0, .6),
        part(box(5.9, 7.1, 10.1, 14.2), 0, .6),
        part(box(-.4, 5.9, 3, 10.2), 0, 1.2),
        part(box(1.2, 5.9, 10.2, 10.9), 0, .9),
        part(box(1.4, 7.1, 14.2, 14.7), 0, .4),
        part(box(1.8, 7.1, 14.7, 15.2), 0, .2),
        # The Art and Culture Centre: gallery to the street line, upper floor set back behind the terrace.
        part(box(7.1, 15.7, 10, 14.2), 0, 5.3),
        part(box(5.9, 15.7, -2.4, 10.1), 0, 8.2),
    ]
    outline = s.ring([(-11.6, 3), (-.4, 3), (5.9, 3), (5.9, -2.4), (15.7, -2.4), (15.7, 14.2), (7.1, 14.2), (7.1, 15.2),
                      (1.4, 15.2), (1.4, 14.2), (-11.6, 14.2)])
    # The house to the left, the court, the stepped centre to the right.
    mark = ['####....###',
            '#..#....#.#',
            '#..#....#.#',
            '####...####',
            '#..#...#..#',
            '#..#...#..#',
            '####...####',
            '#..#####..#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 125, 'g': mark}
