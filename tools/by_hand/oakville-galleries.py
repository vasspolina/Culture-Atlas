"""Oakville Galleries in Gairloch Gardens, 1306 Lakeshore Road East, Oakville, Ontario: the Gairloch house, a Tudor
Revival residence built 1923-24 for Colonel W. G. MacKendrick (architect not recorded), later the home of James
Gairdner, who left the estate to the town for a park and gallery (1971-72).

Oakville Galleries is an organisation with two sites: this house in Gairloch Gardens and the gallery in the Centennial
Square library building downtown. The record's pin and address are the Gairloch house (the pin lies 2 m inside
OpenStreetMap's way 205861612, "Oakville Galleries in Gairloch Gardens"), so the house is drawn; the Centennial
Square site is not.

Sources: OpenStreetMap way 205861612 (outline, no heights), taken as the footprint; Canada's Historic Places register
(three storeys, stone and stucco, hip roof with a prominent cross gable, two large stone chimneys); Wikimedia Commons
"House at Gairloch Gardens" (the long garden front, a gable at one end, a one-storey wing in front) and "Gairloch
Gardens" (the gable end with chimney, seen up the garden steps). Published: three storeys, hip roof, cross gable, two
chimneys. Estimated: every height (eaves about 7 m over two full storeys, the third in the roof, ridge about 13.5 m),
where the cross gable stands, and the lower south-east wing and one-storey sunroom, read from the stepped outline.

Frame: h.site(133) at the pin: `along` runs south-east along the house's long axis, `out` runs south-west, towards
the garden front; metres.
"""


def draw(h):
    s = h.site(133)
    P = h.part
    o = s.ring([(-16.0, -6.0), (-10.9, -6.1), (-11.0, -8.4), (-5.3, -8.5), (-5.3, -6.1), (16.3, -6.3), (16.3, 1.4),
                (12.6, 1.4), (12.6, 3.2), (5.7, 3.3), (5.7, 6.1), (-15.9, 6.3)])
    p = [
        P(s.box(-16.0, 5.7, -6.1, 6.2), 0, 13.5, 6.5, 'hipped'),        # main block under the big hip roof
        P(s.box(-15.0, -7.5, 0.0, 6.3), 0, 13.0, 6.0, 'gabled'),        # cross gable on the garden front
        P(s.box(5.7, 12.6, -6.2, 3.3), 0, 11.5, 5.0, 'hipped'),         # lower south-east wing
        P(s.box(12.6, 16.3, -6.3, 1.4), 0, 4.0),                        # one-storey sunroom at the south-east end
        P(s.box(-11.0, -5.3, -8.5, -6.0), 0, 3.5),                      # entrance porch on the drive side
        P(s.box(-3.0, -1.4, -1.0, 0.8), 6.0, 15.5),                     # stone chimney, main block
        P(s.box(8.0, 9.6, -4.5, -2.7), 5.0, 13.5),                      # stone chimney, south-east wing
    ]
    g = [
        '....#......',
        '....#.#....',
        '...#####...',
        '..#.#..##..',
        '.#..#...##.',
        '#########.#',
        '#.#.#.#.###',
        '#########.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 43, 'g': g}
