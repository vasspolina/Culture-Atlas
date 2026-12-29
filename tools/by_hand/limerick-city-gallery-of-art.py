"""Limerick City Gallery of Art, Carnegie Building, Pery Square, Limerick.

The Carnegie free library and museum by George Patrick Sheridan (foundation stone 1903, opened 1906), a gallery since
1985. John A. O'Reilly's additions came in two phases (archiweb.cz: 2002 and 2011): the stone gallery with three
north-lights on the south, then the glazed cafe and foyer wedges along the park and the closed store behind.

Sources: OpenStreetMap ways 112894614, 316188491 and 316188492 (outlines, no heights); the Esri aerial turned into this
frame, for the roofs; photographs of every side from the National Inventory of Architectural Heritage (buildingsofireland.ie,
no. 21517284), archiweb.cz and archiseek.com. Measured: the plan. Estimated, by scaling the photographs from the mapped
widths: library eaves 7.7 m, ridges 10.5 m, lantern 13.9 m, the old house 7.6 m to its eaves, south gallery 5.2 m with
its rooflights to 7 m, single-storey rooms 4 m to the eaves, store 5 m, glazed wedges 3.2 to 4.4 m.

`along` runs north-north-east with the Pery Square front (bearing 32); `out` runs away from the street, into the park.
"""


def draw(h):
    s = h.site(32, 52.658885, -8.628464)
    part, box = h.part, s.box

    def slope(ring, base, top, roof, bearing):
        return [[ring], base, top, roof, 'skillion', bearing, 0]

    p = [
        # The library: north wing, street range and south range about a court that is now a top-lit gallery.
        part(box(3.7, 12.7, -9.0, 9.7), 0, 10.6, 2.9, 'hipped'),
        part(box(-8.5, 12.4, -8.7, -0.7), 0, 10.4, 2.7, 'hipped'),
        part(box(-8.5, -0.8, -8.6, 8.8), 0, 10.3, 2.6, 'hipped'),
        part(box(-0.8, 3.7, -0.7, 8.8), 0, 7.7),
        part(box(-0.4, 3.5, -0.5, 6.2), 7.7, 9.0, 1.3, 'gabled'),
        # The copper lantern on the north wing.
        part(s.circle(8.2, 0.4, 1.2, 8), 9.9, 11.3),
        part(s.circle(8.2, 0.4, 0.8, 8), 11.3, 12.7),
        part(s.circle(8.2, 0.4, 1.1, 16), 12.7, 13.9, 1.1, 'dome'),
        # The old house on the south-east corner, two ranges about a small yard.
        part(box(-17.3, -13.0, 2.0, 10.4), 0, 9.6, 2.0, 'gabled'),
        part(box(-17.6, -8.5, 10.0, 15.0), 0, 10.2, 2.6, 'gabled'),
        # The south gallery with three north-lights, each a steep pane and a long fall to the south.
        part(box(-19.8, -8.5, -8.6, 2.0), 0, 5.2),
        slope(box(-19.4, -16.1, -8.2, -0.4), 5.2, 7.0, 1.8, 212),
        slope(box(-16.1, -12.8, -8.2, -0.4), 5.2, 7.0, 1.8, 212),
        slope(box(-12.8, -9.5, -8.2, -0.4), 5.2, 7.0, 1.8, 212),
        # The single-storey stone rooms on the park, with a glazed ridge.
        part(box(-8.5, 9.4, 9.7, 16.4), 0, 6.0, 2.0, 'hipped'),
        part(box(-4.4, 3.2, 12.5, 20.7), 0, 5.8, 1.8, 'hipped'),
        part(box(-5.0, 5.4, 11.0, 14.2), 5.0, 7.0, 1.2, 'hipped'),
        # The store.
        part(s.ring([(-21.6, 15.7), (-9.6, 15.4), (-9.6, 27.1), (-21.4, 27.3)]), 0, 5.0),
        # The glazed foyer on the south-east and the cafe on the north, falling away from the library.
        slope(s.ring([(-9.6, 15.0), (-4.4, 16.4), (-4.4, 20.7), (3.2, 20.7), (-7.0, 30.2), (-9.6, 27.3)]), 0, 4.4, 1.2, 122),
        slope(s.ring([(12.7, -8.0), (29.9, -7.7), (30.4, -6.1), (9.4, 15.7), (9.4, 9.7), (12.7, 9.7)]), 0, 4.4, 1.2, 32),
    ]
    mark = ['..#........',
            '.###.......',
            '..#........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#####.#####']
    outline = [(12.7, -8.7), (29.9, -7.7), (30.4, -6.1), (9.4, 15.7), (-7.0, 30.2), (-9.6, 27.3), (-21.4, 27.3),
               (-21.6, 15.7), (-17.6, 15.0), (-17.3, 2.0), (-19.8, 2.0), (-19.8, -8.6)]
    return {'o': [s.ring(outline)], 'p': p, 'v': 145, 'g': mark}
