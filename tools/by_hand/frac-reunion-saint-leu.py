"""FRAC Réunion: the Maison Bédier, Stella, Piton Saint-Leu (1869, as a listing on the FRACs' site gives it).

Measured: the plan, from OpenStreetMap and the IGN orthophoto (roof 12.6 by 14.6 m, the walls set in under its eaves);
the eaves at 7 m, from IGN's building database.
Seen: Flickr, "Piton-Saint-Leu : la maison Bédier" (2019, the west front square on) and the FRACs' network page (the
north-west corner): two storeys, a steep hipped roof with a short ridge, a glazed porch in the middle of the front.
Estimated, from the front photograph: the ridge at 10.4 m, the porch 6.5 m wide and 4.1 m high; the height of the low red
roof behind, 3.6 m, seen only from above. The outbuildings in the garden are left out.
`along` runs north along the front, `out` east, away from the garden.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def slope(ring, base, top, roof, bearing):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = bearing
        return q

    p = [part(s.box(-6.5, 6.6, -5.3, 5.9), 0, 6.8),                         # the house
         part(s.box(-7.3, 7.35, -6.05, 6.6), 6.8, 7.05),                    # its eaves
         part(s.box(-7.3, 7.35, -6.05, 6.6), 7.05, 10.4, 3.35, 'hipped'),
         part(s.box(-3.2, 3.3, -7.7, -5.3), 0, 3.6),                        # the glazed porch
         slope(s.box(-3.5, 3.6, -8.0, -5.3), 3.6, 4.1, 0.4, 270),
         part(s.box(-6.4, 7.2, 5.9, 10.8), 0, 2.7),                         # the low range behind, under the red roof
         slope(s.box(-6.8, 7.4, 5.9, 11.0), 2.7, 3.6, 0.8, 90),
         part(s.box(5.0, 9.6, 10.8, 13.1), 0, 2.8)]
    outline = [(-6.5, -5.3), (-3.2, -5.3), (-3.2, -7.7), (3.3, -7.7), (3.3, -5.3), (6.6, -5.3), (6.6, 5.9), (7.2, 5.9),
               (7.2, 10.8), (9.6, 10.8), (9.6, 13.1), (5.0, 13.1), (5.0, 10.8), (-6.4, 10.8), (-6.4, 5.9), (-6.5, 5.9)]
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.###.#.###.']
    return {'o': [s.ring(outline)], 'p': p, 'v': 90, 'g': mark}
