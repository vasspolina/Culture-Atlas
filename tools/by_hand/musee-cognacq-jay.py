"""Musée Cognacq-Jay, Paris: the Hôtel de Donon in the Marais, a late sixteenth-century house between court and garden.

The main block stands across the middle under a high hipped slate roof, with narrow pavilions at its corners towards the
garden and towards the court. Two lower wings and the range on the rue Elzévir, with a pediment over the gate, close the
court. Médéric de Donon bought the land in 1575; the museum has been here since 1990 (dates: the museum's own).

Measured: the outline and the court from OpenStreetMap (French cadastre); the heights of the main block, wings and street
range from IGN's open lidar surface model (LiDAR HD, height above ground, half-metre cells). Seen in photographs: the garden
front, the court from both ends, the street front (Wikimedia Commons), and the whole from above on IGN's aerial photograph.
Estimated: the height of the two garden pavilions, which the lidar model misses (set by eye against the main cornice), the
slate caps of all four pavilions, and the size of the dormers.

`along` runs from the rue Elzévir to the garden, east-south-east; `out` runs to the right of that, south-south-west.
"""


def draw(h):
    s = h.site(120.3, 48.858194, 2.361389)
    part = h.part

    def roofed(ring, base, top, roof, shape, way):
        return [[ring], base, top, roof, shape, way, 0]

    p = [
        # The main block under its high roof.
        part(s.box(25.9, 34.5, -11.9, 4.4), 0, 19.0, 6.7, 'hipped'),
        # The pavilions towards the garden, and those towards the court.
        part(s.box(34.5, 39.5, -11.9, -9.4), 0, 14.9, 2.4, 'pyramidal'),
        part(s.box(34.5, 39.5, 2.2, 4.7), 0, 14.9, 2.4, 'pyramidal'),
        part(s.box(21.0, 25.9, -11.9, -9.2), 0, 14.2, 2.2, 'pyramidal'),
        part(s.box(21.0, 25.9, 1.7, 4.4), 0, 14.2, 2.2, 'pyramidal'),
        # The dormers: one double, under a pediment, on the court; two on the garden.
        roofed(s.box(25.9, 28.4, -6.2, -0.8), 12.0, 16.0, 1.2, 'gabled', 210.3),
        roofed(s.box(32.2, 34.5, -6.4, -4.4), 12.0, 16.3, 0.9, 'gabled', 210.3),
        roofed(s.box(32.2, 34.5, -2.6, -0.6), 12.0, 16.3, 0.9, 'gabled', 210.3),
        # The wings of the court, their roofs falling inwards.
        roofed(s.box(8.8, 21.0, -11.9, -8.6), 0, 11.0, 2.5, 'skillion', 210.3),
        roofed(s.box(8.8, 21.0, 2.1, 4.3), 0, 11.0, 2.5, 'skillion', 30.3),
        # The range on the street, and the pediment over the gate.
        roofed(s.ring([(4.8, -11.9), (9.5, -11.9), (9.5, 4.2), (2.4, 4.2)]), 0, 12.3, 3.4, 'gabled', 120.3),
        roofed(s.ring([(4.1, -6.6), (6.4, -6.6), (6.4, -1.4), (3.2, -1.4)]), 0, 11.4, 1.6, 'gabled', 30.3),
    ]
    ring = s.ring([(2.4, 4.2), (3.6, -4.1), (4.8, -11.9), (39.5, -11.9), (39.5, -9.4), (34.5, -9.4), (34.5, 2.2), (39.5, 2.2), (39.5, 4.7),
                   (27.1, 4.4)])
    # Its mark: the garden front, the high roof between two capped pavilions.
    mark = ['...#...#...',
            '...#####...',
            '.#.#####.#.',
            '###.#.#.###',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the garden.
    return {'o': [ring], 'p': p, 'v': 300, 'g': mark}
