"""Kharakhorum Museum, Kharkhorin: the museum of the Mongol capital built with Japanese grant aid and opened in 2011:
a low flat-roofed building fronted by a brick rampart whose ends slope down to the ground, a block of green stone of
the same shape standing forward of it with the porch at its middle, and a lower pink wing to the left with the name.

The plan is OpenStreetMap's outline, which lies inside the ground mapped as the museum; the front was told from the
other sides by the darker sloping ends on the Esri aerial picture. No dimensions are published. Heights are read from
photographs of the front with the name on the wing and on the stone in front (Alamy, molon.de, Adobe Stock): by the
doors (2.3 m) the porch is about 3.2 m, the green block 5 m, the rampart 6.7 m and the pink wing 4.8 m. Where the
slopes begin and end is scaled from the same photographs. The back wing's height, which no photograph found shows, is
taken as the pink wing's.
`along` runs north-east with the front (bearing 56), `out` runs south-east, to the forecourt.
"""


def draw(h):
    s = h.site(56, 47.195307, 102.83928)
    part, box = h.part, s.box
    p = [
        # The body behind the brick rampart, the pink wing to the left and the wing at the back.
        part(box(-12.0, 13.5, -20.2, 11.0), 0, 6.7),
        part(box(-16.3, -12.0, -20.2, 4.0), 0, 6.7),
        part(box(13.5, 16.2, -20.2, 4.0), 0, 6.7),
        part(s.ring([(-29.4, 7.9), (-29.4, -12.1), (-27.4, -12.1), (-27.4, -16.7), (-16.3, -16.7), (-16.3, 7.9)]), 0, 4.8),
        part(box(-16.2, -8.9, -29.6, -20.2), 0, 4.8),
        # The sloping ends of the rampart, and of the pink wing.
        s.slope(((-18.7, 4.0), (-18.7, 11.0)), ((-12.0, 4.0), (-12.0, 11.0)), 0, 6.7),
        s.slope(((20.2, 4.0), (20.2, 11.0)), ((13.5, 4.0), (13.5, 11.0)), 0, 6.7),
        s.slope(((-34.2, -12.1), (-34.2, 7.9)), ((-29.4, -12.1), (-29.4, 7.9)), 0, 4.8),
        # The green stone block of the entrance, standing forward of the rampart, with its own sloping ends.
        part(box(-6.0, 8.0, 11.0, 16.1), 0, 5.0),
        s.slope(((-11.0, 11.0), (-11.0, 16.1)), ((-6.0, 11.0), (-6.0, 16.1)), 0, 5.0),
        s.slope(((13.0, 11.0), (13.0, 16.1)), ((8.0, 11.0), (8.0, 16.1)), 0, 5.0),
        # The porch: a slab on two piers.
        part(box(-3.6, 5.6, 16.1, 19.6), 3.2, 3.7),
        part(box(-3.4, -2.8, 18.8, 19.4), 0, 3.2),
        part(box(4.8, 5.4, 18.8, 19.4), 0, 3.2),
    ]
    outline = s.ring([(-34.2, 7.9), (-34.2, -12.1), (-27.4, -12.1), (-27.4, -16.7), (-16.2, -16.7), (-16.2, -29.6), (-8.9, -29.6), (-8.9, -20.2),
                      (16.2, -20.2), (16.2, 4.0), (20.2, 4.0), (20.2, 11.0), (13.0, 11.0), (13.0, 16.1), (5.6, 16.1), (5.6, 19.6), (-3.6, 19.6),
                      (-3.6, 16.1), (-11.0, 16.1), (-11.0, 11.0), (-18.7, 11.0), (-18.7, 7.9)])
    # The rampart with its sloping ends and the porch, the lower wing to the left.
    mark = ['...........',
            '...........',
            '...........',
            '....######.',
            '...########',
            '..#########',
            '####.....##',
            '####.###.##',
            '####.#.#.##',
            '####.#.#.##',
            '###########']
    return {'o': [outline], 'p': p, 'v': 326, 'g': mark}
