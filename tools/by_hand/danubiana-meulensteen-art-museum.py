"""Danubiana Meulensteen Art Museum, on its tongue of land in the Danube at Cunovo, below Bratislava: Peter Zalman's
ship-shaped gallery of 2000 and, along the river bank beside it, the low halls Jan Kukula added in 2014.

The plan is OpenStreetMap's outline, which shows the two pointed curves of the ship and every box of the extension. No
height is published and no lidar was reached. The heights are estimates from the museum's own photographs (a drone view from the
north-west, a night view across the water from the south-west, a view from the garden): people and doors give about 5 m
for the extension's roof; against it the ship stands 10 m at the south-east point and 13 m at the bow, give or take 1.5 m.
The skylights and the stair tower on the extension's roof are placed from the drone view, to within a few metres.
Left out: the garden's sculptures, the river steps and the pontoon.
`along` runs south-east down the bank (bearing 137.6), `out` runs south-west, from the river to the garden.
"""


def draw(h):
    s = h.site(137.6, 48.03505, 17.23167)
    b, part, ring = s.box, h.part, s.ring
    south = [(-35.7, -2.6), (-33.5, 0.6), (-30.8, 3.5), (-27.7, 6.1), (-24.4, 8.3), (-20.7, 10.1), (-16.9, 11.3), (-13.0, 12.1),
             (-9.0, 12.4), (-5.0, 12.2), (-1.1, 11.4), (2.7, 10.3), (6.4, 8.6), (9.7, 6.5), (12.8, 4.0)]
    north = [(11.4, 1.5), (9.2, -1.8), (6.5, -4.7), (3.4, -7.2), (0.1, -9.4), (-3.6, -11.2), (-7.4, -12.4), (-11.3, -13.2), (-15.3, -13.5),
             (-19.3, -13.2), (-23.2, -12.4), (-27.0, -11.2), (-30.6, -9.5), (-34.0, -7.3)]
    ship = [(-36.9, -4.9)] + south + north
    # The extension's roof on the river side and on the garden side, without the boxes that push out of it.
    river = [(-43.3, -30.8), (-33.5, -31.8), (-15.6, -29.8), (-8.6, -28.4), (-1.6, -27.3), (5.5, -27.2), (15.3, -27.6), (24.2, -25.0), (33.2, -20.6),
             (46.5, -20.0), (54.3, -21.7), (61.3, -22.8), (67.6, -21.8), (78.2, -16.4), (83.5, -14.1), (89.1, -13.2), (111.2, -13.6)]
    garden = [(111.2, 8.1), (89.4, 8.1), (89.4, 4.1), (83.5, 4.1), (83.5, -0.7), (80.1, -0.9), (80.1, -3.8), (77.8, -5.3), (59.5, -5.4), (59.4, -7.6),
              (53.4, -7.6), (53.4, -9.8), (45.9, -9.8), (45.9, -12.8), (30.3, -12.7), (30.3, -11.5), (24.2, -11.5), (24.2, -7.7), (18.3, -7.7),
              (18.3, -3.9), (15.4, -4.0), (15.3, -1.2), (16.4, -0.2), (12.8, 4.0)]
    bow = [(-38.2, -7.8), (-39.9, -11.1), (-42.1, -18.7)]
    glass = [(-34.8, -9.0), (-36.6, -13.0), (-38.6, -20.0), (-39.6, -28.6), (-33.5, -30.4)]
    roof = river + garden + north + [(-36.9, -4.9)] + bow
    p = [
        # The ship: walls curved on both sides, the top rising towards the bow.
        part(ring(ship), 0, 10.0),
        part(ring(ship), 10.0, 13.0, 3.0, 'skillion'),
        # The extension: walls set back behind the glass of the cafe, and the roof slab over them.
        part(ring(glass + river[2:] + garden + north), 0, 4.5),
        part(ring(roof), 4.5, 5.1),
        # The boxes over the river bank, from the cafe down to the far end.
        part(b(-33.6, -26.7, -33.2, -29.0), 0, 4.2),
        part(b(-15.5, -8.6, -31.3, -21.0), 0, 5.6),
        part(b(-6.6, -1.6, -36.0, -27.0), 1.0, 4.9),
        part(b(5.5, 15.3, -29.5, -26.5), 0, 3.8),
        part(b(24.2, 30.3, -23.5, -20.0), 0, 4.2),
        part(b(33.1, 46.5, -22.0, -14.5), 0, 5.6),
        part(b(48.9, 54.3, -23.4, -19.0), 0, 4.4),
        part(b(71.4, 78.3, -20.4, -14.0), 0, 4.6),
        part(b(83.4, 86.7, -16.6, -12.0), 0, 4.4),
        part(b(111.2, 114.1, -5.2, 4.2), 0, 4.2),
        # On the roof: the long skylight behind the ship, the small one over the cafe, the stair tower.
        part(b(2.0, 20.5, -21.8, -12.5), 5.1, 7.0),
        part(b(-29.3, -20.5, -23.8, -21.3), 5.1, 6.8),
        part(b(89.5, 97.0, -13.4, -8.4), 0, 8.5),
        # The three rooflights on the ship.
        part(b(-26.0, -23.5, -2.5, 0.0), 11.8, 13.0, 1.0, 'pyramidal'),
        part(b(-17.5, -15.0, -2.0, 0.5), 11.3, 12.5, 1.0, 'pyramidal'),
        part(b(-9.0, -6.5, -1.5, 1.0), 10.8, 12.0, 1.0, 'pyramidal'),
    ]
    p[1][5] = 138
    outline = ring([(-43.3, -30.8), (-33.6, -32.0), (-33.6, -33.2), (-26.7, -33.2), (-26.7, -31.9), (-15.6, -30.1), (-15.5, -31.2), (-8.6, -31.3), (-8.6, -28.4), (-6.6, -28.0), (-6.6, -36.0),
                    (-1.6, -36.0), (-1.6, -27.3), (5.5, -27.2), (5.5, -29.5), (15.3, -29.5), (15.3, -27.8), (24.2, -26.4), (26.8, -23.5), (30.3, -23.4), (30.2, -21.7), (33.1, -22.0), (46.5, -21.9),
                    (46.5, -20.0), (48.9, -20.5), (48.9, -23.4), (54.3, -23.3), (54.3, -21.7), (61.3, -22.8), (71.4, -20.4), (78.3, -20.3), (78.2, -16.4), (83.5, -14.1), (83.4, -16.6), (86.7, -16.6),
                    (86.6, -13.3), (111.2, -13.6), (111.2, -5.2), (114.1, -5.2), (114.1, 4.2), (111.2, 4.2)] + garden + list(reversed(south)) + [(-36.9, -4.9)] + bow)
    # From the south-west: the ship with its bow raised, and the long low halls behind.
    mark = ['##.........',
            '#####......',
            '#######....',
            '#######....',
            '###########',
            '#######.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 68, 'g': mark}
