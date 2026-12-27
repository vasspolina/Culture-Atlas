"""National History Museum, Sofia: House 1 of the Boyana residence (Aleksandar Barov, 1974, as his Wikipedia page dates it).

A square stone base carrying a much wider top floor with a deep plain band over a row of windows; on the roof four corner
blocks round a large square lantern. Seen: the north front square on (gpsmycity.com, from Wikimedia Commons; Wikipedia;
visitbulgaria.com) and the building from above (Esri World Imagery). Measured: the outline, 70 x 73 m, is OpenStreetMap's
(way 175928323) and is that of the roof; the roof blocks are placed from the aerial. Heights and the front's divisions
are scaled off the front photograph from the 70 m, so the band's top, 17.2 m, is good to about half a metre and the
roof blocks behind it, 19 to 22 m, to about a metre. Estimated: the base is set back 6.4 m on all four sides, seen only on
the north. The south side was seen only from above and is left plain.
`along` runs east-south-east with the north front from its west corner, `out` runs from that front to the back.
"""


def draw(h):
    s = h.site(102.2, 42.655388, 23.270487)
    part = h.part
    W, D = 70.1, 73.4
    p = []
    box = lambda a0, a1, o0, o1, z0, z1: p.append(part(s.box(a0, a1, o0, o1), z0, z1))
    # The base, its middle set back on the north between two plain walls.
    p.append(part(s.ring([(6.4, 6.4), (23.0, 6.4), (23.0, 8.4), (47.1, 8.4), (47.1, 6.4), (W - 6.4, 6.4), (W - 6.4, D - 6.4), (6.4, D - 6.4)]), 0, 9.8))
    for i in range(5):                                        # five tall windows, each with its balcony
        a = 23.1 + i * 4.95
        box(a, a + 4.1, 6.9, 8.4, 2.4, 9.8)
        box(a, a + 4.1, 5.7, 6.9, 2.9, 4.5)
    # The wide top floor: its sill, the row of windows set in a little, and the plain band.
    box(1.8, W - 1.8, 1.8, D - 1.8, 9.8, 10.9)
    box(2.6, W - 2.6, 2.6, D - 2.6, 10.9, 14.3)
    box(0, W, 0, D, 14.3, 17.2)
    # The roof: four corner blocks, each a low L-shaped wall round a higher square, and the round roof on the south.
    for a0, a1, o0, o1, hi in ((7.9, 22.8, 7.2, 21, (10.8, 20.8, 9.6, 21)), (W - 22.8, W - 7.9, 7.2, 21, (W - 20.8, W - 10.8, 9.6, 21)),
                               (7.0, 21.9, 50.8, 65, (10, 20.5, 52, 62.6)), (W - 22.0, W - 7.0, 50.8, 65, (W - 20.5, W - 10, 52, 62.6))):
        box(a0, a1, o0, o1, 17.2, 19.0)
        box(*hi, 19.0, 20.0)
    p.append(part(s.circle(36.0, 57.2, 8.5, 28), 17.2, 18.8))
    # The lantern over the middle, with its low pointed roof, and the fins that divide its north wall.
    box(16.6, 53.6, 17.0, 51.0, 17.2, 21.6)
    p.append(part(s.box(22.4, 47.8, 21.5, 47.0), 21.6, 22.6, 1.0, 'pyramidal'))
    for i in range(6):
        a = 22.4 + i * 5.0
        box(a, a + 0.9, 16.0, 17.0, 17.2, 21.6)
    # The north front: the overhanging band, the row of windows, the base with its five tall windows.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.']
    return {'o': [s.box(0, W, 0, D)], 'p': p, 'v': 192, 'g': mark}
