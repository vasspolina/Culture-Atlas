"""Museum Sammlung Prinzhorn, Heidelberg: the former lecture hall of the medical clinic, finished in 1891 to designs by Josef
Durm, a museum since 13 September 2001 (Heidelberg University).

A square hall with a tiled hip roof and a glass lantern stands above a low range that wraps its two sides and its back, under
lean-to tiled roofs. The hall's three-windowed front steps forward to Vossstrasse. At the back a low glazed link, the foyer,
joins it to the clinic's administration building, which is not the museum and is not drawn.

Measured: outline (OpenStreetMap), eaves and roof lines (Baden-Wuerttemberg's open 1 m lidar): low eaves 5.9 m, hall eaves
9.3, lantern 13.0, link 3.1 to 4.7. Seen in photographs: the front, both sides and the roof from above.
Estimated: the slope of the lantern's glass. Left out: the outside stairs, fence, banner and window frames.

`along` runs east-north-east with the front (bearing 74.5), `out` runs south-south-east to the street.
"""


def draw(h):
    B = 74.5
    s = h.site(B, 49.40977, 8.688748)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, low, top, fall):
        q = part(r(pts), low, top, top - low, 'skillion')
        q[5] = round(fall % 360, 1)
        return q

    A, L, R = B, B + 180, B            # falls toward +along, -along
    F, K = B + 90, B - 90              # toward the street, toward the back
    a0, a1, h0, h1 = -9.4, 12.5, -4.85, 7.95
    p = [part(r([(a0, -13.1), (-3.9, -13.1), (-3.9, -11.4), (7.1, -11.4), (7.1, -13.1), (a1, -13.1), (a1, 5), (a0, 5)]), 0, 5.9),   # the low range
         lean([(a0, -13.1), (h0, -6.3), (h0, 1.5), (a0, 5)], 5.9, 7.5, L),
         lean([(a0, 5), (h0, 1.5), (h0, 5)], 5.9, 7.5, F),
         lean([(a1, -13.1), (h1, -6.3), (h1, 1.5), (a1, 5)], 5.9, 7.5, R),
         lean([(a1, 5), (h1, 1.5), (h1, 5)], 5.9, 7.5, F),
         lean([(-7.7, -11.4), (10.8, -11.4), (h1, -6.3), (h0, -6.3)], 6.3, 7.5, K),
         part(b(-4.6, 7.7, -6.3, 6.1), 0, 9.3),                                       # the lecture hall
         lean([(h0, -6.4), (-1.55, -3.1), (-1.55, 3.1), (h0, 6.4)], 9.3, 11.2, L),
         lean([(h1, -6.4), (4.65, -3.1), (4.65, 3.1), (h1, 6.4)], 9.3, 11.2, R),
         lean([(h0, 6.4), (-1.55, 3.1), (4.65, 3.1), (h1, 6.4)], 9.3, 11.2, F),
         lean([(h0, -6.4), (-1.55, -3.1), (4.65, -3.1), (h1, -6.4)], 9.3, 11.2, K),
         part(b(-1.55, 4.65, -3.1, 3.1), 9.3, 13.0, 1.8, 'mansard'),                  # its glass lantern
         part(b(-3.9, 7.1, -19.9, -11.4), 0, 3.1),                                    # the glazed link
         part(b(-0.9, 4.3, -19.9, -11.4), 3.1, 4.7, 1.6, 'gabled')]
    o = [r([(a0, -13.1), (-3.9, -13.1), (-3.9, -19.9), (7.1, -19.9), (7.1, -13.1), (a1, -13.1), (a1, 5), (7.7, 5), (7.7, 6.1), (-4.6, 6.1),
            (-4.6, 5), (a0, 5)])]
    # Its mark: the hall under its lantern, with its three windows, and the low range at both sides.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    # From Vossstrasse, a little from the east, as the building is best known.
    return {'o': o, 'p': p, 'v': 315, 'g': mark}
