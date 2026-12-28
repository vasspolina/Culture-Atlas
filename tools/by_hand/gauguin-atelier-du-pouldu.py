"""Gauguin, l'atelier du Pouldu, 10 rue des Grands Sables, Clohars-Carnoet: the inn of Marie Henry where Gauguin's circle lodged,
the Buvette de la Plage, set up again in 1989 in an old house a few metres from the first one.

A plain white two-storey house in a row, slate roof with its ridge along the street, the inn's name on the front; at its
north-east end the low room with the museum's door, under a roof that leans against the gable.

Sources: street photographs of 2021 (Panoramax), OpenStreetMap, IGN aerial and LiDAR HD. Measured: ridge 9.8 m, eaves 7,
the low room 3 to 5.6, the back room 2.8. The map draws the house about 3 m too far north-east; the drawing follows the lidar.
The house ends at the chimney on its party wall, where the photographs show the next front begin. A guess: that the back room belongs to it.
Left out: dormers and chimneys, and the house with the blue balcony under the same roof line.

Frame: h.site(225) at 47.76701, -3.54632: `along` runs south-west with the street, `out` north-west to the street, in metres.
"""


def draw(h):
    b = 225
    s = h.site(b, 47.76701, -3.54632)
    P, x, r = h.part, s.box, s.ring
    low = P(x(-12, -6, -2, 4.3), 0, 5.6, 2.6, 'skillion')
    low[5] = (b + 180) % 360
    p = [
        P(x(-6, 5, -2.4, 4.5), 0, 9.8, 2.8, 'gabled'),
        low,
        P(x(-2.8, 3.6, -6.6, -2.4), 0, 2.8),
    ]
    return {'o': [r([(-12, 4.3), (-6, 4.5), (5, 4.5), (5, -2.4), (3.6, -2.4), (3.6, -6.6), (-2.8, -6.6), (-2.8, -2.4), (-6, -2), (-12, -2)])],
            'p': p, 'v': 135, 'g': [
        '...########',
        '...########',
        '...########',
        '...#.##.##.',
        '...#.##.##.',
        '..#########',
        '.##########',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '##.##.##.##']}
