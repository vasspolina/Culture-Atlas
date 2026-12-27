"""Musée Cernuschi, Paris: a banker's town house on the avenue Vélasquez, by the gate of the parc Monceau.

A tall stone block of three storeys under a deep cornice, with a columned porch and a balcony in the middle of its front.
Behind the front rooms the great hall rises above the cornice under a low glazed roof; lower ranges fill the plot behind.

Measured: the outline from OpenStreetMap (French cadastre); every height from IGN's open lidar surface model (LiDAR HD,
height above ground). Seen in photographs: the avenue front, and the corner with the park side (both Wikimedia Commons),
and the roofs from above on IGN's aerial photograph.
Estimated: the height and depth of the porch, read off the front photograph, and the depth of the cornice.

`along` runs from the avenue into the plot, to the south-south-east; `out` runs towards the park, to the west-south-west.
"""


def draw(h):
    s = h.site(157.4, 48.879629877, 2.312495429)
    part = h.part
    p = [
        # The house up to its cornice, the cornice, and the glazed attic that stands on it.
        part(s.box(-2.7, 24.2, -7.7, 12.0), 0, 16.9),
        part(s.box(-3.3, 24.6, -7.7, 12.6), 16.9, 17.9),
        part(s.box(-2.2, 10.5, -7.2, 11.4), 17.9, 19.0),
        # The great hall under its glass roof.
        part(s.box(10.5, 24.2, -7.2, 10.9), 17.9, 22.5, 1.2, 'gabled'),
        # The porch with its balcony.
        part(s.box(-4.2, -2.7, 0.9, 5.4), 0, 6.4),
        part(s.box(-4.2, -4.0, 0.9, 5.4), 6.4, 7.4),
        # The ranges behind.
        part(s.box(24.2, 30.6, -7.8, -1.0), 0, 16.7),
        part(s.ring([(30.6, -7.8), (43.3, -7.8), (44.2, 1.0), (30.6, 1.0)]), 0, 15.4),
        part(s.ring([(24.2, -1.0), (30.6, -1.0), (30.6, 1.0), (32.6, 1.0), (32.5, 10.3), (29.9, 10.7), (24.2, 12.0)]), 0, 14.3),
        part(s.box(32.5, 37.9, 4.5, 9.8), 0, 8.7),
    ]
    o = s.ring([(-2.6, -7.7), (-2.7, 0.9), (-4.2, 0.9), (-4.2, 5.4), (-2.7, 5.4), (-2.6, 12.0), (24.2, 12.0), (29.9, 10.7), (29.9, 10.3),
                (32.5, 10.3), (32.5, 9.7), (37.9, 9.8), (37.9, 4.5), (32.6, 4.4), (32.7, 1.1), (44.2, 1.0), (44.1, 0.0), (43.3, -7.8)])
    # Its mark: the cornice, three great windows, the balcony over the door.
    mark = ['..#######..',
            '###########',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#########.',
            '.##.....##.',
            '.##.#.#.##.',
            '.##.#.#.##.']
    # From the avenue, at the corner with the park.
    return {'o': [o], 'p': p, 'v': 137, 'g': mark}
