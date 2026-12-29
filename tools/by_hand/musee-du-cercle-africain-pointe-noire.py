"""Musée du Cercle Africain, Pointe-Noire: one tall storey under a tiled hipped roof, its stepped art-deco gable with the
name CERCLE AFRICAIN rising behind a flat porch. Built in 1947 (Mainly Museums).

The outline, 16.4 m along the street and 28 m deep, is OpenStreetMap's, and matches the red roofs on Esri's satellite
picture. The heights are scaled from a square-on photograph of the front (Mainly Museums) by the porch's mapped width
and the people before it: porch about 5.2 m, eaves 6.3 m, top of the gable about 8 m. The covered place at the back,
an open timber gable on square pillars over steps, is known from one night photograph (Momaa); that it is the narrower
back wing is inferred from the satellite picture, and its height is estimated. The galleries round the court and the low
roofs beside the porch are left out. `along` runs east-north-east with the front (75.1 degrees), `out` runs to the
street.
"""


def draw(h):
    s = h.site(75.1, -4.78732, 11.86405)
    part, box = h.part, s.box
    p = [
        # The hall and its roof.
        part(box(-7.4, 7.4, -18.4, -2.3), 0, 6.3),
        part(box(-8.2, 8.2, -19.1, -1.6), 6.3, 8.0, 1.7, 'hipped'),
        # The stepped gable on the street.
        part(box(-4.2, 4.2, -2.7, -1.5), 0, 7.2),
        part(box(-3.1, 3.1, -2.7, -1.5), 7.2, 7.6),
        part(box(-2.15, 2.15, -2.7, -1.5), 7.6, 8.05),
        # The porch: a deep flat beam on four piers.
        part(box(-8.2, 8.2, -2.3, 0), 4.3, 5.2),
        part(box(-8.2, -7.5, -0.6, 0), 0, 4.3),
        part(box(-3.6, -3.0, -0.6, 0), 0, 4.3),
        part(box(3.0, 3.6, -0.6, 0), 0, 4.3),
        part(box(7.5, 8.2, -0.6, 0), 0, 4.3),
        # Terrace and steps to the door.
        part(box(-7.4, 7.4, -2.3, -0.7), 0, 0.3),
        part(box(-2.9, 2.9, -1.5, -0.9), 0.3, 0.7),
        # The open pavilion behind: back wall, floor, pillars and gabled roof.
        part(box(-7.8, 3.8, -28, -18.4), 0, 0.7),
        part(box(-7.6, 3.6, -19.4, -18.4), 0.7, 4.2),
        part(box(-8.2, 4.1, -28.4, -18.4), 4.1, 7.2, 3.0, 'gabled'),
    ]
    p[-1][6] = 1   # its ridge runs with `out`, across the longer side
    for a in (-7.4, 3.4):
        for o in (-27.6, -24.5, -21.5):
            p.append(part(box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0.7, 4.2))
    for a in (-3.8, -0.2):
        p.append(part(box(a - 0.3, a + 0.3, -27.9, -27.3), 0.7, 4.2))
    # The stepped gable over the porch and its piers.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    ring = s.ring([(-8.2, 0), (-8.2, -28.4), (4.1, -28.4), (4.1, -18.7), (8.2, -18.7), (8.2, 0)])
    return {'o': [ring], 'p': p, 'v': 330, 'g': mark}
