"""Mattress Factory, 500 Sampsonia Way (offices at 509 Jacksonia Street), Pittsburgh, Pennsylvania.

The museum's main building: a six-storey brick warehouse on Pittsburgh's North Side, once Stearns and Foster's
mattress warehouse, bought by the artist Barbara Luderowski in 1975 (Wikipedia). A plain flat-roofed slab; on the side of the entrance
court a concrete stair tower stands against it and rises above the roof, and a low glazed lobby joins it at the north end.

Sources: the 2019 laser survey of western Pennsylvania (USGS 3DEP): every height and wall line, above the entrance court
(239 m above sea; the lane at the south end lies 1 m lower). OpenStreetMap way 533501938 has the slab's width and place,
but the survey shows it 2.5 m longer at the south end, drawn so. Photographs of the court side with the tower and of the
slab from the air (TripSavvy, Tourist Landmarks, Pittsburgh Beautiful, All About Photo), tied by the museum's name on the
wall; six storeys counted in them agree with the measured 24.3 m.
Measured: slab 24.3; stair tower 29 (one reading of 30.7 taken as a rail); lobby 4.2.
Left out: the metal-clad part of the entrance building beyond the lobby (its walls could not be told from the trees in
the survey), fire escapes, the roof sculpture, the museum's other houses on Monterey Street.

`along` runs east-north-east across the slab (bearing 75.4) from the pin; `out` runs south-south-east along it. The
entrance court is on the `along` side.
"""


def draw(h):
    s = h.site(75.4)
    p = [h.part(s.box(-13, 0, -12.5, 18), 0, 24.3),
         h.part(s.box(0, 5.5, 7, 13.3), 0, 29),
         h.part(s.box(0, 5.5, -12, -3), 0, 4.2)]
    o = [(-13, -12.5), (0, -12.5), (0, -12), (5.5, -12), (5.5, -3), (0, -3), (0, 7), (5.5, 7), (5.5, 13.3), (0, 13.3),
         (0, 18), (-13, 18)]
    return {'o': [s.ring(o)], 'p': p, 'v': 235, 'g': [
        '##.......',
        '##.......',
        '#########',
        '##.#.#.#.',
        '#########',
        '##.#.#.#.',
        '#########',
        '##.#.#.#.',
        '#########',
        '##.#.#.#.',
        '#########']}
