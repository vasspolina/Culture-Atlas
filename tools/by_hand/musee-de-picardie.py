"""Musée de Picardie, Amiens (Henri Parent and Arthur-Stanislas Diet, 1855 to 1867; extension Catherine Frenak and Béatrice
Jullien, 2020).

The museum of Napoleon III's time is a square block with a mansard-roofed pavilion at each corner and a square dome with a
lantern over the entrance; behind the front the picture galleries lie under glass roofs. A passage at the back leads to the
low pavillon Maignan, with a planted roof, and to the long white wing of 2020 behind it.

Measured: the outline from OpenStreetMap; roofs and heights from IGN's open lidar surface model (LiDAR HD); the 2020 wing,
which OpenStreetMap does not have yet, from the lidar and the IGN aerial photograph. Seen in photographs: the front on the
rue de la République (Wikimedia Commons), and the pavillon Maignan and the new wing from the garden on both sides
(Chroniques d'architecture). Estimated: the height of the walls under the dome and the mansards, read from the front
photograph against the lidar.

`along` runs north-north-east with the front, `out` east-south-east toward the street: the front is at out = 17, the back of
the old block at -34, the new wing at -57 to -76.
"""


def draw(h):
    s = h.site(24.5, 49.89041, 2.29523)
    part, box = h.part, s.box
    p = []
    old = s.ring([(-10.2, -34.5), (13, -34.5), (13, -39.4), (8.1, -39.4), (8, -57), (26.8, -57), (27, -39.6), (22.2, -39.6), (22.2, -34.8),
                  (46.2, -35), (46.4, 16.8), (24, 16.8), (24, 18.6), (12.6, 18.6), (12.5, 16.8), (0, 17), (-0.2, 17.7), (-10, 17.4)])
    # The block to its cornice.
    p.append(part(s.ring([(-9.8, -34.5), (45.9, -34.8), (46.2, 16.6), (-9.6, 17)]), 0, 15.6))
    # The four ranges round it: the front, the sides, the back.
    p.append(part(box(-1.5, 14, 6.5, 16.2), 15.6, 18.0))
    p.append(part(box(-1.5, 14, 7, 15.2), 18.0, 19.3))
    p.append(part(box(23, 39, 6.5, 16.2), 15.6, 18.0))
    p.append(part(box(23, 39, 7, 15.2), 18.0, 19.3))
    p.append(part(box(-9.3, -2, -26.5, 8.5), 15.6, 18.9, 1.8, 'gabled'))
    p.append(part(box(38.8, 45.8, -26.5, 8.5), 15.6, 18.9, 1.8, 'gabled'))
    p.append(part(box(-2, 39.5, -34, -26), 15.6, 19.0, 1.4, 'gabled'))
    p.append(part(box(15, 22, -34.6, -26), 15.6, 21.2, 3.4, 'mansard'))
    # The corner pavilions under their steep slate roofs.
    for a in (-5.5, 41.8):
        for o in (12.6, -30.2):
            p.append(part(box(a - 4.3, a + 4.3, o - 4.4, o + 4.4), 0, 21.9, 5.2, 'mansard'))
    # The galleries under glass: the great hall in the middle, a long lantern on each side.
    p.append(part(box(9.5, 27.5, -26, -3.2), 15.6, 21.2, 4.0, 'gabled'))
    p.append(part(box(14, 23, -3.2, 6.5), 15.6, 18.0, 1.2, 'gabled'))
    p.append(part(box(0.8, 7.2, -26, 4), 15.6, 18.4, 2.4, 'gabled'))
    p.append(part(box(30, 36.6, -26, 4), 15.6, 18.0, 2.2, 'gabled'))
    # The entrance pavilion, its square dome and the lantern.
    p.append(part(box(13, 24.2, 7, 18.4), 0, 20.6))
    p.append(part(box(13.7, 23.5, 7.4, 17.4), 20.6, 26.8, 6.2, 'dome'))
    p.append(part(s.circle(18.7, 12.3, 1.5, 12), 26.0, 28.6))
    p.append(part(s.circle(18.7, 12.3, 1.2, 12), 28.6, 30.8, 2.2, 'onion'))
    # The passage, the pavillon Maignan with its roof garden, and the wing of 2020 with its lower colonnade in front.
    p.append(part(box(13, 22.2, -39.6, -34.5), 0, 6.7))
    p.append(part(box(8, 26.9, -57, -39.4), 0, 7.2))
    new = s.ring([(-15.5, -57.2), (51, -57.2), (51, -73), (45, -73), (45, -75.5), (-6, -75.5), (-6, -77), (-15.5, -77)])
    p.append(part(s.ring([(-15.5, -57.2), (51, -57.2), (51, -61), (30, -61), (30, -65.3), (4.5, -65.3), (4.5, -61), (-15.5, -61)]), 0, 6.3))
    p.append(part(s.ring([(-14.5, -60.6), (4.5, -60.6), (4.5, -66), (9.5, -66), (9.5, -75.5), (-6, -75.5), (-6, -77), (-14.5, -77)]), 0, 9.4))
    p.append(part(box(9.5, 30.5, -75.5, -66), 0, 10.9))
    p.append(part(s.ring([(30.5, -60.6), (51, -60.6), (51, -73), (45, -73), (45, -75), (30.5, -75)]), 0, 9.8))

    # Its mark: the front, a domed middle with its lantern between two mansard pavilions.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the rue de la République, looking west-north-west.
    return {'o': [old, new], 'p': p, 'v': 294, 'g': mark}
