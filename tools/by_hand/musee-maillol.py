"""Musée Maillol, Paris: the hôtel behind the Fontaine des Quatre-Saisons on the rue de Grenelle.

The curved stone front of the fountain (Edme Bouchardon, 1739-45), its columned middle standing forward, is the face the
place is known by. The gate at its right leads into the court; the museum's door is in the plain five-storey house beside
that gate, and its rooms run back along the court's west side and across the far end.

Measured: the outlines from OpenStreetMap (French cadastre); every height from IGN's open lidar surface model (LiDAR HD, height
above ground, half-metre cells). Seen in photographs: the fountain, and the house with the museum's name and the gate beside
it (Wikimedia Commons, the museum's site), and the whole from above on IGN's aerial photograph. The date is the museum's.
Estimated: the thickness of the curved wall and the height of the gate. The low glazed range on the east side of the court,
and the long wing at the back, are read from the plan as part of the same property; no source says which rooms they hold.

`along` runs down the rue de Grenelle to the east-south-east; `out` runs away from the street, to the south-south-west.
"""


def draw(h):
    s = h.site(119.5, 48.854778, 2.324889)
    part = h.part

    def roofed(ring, base, top, roof, shape, way):
        return [[ring], base, top, roof, shape, way, 0]

    p = [
        # The fountain: its middle under a pediment, the basin in front, the curved wings.
        roofed(s.box(16.1, 22.2, -1.7, 1.6), 0, 14.4, 1.5, 'gabled', 119.5),
        part(s.box(15.4, 22.8, 1.6, 4.3), 0, 13.9),
        part(s.box(17.2, 21.1, -2.6, -1.7), 0, 3.4),
        part(s.ring([(22.7, 2.0), (25.6, 2.0), (27.6, 1.6), (29.6, 0.8), (31.1, -0.3), (32.2, -1.9), (33.7, -1.8), (32.4, 0.6), (30.2, 2.6),
                     (27.2, 4.0), (22.7, 4.3)]), 0, 13.6),
        part(s.ring([(15.5, 1.7), (13.5, 1.6), (11.2, 1.1), (11.2, 3.9), (15.5, 4.2)]), 0, 13.6),
        part(s.ring([(11.2, 1.1), (8.6, -0.2), (8.2, 2.9), (11.2, 3.9)]), 5.6, 13.6),
        part(s.ring([(8.6, -0.2), (7.2, -1.4), (6.2, -3.1), (4.7, -3.2), (4.7, -0.4), (8.4, 2.2)]), 0, 13.6),
        # Behind it, the end of the court.
        part(s.box(11.2, 18.6, 4.2, 11.0), 0, 7.6),
        part(s.box(18.6, 24.0, 4.3, 9.4), 0, 14.2),
        part(s.box(18.6, 24.0, 9.4, 11.0), 0, 11.6),
        # The house with the museum's door, and the low links behind it.
        part(s.ring([(-2.0, -3.9), (4.7, -3.6), (4.7, 5.2), (-2.2, 5.2)]), 0, 19.6),
        part(s.box(-2.2, 4.7, 5.2, 9.4), 0, 5.7),
        part(s.box(-2.3, 4.6, 9.4, 12.6), 0, 7.4),
        part(s.box(4.7, 7.4, -0.4, 9.9), 0, 5.5),
        # The west side of the court.
        roofed(s.ring([(-2.3, 12.6), (4.6, 12.6), (4.4, 29.4), (-2.8, 29.4)]), 0, 13.7, 3.6, 'skillion', 119.5),
        part(s.ring([(-2.8, 29.4), (4.4, 29.4), (4.3, 33.4), (4.3, 36.5), (-0.6, 36.5), (-0.8, 35.2), (-2.9, 35.5)]), 0, 16.2),
        # The far end, with the taller corner to the east.
        part(s.ring([(4.3, 33.4), (17.6, 30.2), (17.6, 33.2), (4.3, 36.5)]), 0, 14.8),
        part(s.ring([(4.3, 36.5), (17.6, 33.2), (25.4, 34.9), (25.6, 39.8), (12.7, 42.5), (12.0, 40.0), (4.3, 41.0)]), 0, 15.8),
        part(s.ring([(17.6, 30.2), (18.2, 27.4), (23.7, 25.9), (23.5, 34.5), (17.6, 34.5)]), 0, 18.3),
        part(s.ring([(25.4, 34.9), (28.3, 34.8), (28.5, 39.2), (25.6, 39.8)]), 0, 6.8),
        # The wing at the back.
        roofed(s.ring([(-0.4, 36.5), (10.8, 34.0), (13.8, 47.1), (2.3, 49.0)]), 0, 16.7, 3.2, 'gabled', 76),
        roofed(s.ring([(2.3, 49.0), (13.8, 47.1), (15.5, 54.1), (4.5, 57.0)]), 0, 15.3, 2.7, 'gabled', 76),
        # The low range on the east side.
        part(s.ring([(17.9, 11.0), (24.0, 11.0), (23.7, 25.9), (18.2, 27.4)]), 0, 6.3),
    ]
    ring = s.ring([(-2.0, -3.9), (6.2, -3.1), (8.6, -0.2), (13.5, 1.6), (16.1, 1.6), (16.1, -1.7), (22.2, -1.7), (22.2, 2.0), (25.6, 2.0),
                   (29.6, 0.8), (32.2, -1.9), (33.7, -1.8), (32.4, 0.6), (30.2, 2.6), (27.2, 4.0), (24.1, 4.5), (23.6, 34.9), (28.3, 34.8),
                   (28.5, 39.2), (12.7, 42.5), (15.5, 54.1), (4.5, 57.0), (-0.8, 35.2), (-2.9, 35.5), (-2.3, 13.4)])
    # Its mark: the fountain, its columned middle between the two gates.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '####.#.####',
            '####.#.####',
            '#.##.#.##.#',
            '####.#.####',
            '###########',
            '#..#####..#',
            '#..#####..#',
            '#..#####..#']
    # From across the street, at the fountain.
    return {'o': [ring], 'p': p, 'v': 205, 'g': mark}
