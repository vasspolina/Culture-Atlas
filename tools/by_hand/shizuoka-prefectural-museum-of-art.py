"""Shizuoka Prefectural Museum of Art, on the Nihondaira hill, Shizuoka, with its Rodin Wing behind.

A long low front wing with one sloping metal roof opens in a deep porch on two fat round columns; a raised hall stands
behind it, then the skylit galleries. A bridge crosses the service road to the Rodin Wing, a leaf-shaped hall
whose roof rises from two points to an arched ridge.
Plan: the city's PLATEAU model (Shizuoka, 2023), whose outline agrees with the mapping agency's aerial picture; roof edges from that picture.
Measured: the ground (mapping agency, 1 m laser: 78 m above the sea round the whole building, 6 m more on the terrace beside the Rodin Wing)
and the greatest height in the city model, 28.7 m, taken here as the Rodin roof, because a camera fitted to a photograph of it
puts its eaves 13.5 m below its top and 9 m above that terrace. Front eaves 4.9 m, ridge 8.7 m and hall 12.6 m come from a straight view of the front,
scaled by the hall's width in the aerial picture. The gallery roofs behind (12 m) follow the model's middle height.
The hill that hides the foot of the Rodin Wing is not drawn, nor the machine yard beside it, nor the library next door.
`along` runs north-north-east with the front (bearing 29.5), `out` runs away from the entrance court.
"""
import math

LEAF = [(60.7, 73.2), (66.2, 74.1), (71, 75.6), (75.1, 77.2), (79.6, 79.1), (83.4, 81.6), (88.9, 85.6), (88.8, 90.2), (83.1, 94.2), (78.1, 97), (73.9, 98.9),
        (69.4, 100.5), (64.8, 101.8), (60.3, 102.5), (55.5, 102.9), (50.6, 102.8), (45.8, 102.3), (41.4, 101.4), (37, 100.1), (33.1, 98.7), (28.6, 96.4), (24.3, 93.8),
        (19.4, 90.1), (19.2, 85.7), (24.6, 82), (29, 79.4), (32.2, 77.8), (35.9, 76.2), (40.3, 74.7), (44.5, 73.8), (47.6, 73.2)]


def draw(h):
    s = h.site(29.5, 34.9918, 138.446)
    part, box = h.part, s.box
    p = []
    # The front wing: closed ends, the porch between them, two columns, one roof slope and the flat behind it.
    p.append(part(box(-37.3, -16.2, -37.2, -30), 0, 4.9))
    p.append(part(box(18.3, 53.3, -37.2, -30), 0, 4.9))
    p.append(part(box(-16.2, 18.3, -37.2, -30), 3.5, 4.9))
    for a in (-4.8, 9.9):
        p.append(part(s.circle(a, -35.6, 1.2, 20), 0, 3.5))
    p.append([[box(-38, 53.8, -38.4, -30)], 4.7, 8.7, 3.8, 'skillion', 299.5, 0])
    p.append(part(box(-37.3, -10.8, -30, -16.6), 0, 8.2))
    p.append(part(box(-10.8, 23.6, -30, -13.5), 0, 8.2))
    p.append(part(box(23.6, 53.3, -30, -22.5), 0, 8.2))
    # The raised hall and the passages beside it.
    p.append(part(box(-9, 16.4, -26, 0), 0, 12.6))
    p.append(part(s.ring([(-10.8, -16.6), (-9, -16.6), (-9, 0), (-20, 0), (-20, -2.5), (-10.8, -11.1)]), 0, 8.2))
    # The galleries under their skylights, with a lower strip round them.
    p.append(part(s.ring([(-37.8, 0), (16.4, 0), (16.4, 4.4), (-26.5, 4.4), (-26.5, 26.2), (-31.6, 26.2), (-31.6, 24.3), (-37.8, 24.3)]), 0, 10.6))
    p.append(part(box(16.4, 47, -2.5, 4.4), 0, 9))
    p.append(part(box(-26.5, 58, 4.4, 20), 0, 12))
    p.append(part(box(-26.5, 58, 20, 35.4), 0, 11.8))
    p.append(part(box(-26.5, 58, 35.4, 42.6), 0, 10.6))
    p.append(part(box(58, 71.5, -7.2, 13.2), 0, 4.5))
    # The bridge over the service road, and the terrace it reaches.
    p.append(part(box(47.6, 60.7, 42.6, 62), 5.2, 9.8))
    p.append(part(box(47.6, 60.7, 62, 73.4), 0, 9.8))
    p.append([[box(47, 61.3, 42.6, 76)], 9.8, 12.2, 2.4, 'gabled', None, 0])
    p.append(part(s.ring([(60.7, 62), (85, 62), (85, 82.8), (79.6, 79.1), (71, 75.6), (60.7, 73.2)]), 0, 5.8))
    # The Rodin Wing: the wall on its leaf plan, the eaves band, and the roof in level slices of the same leaf.
    c = (54, 88)
    p.append(part(s.ring(LEAF), 0, 13.6))
    p.append(part(s.ring([(c[0] + (a - c[0]) * 1.025, c[1] + (o - c[1]) * 1.05) for a, o in LEAF]), 13.6, 15))
    n = 18
    for i in range(n):
        t = (i + 0.5) / n
        L, W = 35 * math.sqrt(1 - t), 14.9 * (1 - t)
        if i == n - 1:
            W = 0.6
        pts = [(c[0] + L * math.cos(math.pi * k / 16), c[1] + W * (1 - math.cos(math.pi * k / 16) ** 2) * (1 if k <= 16 else -1)) for k in range(32)]
        p.append(part(s.ring(pts), round(15 + 13.7 * i / n, 2), round(15 + 13.7 * (i + 1) / n, 2)))
    o = [s.ring([(-37.8, 0), (-20, 0), (-20, -2.5), (-10.8, -11.1), (-10.8, -16.6), (-37.3, -16.6), (-37.3, -37.2), (53.3, -37.2), (53.3, -22.5), (23.6, -22.5), (23.6, -13.5),
                 (16.4, -13.5), (16.4, -2.5), (47, -2.5), (47, 4.4), (58, 4.4), (58, -7.2), (71.5, -7.2), (71.5, 13.2), (58, 13.2), (58, 42.6), (60.7, 42.6)]
                + LEAF + [(47.6, 42.6), (-26.5, 42.6), (-26.5, 26.2), (-31.6, 26.2), (-31.6, 24.3), (-37.8, 24.3)])]
    # The Rodin Wing's roof over its wall.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '...........',
            '###########',
            '###########',
            '###########',
            '###########']
    # Over the entrance front, from its northern side, so that the Rodin Wing stands clear behind.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
