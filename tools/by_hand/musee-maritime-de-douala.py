"""Musee maritime de Douala, Bonanjo, Douala: a building made to look like a ship, on a street corner.

White walls with portholes stand over a glass ground floor and meet at the corner in a blue mast. Round it bulge the grey and
white bands of a hull, cut by the mast; above are an open deck on posts and a big round grey canopy. To the left are a red
frame and a grey block, and tall striped walls close both ends. (Shippers' council building, 2013: Ecomatin.)

Measured: the length, about 29 m, and the straight sides from OpenStreetMap (way 322262590); the corner, the red frame and the
canopy's curve from Esri's aerial view, corrected by eye for its lean. The bulge that OpenStreetMap maps to the west is taken
here as the hull and canopy overhead, not as walls on the ground.
Estimated from three photographs of the corner: glass floor 4.2 m, deck 11.8 m, canopy 14 to 16 m, mast 13.2 m, end walls 15.3 m;
all radii. Seen: the two street fronts and the aerial view. Not seen: the back, drawn plain.

`along` runs north-east down the left-hand street front (bearing 45), `out` runs to the back (south-east); origin at the pin.
"""


import math


def draw(h):
    s = h.site(45)
    part, box, ring = h.part, s.box, s.ring
    C = (-2.0, 3.0)                      # centre of the hull and canopy
    corner = (-9.2, -3.7)

    def drum(r):                         # a circle cut straight along the back wall
        d = math.degrees(math.asin(4.5 / r))
        t = [math.radians(180 - d + (180 + 2 * d) * i / 40) for i in range(41)]
        return ring([(C[0] + r * math.cos(x), C[1] + r * math.sin(x)) for x in t])
    p = [
        # Glass ground floor, set back, under the white walls.
        part(ring([(-8.4, -3.0), (-9.6, 6.5), (18, 7.5), (18, -3.0)]), 0, 4.2),
        part(ring([corner, (-10.4, 7.5), (6.2, 7.5), (6.2, -3.7)]), 4.2, 11.8),
        # The top floor behind the deck.
        part(ring([(-4, 0.5), (-4.5, 7.5), (6.2, 7.5), (6.2, -2.8), (1.5, -2.8)]), 11.8, 14.6),
        # The hull, wider as it rises, and the deck's rail.
        part(drum(7.4), 7.0, 7.7),
        part(drum(7.8), 7.7, 8.5),
        part(drum(8.1), 8.5, 10.6),
        part(drum(8.6), 10.6, 11.8),
        part(s.arc(*C, 8.4, 8.6, 160, 310), 12.6, 12.75),
        # The round canopy, flaring upward, and the blue roof on it.
        part(drum(8.9), 14.0, 14.6),
        part(drum(9.4), 14.6, 15.3),
        part(drum(9.8), 15.3, 16.0),
        part(drum(8.4), 16.0, 16.5),
        # The mast on the corner, with the white wedge of wall below it.
        part(ring([(-9.9, -4.4), (-8.0, -4.5), (-7.6, -3.0), (-9.6, -2.4)]), 6.8, 13.2),
        part(ring([corner, (-9.5, -1.2), (-6.4, -3.7)]), 11.8, 12.6),
        # The red frame: a tall slab from the ground, and its head over the grey block.
        part(box(6.2, 8.6, -4.7, 7.5), 0, 15.0),
        part(box(8.6, 17.6, -4.4, 7.5), 14.0, 15.0),
        # The grey block with its white panel.
        part(box(8.6, 17.6, -3.6, 7.5), 4.0, 14.0),
        part(box(11.4, 17.6, -4.3, -3.6), 4.8, 11.6),
        # The striped walls at the two ends.
        part(box(17.6, 19.0, -4.9, 7.5), 0, 15.3),
        part(ring([(-11.8, 5.4), (-11.4, 8.2), (-3, 8.2), (-3, 7.5), (-9, 5.4)]), 0, 15.3),
    ]
    # The posts of the deck, under the canopy.
    for d in range(165, 320, 22):
        a, o = C[0] + 7.9 * math.cos(math.radians(d)), C[1] + 7.9 * math.sin(math.radians(d))
        p.append(part(s.circle(a, o, 0.18, 8), 11.8, 14.0))
    outline = ring([(-11.8, 5.4), (-11.4, 8.2), (-3, 8.2), (19, 7.5), (19, -4.9), (6.2, -4.7), (6.2, -3.7), (-9.9, -4.4)])
    # Its mark: the canopy, the deck, the hull cut by the mast, the glass floor.
    mark = ['..#########',
            '...#######.',
            '##..#.#.#.#',
            '##.###.####',
            '##.###.####',
            '##..##.##.#',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # From across the crossing, before the mast: the camera looks east.
    return {'o': [outline], 'p': p, 'v': 98, 'g': mark}
