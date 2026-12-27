"""The Barber Institute of Fine Arts, University of Birmingham, Edgbaston: by Robert Atkinson, opened in 1939 (Wikipedia).

A brick and stone block with rounded corners and no windows upstairs, under a glazed roof that lights the galleries.
Sources: OpenStreetMap for the plan, which agrees with the lidar; the Environment Agency's 1 m lidar surface model for every
height, taken above the road (136.9 m above sea level; the lawn to the north lies 1.4 m higher); photographs on Flickr of the entrance
front, of the south-east corner behind the statue of George I, and of the north side; Esri's aerial picture.
Measured: the parapets (13.4 m), the glazed slopes (13.6 to 17.9 m), the stepped flat they enclose (19.5 m in the middle), the
two ventilation turrets (18.1 m). The lidar was flown before the refurbishment of 2023-26, which may have changed the roof.
Read off the photographs: the stone storey (6.6 m), the doorway's frame (9.8 m), the turret caps. Estimated: the depth of the
doorway and the size of the steps. The west side was seen only from above.
`along` runs from the south, by the statue, to the north (bearing 14); `out` runs from the west side to the entrance front.
"""


def draw(h):
    s = h.site(14, 52.450331, -1.927827)
    b, part = s.box, h.part
    N, E, S, W = 14, 104, 194, 284

    def slope(pts, toward):
        return [[s.ring(pts)], 13.4, 17.9, 4.2, 'skillion', toward, 0]

    south = [(-14.2, -14.4), (-15.2, -14.1), (-15.9, -13.3), (-15.9, -5.1), (-17.5, -4.5), (-18.8, -3.4), (-19.4, -1.8), (-19.1, 10.4), (-18.5, 11.8), (-17.6, 12.6), (-16.1, 13.1),
             (-16.2, 20.7), (-15.6, 22.0), (-14.5, 22.6)]
    west = [(20.3, -14.4), (19.9, -15.6), (18.8, -16.6), (16.2, -16.6), (14.9, -15.8), (14.3, -14.4)]
    body = south + [(20.3, 22.6)] + west

    def drawn(pts, d):        # the ring drawn in by about d
        return [(a + (d if a < 0 else -d), o + (d if o < 4 else -d)) for a, o in pts]

    p = [
        # The galleries: the stone storey, the brick above it, and the band of the parapet.
        part(s.ring(body), 0, 6.6),
        part(s.ring(drawn(body, 0.25)), 6.6, 12.0),
        part(s.ring(drawn(body, -0.1)), 12.0, 13.4),
        # The glazed roof: four slopes round a flat that rises in low steps.
        slope([(-15.6, -14.0), (-9.8, -7.8), (-9.8, 14.4), (-15.6, 22.0)], S),
        slope([(19.0, -14.0), (12.4, -7.8), (12.4, 14.4), (19.0, 22.0)], N),
        slope([(-15.6, -14.0), (19.0, -14.0), (12.4, -7.8), (-9.8, -7.8)], W),
        slope([(-15.6, 22.0), (19.0, 22.0), (12.4, 14.4), (-9.8, 14.4)], E),
        part(b(-9.8, 12.4, -7.8, 14.4), 13.4, 17.9),
        part(b(-7.4, 7.6, -3.4, 10.4), 17.9, 18.4),
        part(b(-5.0, 5.4, -1.0, 8.8), 18.4, 18.9),
        part(b(-2.4, 3.4, 1.2, 6.6), 18.9, 19.5),
        # The north-west wing.
        part(b(20.3, 34.5, -14.4, -5.3), 0, 12.6),
        part(b(22.6, 34.5, -25.8, -14.4), 0, 12.6),
        part(b(20.2, 34.7, -14.4, -5.1), 12.6, 13.2),
        part(b(22.4, 34.7, -26.0, -14.4), 12.6, 13.2),
        # The two ventilation turrets with their wide caps.
        part(b(18.7, 21.7, -8.4, -5.4), 13.2, 17.2),
        part(b(18.3, 22.1, -8.8, -5.0), 17.2, 18.1),
        part(b(18.7, 21.7, 13.0, 16.0), 13.2, 16.9),
        part(b(18.3, 22.1, 12.6, 16.4), 16.9, 17.8),
        # The entrance block, built round the tall niche of its doorway.
        part(b(11.2, 23.5, 12.6, 23.2), 0, 12.0),
        part(b(11.2, 14.9, 23.2, 25.5), 0, 12.0),
        part(b(19.1, 23.5, 23.2, 25.5), 0, 12.0),
        part(b(14.9, 19.1, 23.2, 25.5), 0, 1.6),
        part(b(14.9, 19.1, 23.2, 25.5), 9.0, 12.0),
        part(b(11.0, 23.8, 12.6, 25.8), 12.0, 13.4),
        # The stone frame of the doorway, the steps, and the blocks beside them.
        part(b(13.8, 14.9, 25.5, 25.9), 0, 9.8),
        part(b(19.1, 20.2, 25.5, 25.9), 0, 9.8),
        part(b(13.8, 20.2, 25.5, 25.9), 9.0, 9.8),
        part(b(14.2, 19.8, 25.9, 27.0), 0, 1.6),
        part(b(14.2, 19.8, 27.0, 28.1), 0, 1.0),
        part(b(14.2, 19.8, 28.1, 29.2), 0, 0.5),
        part(b(11.8, 14.2, 25.9, 28.0), 0, 1.7),
        part(b(19.8, 22.2, 25.9, 28.0), 0, 1.7),
    ]
    outline = s.ring(south + [(11.2, 22.6), (11.2, 25.5), (23.5, 25.5), (23.5, 12.6), (20.3, 12.6), (20.3, -5.3), (34.5, -5.3), (34.5, -25.8), (22.6, -25.8), (22.6, -14.4)] + west)
    # The glazed roof over the blank brick wall, and the tall doorway at the right.
    mark = ['..#####.##.',
            '.######.##.',
            '###########',
            '###########',
            '######.....',
            '######.###.',
            '######.#.#.',
            '#.#.#..#.#.',
            '######.#.#.',
            '######.#.#.']
    return {'o': [outline], 'p': p, 'v': 300, 'g': mark}
