"""Musée Bourdelle, Paris: the sculptor's studios round two gardens, with the brick halls added to them.

The tall brick hall of the plaster casts (Henri Gautruche, 1961) ends in a many-sided apse. Beside it a gallery of brick
arches carries a covered terrace (Gautruche, 1951 and 1954) over the garden on the street, closed at a right angle by the
entrance wing (Dominique Fenzy, late 1960s). Behind lie the inner garden, its row of studios, and the concrete wing by
Christian de Portzamparc (1992). Names and dates are the museum's own.

Measured: the outlines from OpenStreetMap (French cadastre), corrected to the roof edges; every height from IGN's open lidar
surface model (LiDAR HD, height above ground, half-metre cells). Which buildings are the museum's: its own floor plan.
Seen in photographs: the street garden with the arcade and terrace, the corner with the hall, the entrance (the museum's
site), and the whole from above on IGN's aerial photograph. The Portzamparc wing was seen from above only.
Estimated: the depth of the open terrace; the small steps of the roofs behind the street wall are simplified.

`along` runs up the rue Antoine Bourdelle to the east-north-east; `out` runs towards the street, to the south-south-east.
"""


def draw(h):
    s = h.site(74, 48.843056, 2.318333)
    part = h.part

    def slope(ring, base, top, roof, down):
        return [[ring], base, top, roof, 'skillion', down, 0]

    hall = [(13.1, 2.8), (13.2, -14.0), (-23.5, -15.0), (-29.7, -11.6), (-30.0, -2.0), (-23.5, 1.7)]
    p = [
        # The hall of the plaster casts.
        part(s.ring(hall), 0, 17.4, 3.5, 'hipped'),
        # The reception and rooms between the hall and the street.
        part(s.ring([(5, 2.4), (5, 14.7), (1.7, 14.6), (-16.7, 4.6), (-16.5, 1.9)]), 0, 7.6),
        part(s.box(5, 13.1, 2.7, 11), 0, 5.4),
        part(s.box(5, 13.1, 11, 14.8), 0, 7.6),
        # The entrance wing, at a right angle.
        part(s.box(13.1, 17.3, -2, 14.9), 0, 5.3),
        # The arcade, the open terrace over it under the long roof, and the studios behind.
        slope(s.box(13.2, 43.2, -16.0, -12.5), 0, 12.2, 1.2, 344),
        slope(s.box(13.2, 43.2, -12.5, -7.0), 0, 12.2, 2.8, 164),
        part(s.box(13.2, 43.2, -7.0, -2.2), 0, 5.3),
        slope(s.box(13.2, 43.2, -7.0, -1.6), 8.1, 9.4, 1.0, 164),
        # The low range on the far side of the garden, and the studio at its corner.
        part(s.box(36.3, 42.9, -2.2, 9.0), 0, 4.1),
        part(s.box(36.0, 42.5, 9.0, 15.3), 0, 7.9),
        # Round the inner garden.
        part(s.box(13.2, 18.6, -25.0, -16.0), 0, 8.6),
        part(s.box(41.0, 43.5, -25.0, -16.0), 0, 3.3),
        slope(s.box(13.3, 43.6, -31.5, -24.6), 0, 7.4, 2.2, 164),
        part(s.ring([(13.3, -31.5), (13.4, -37.5), (32.9, -35.9), (43.8, -34.7), (43.6, -31.5)]), 0, 4.5),
        # The Portzamparc wing.
        part(s.ring([(32.5, -53.5), (35.5, -53.8), (35.6, -35.6), (32.9, -35.7)]), 0, 5.8),
        part(s.ring([(35.5, -53.8), (39.4, -54.3), (39.4, -35.1), (35.6, -35.6)]), 0, 8.5),
        part(s.ring([(39.4, -45.0), (54.0, -45.0), (54.0, -33.7), (39.4, -35.1)]), 0, 8.0),
        part(s.ring([(39.4, -54.3), (58.3, -56.5), (59.0, -50.8), (56.8, -50.4), (56.8, -45.0), (39.4, -45.0)]), 0, 12.4),
        part(s.ring([(54.0, -45.0), (57.2, -46.2), (63.6, -47.1), (63.4, -48.4), (66.9, -50.4), (69.1, -36.5), (54.0, -37.8)]), 0, 12.2),
        part(s.ring([(54.0, -37.8), (69.1, -36.5), (69.1, -32.3), (54.0, -33.7)]), 0, 7.8),
    ]
    museum = s.ring([(-30.0, -2.0), (-29.7, -11.6), (-23.5, -15.0), (13.2, -14.0), (13.4, -37.5), (32.9, -35.7), (32.4, -53.5),
                     (58.3, -56.5), (59.0, -50.8), (63.6, -47.1), (66.9, -50.4), (69.1, -32.3), (43.8, -34.7), (43.3, -11.3),
                     (42.5, 15.4), (36.0, 15.3), (36.3, -2.2), (17.3, -2.2), (17.3, 14.9), (1.7, 14.6), (-16.7, 4.6), (-16.5, 1.9)])
    # Its mark: the tall hall and the brick arches under the terrace roof.
    mark = ['####.......',
            '####.......',
            '####.......',
            '###########',
            '####.#.#.#.',
            '####.#.#.#.',
            '###########',
            '###########',
            '##...#...##',
            '##...#...##',
            '##...#...##']
    # From the street, over the garden to the arcade.
    return {'o': [museum], 'p': p, 'v': 330, 'g': mark}
