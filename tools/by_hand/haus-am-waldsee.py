"""Haus am Waldsee, Argentinische Allee 30, Berlin-Zehlendorf.

A villa by Max Werner, built 1922-23 for the manufacturer Hermann Knobloch, an exhibition house since January 1946.
It stands between Argentinische Allee (south-east, the entrance front) and the Waldsee (north-west, the garden front,
which falls to the lake). Two storeys under a steep slate roof: a hipped main block with three dormers on the garden
side, crossed on the street side by a steep gabled front with the entrance porch; a round bay with a balcony on it left
of the gable; a low hipped wing at the south-west end; at the north-east end a two-storey half-timbered link and a
one-and-a-half-storey pavilion under a mansard roof with arched windows (the café), standing forward of the gable.

Sources: the OpenStreetMap outline (way 31283095, name, architect and date tagged), which matches the photographs and is
kept as it is, and four Wikimedia Commons photographs: "Haus am Waldsee,Berlin.JPG" and the 2019 street front by Bernd
Borchardt (entrance side, from the south-east), "Haus am Waldsee, Berlin-Zehlendorf (1).jpg" (garden front, from the
north-west) and one more of the street front. No heights are published: every height is estimated from the photographs
against the storeys (eaves about 8.5 m, gable and main ridge about 15 m, mansard pavilion about 10 m). The plan
positions come from the mapped outline.

Frame: `along` runs north-east along the street front (bearing 40.5), `out` runs south-east towards the street; the
garden front is at out -9 to -11, the gable front at out 8.2, the café pavilion reaches out 14.3.
"""


def draw(h):
    s = h.site(40.5, 52.44206, 13.23842)
    P = h.part
    o = [s.ring([(-9.2, -9.1), (4.5, -9.0), (4.5, -11.2), (9.5, -11.2), (9.5, -9.0), (10.4, -9.0), (10.4, -8.1),
                 (11.1, -8.1), (11.1, -3.1), (10.4, -3.1), (10.3, 1.9), (15.0, 1.9), (15.0, 2.2), (22.2, 2.2),
                 (22.2, 14.3), (14.7, 14.3), (14.7, 7.1), (10.4, 7.1), (10.4, 8.2), (-0.2, 8.2), (-0.2, 3.8),
                 (-4.3, 3.8), (-4.5, 4.5), (-5.2, 5.3), (-6.3, 5.6), (-7.4, 5.4), (-8.2, 4.6), (-8.4, 3.8),
                 (-9.3, 3.8), (-9.2, 2.6), (-10.9, 2.6), (-10.9, 3.0), (-15.3, 2.9), (-15.3, -1.7), (-11.2, -1.7),
                 (-11.2, -3.6), (-9.2, -3.5)]),
         s.box(22.2, 29.0, 1.8, 5.0)]
    p = [
        # Main block, two storeys, hipped slate roof with its ridge along the street.
        P(s.box(-9.2, 10.4, -9.0, 3.8), 0, 15, 6.5, 'hipped'),
        # The steep gabled front on the street, its ridge running back into the main roof.
        P(s.box(-0.2, 10.4, -3.5, 8.2), 0, 15.2, 7.7, 'gabled'),
        # Entrance porch with its small pediment.
        P(s.box(3.4, 6.8, 8.2, 9.6), 0, 4.2, 1.0, 'gabled'),
        # Round bay left of the gable, a balcony on top.
        P(s.ring([(-4.3, 3.8), (-4.5, 4.5), (-5.2, 5.3), (-6.3, 5.6), (-7.4, 5.4), (-8.2, 4.6), (-8.4, 3.8)]), 0, 4.6),
        # Garden front: the projecting corner pavilion with its own hipped roof, and the one at the other corner.
        P(s.box(4.5, 10.4, -11.2, -5.0), 0, 12.5, 4.5, 'hipped'),
        P(s.box(-9.2, -3.8, -9.1, -4.5), 0, 12.0, 4.0, 'hipped'),
        P(s.box(10.4, 11.1, -8.1, -3.1), 0, 3.0),
        # Chimney on the main ridge.
        P(s.box(-3.0, -1.6, -3.4, -2.2), 12, 16.6),
        # Low hipped wing at the south-west end.
        P(s.box(-15.3, -9.2, -1.7, 2.9), 0, 6.8, 3.0, 'hipped'),
        P(s.box(-11.2, -9.2, -3.6, -1.7), 0, 3.5),
        # Half-timbered link to the café pavilion, ridge along the street.
        [[s.box(10.4, 15.0, 1.9, 7.1)], 0, 11.0, 3.5, 'gabled', None, 1],
        # Café pavilion under a mansard roof, forward of the gable.
        P(s.box(14.7, 22.2, 2.2, 14.3), 0, 10.0, 5.5, 'mansard'),
        # Low outbuilding on its north-east side.
        P(s.box(22.2, 29.0, 1.8, 5.0), 0, 3.5),
    ]
    g = ['.....#.....',
         '....###....',
         '...#####...',
         '.#.#####...',
         '##########.',
         '###########',
         '###.###.###',
         '###########',
         '###.#.#.###',
         '###.#.#.###',
         '###########']
    # The camera looks north-west at the entrance front on Argentinische Allee.
    return {'o': o, 'p': p, 'v': 310.5, 'g': g}
