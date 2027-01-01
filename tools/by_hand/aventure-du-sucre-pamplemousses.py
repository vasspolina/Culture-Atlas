"""L'Aventure du Sucre, Pamplemousses: the Beau Plan sugar factory (worked until 1999, a museum since 2002), two long
iron-roofed sheds side by side with the round brick chimney standing between them and the low entrance buildings.

Plan: OpenStreetMap's outline (way 170362036, "L'Aventure du Sucre"), about 62 by 98 m, which the Esri aerial matches;
the sheds, the chimney's foot and the low blocks are read from the aerial.
Photographs: Alamy pictures captioned as the museum in the former Beau Plan factory, and the museum's own site (the
chimney over the cream entrance building, the sheds behind, the halls inside).
No height is published. Read from the photographs: the sheds about 8 m to the eaves and 12 m to the ridge, against the
people and the two gallery levels inside; the entrance buildings one tall storey, about 4.5 m. The chimney is taken as
25 m: a little over twice the sheds' ridge in the photographs, and its lean in the aerial agrees.
Estimated: the east shed a little lower than the west one, the chimney's taper (4.4 m to 2.8 m across).
Left out: the machines standing in the garden (the brick boiler with its duct, the wheels), the small dome by the chimney.
The frame stands 50 m north of the pin, at the sheds' middle: `along` runs east (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, -20.09768, 57.574163)
    p = [
        h.part(s.box(-36.3, -2, -47.5, 49.3), 0, 12, 4, 'gabled'),     # the west shed
        h.part(s.box(-2, 25.2, -48, 7), 0, 10.5, 3.5, 'gabled'),       # the east shed
        h.part(s.ring([(-2, 7), (25.4, 7), (25.8, 19.5), (28, 19.5), (28, 31.5), (-2, 31.5)]), 0, 4),   # flat roofs round the chimney
        h.part(s.box(-1.9, 18.6, 31.5, 41.6), 0, 5),                   # the entrance building
        h.part(s.ring([(25.8, 19.5), (35.3, 19.5), (35.5, 30.3), (39.9, 30.3), (40, 38.8), (32.7, 38.9),
                       (32.8, 42.1), (23.7, 42.2), (23.6, 31.5), (25.8, 31.5)]), 0, 4.5),          # the east annexe
    ]
    for k in range(5):                                                  # the brick chimney, tapering
        p.append(h.part(s.circle(2.5, 18.5, 2.2 - 0.2 * k, 16), 5 * k, 5 * k + 5))
    o = [(-36.5, -47.3), (-35.2, 49.5), (-1.8, 49.0), (-1.9, 41.7), (18.7, 41.5), (18.5, 31.6), (23.6, 31.5),
         (23.7, 42.2), (32.8, 42.1), (32.7, 38.9), (40.0, 38.8), (39.9, 30.3), (35.5, 30.3), (35.3, 19.5), (25.8, 19.6),
         (24.9, -48.2)]
    # The chimney over the long sheds.
    mark = ['....##.....',
            '....##.....',
            '....##.....',
            '....##.....',
            '....##.....',
            '..#.##..#..',
            '.######.###',
            '###########',
            '###########',
            '#.#.###.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 330, 'g': mark}
