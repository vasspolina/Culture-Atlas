"""Fitchburg Art Museum, 185 Elm Street, Fitchburg, Massachusetts: four joined buildings between Elm Street and a parking lane, founded
by the bequest of Eleanor Norcross in 1925 and opened in 1929 (Wikipedia, bostonglobe.com).

At the north end the old brick gallery under one long gabled roof, with a gabled entrance bay on its north front and a low
stone wing beside it. A glazed bridge on trestles leads from it across the lawn to the newer brick block, flat-roofed
with two steep metal gables set into it, the first lifted on piers over the entrance. A two-storey corner building
with a cut corner on Main Street ends the row.

Measured, from the USGS laser scan of 2021 (MA_CentralEastern_1_2021), in metres above the lawn's lower edge on Elm Street: old gallery
ridge 15.4 and eaves 10.2, its entrance gable 12.7, stone wing 8.0, bridge roof 7.8, newer block 8.7, gables 14.3 and 15.9, corner
building 6.9, and every plan line. The scan lies about 1 m south of OpenStreetMap's outline (way 213230183); the drawing follows the
map. The street falls 1.2 m to the south end, and the ground north of the old gallery is 3 m higher. Estimated from
photographs: the undersides of bridge and entrance gable, the trestles, the piers.

`along` runs east by north, towards Elm Street (bearing 65), `out` runs south by east, along the row.
"""


def draw(h):
    s = h.site(65, 42.586759, -71.803706)
    part, box, ring = h.part, s.box, s.ring
    block = [(-14.5, 8.1), (7.3, 8.1), (4.8, 24.8), (4.8, 27), (-6.3, 27), (-6.3, 48), (-14.5, 48)]
    corner = [(-14.9, 48), (-6.3, 48), (-6.3, 42.9), (1, 42.9), (7, 43.9), (4.5, 59.2), (1.7, 61.6), (-14.9, 61.6)]
    p = [
        # The old gallery, its north front and the gablet on the garden side, the stone wing.
        part(box(-15.5, 4.9, -28.2, -15.8), 0, 15.4, 5.2, 'gabled'),
        part(box(-11, 1.9, -31.9, -28.2), 0, 10.5),
        part(box(-9.8, -2.2, -32.3, -23.5), 0, 12.7, 3.4, 'gabled'),
        part(box(-8.1, -4, -20.6, -15.7), 0, 12.2, 1.9, 'gabled'),
        part(box(4.9, 18.2, -32.9, -23.8), 0, 8, 4.4, 'gabled'),
        # The bridge.
        part(box(-15.2, -11.6, -15.8, 8.1), 4, 7.8),
        # The newer block and its two gables.
        part(ring(block), 0, 8.7),
        part(box(-6.4, 2.9, 5, 22), 4.6, 14.3, 4.3, 'gabled'),
        part(ring([(-7.1, 24.1), (5.5, 26), (3.7, 38.3), (-8.9, 36.4)]), 0, 15.9, 6.2, 'gabled'),
        part(box(-13.3, -10.2, 34, 38.4), 8.7, 10.9),
        # The corner building on Main Street.
        part(ring(corner), 0, 6.9),
    ]
    p += [part(box(a, a + .9, 5.1, 6), 0, 4.6) for a in (-6.3, 1.9)]
    p += [part(box(a, a + .35, o, o + .35), 0, 4) for o in (-11.5, -5.5, .5, 5.5) for a in (-15.1, -12)]
    outline = [ring([(-15.5, -28.2), (-11, -28.2), (-11, -32.3), (1.9, -32.3), (1.9, -28.2), (4.9, -28.2), (4.9, -32.9), (18.2, -32.9), (18.2, -23.8), (4.9, -23.8),
                     (4.9, -15.8), (-11.6, -15.8), (-11.6, 8.1), (-6.4, 8.1), (-6.4, 5), (2.9, 5), (2.9, 8.1), (7.3, 8.1), (4.8, 24.8), (5.5, 26), (3.7, 38.3),
                     (-6.3, 36.8), (-6.3, 42.9), (1, 42.9), (7, 43.9), (4.5, 59.2), (1.7, 61.6), (-14.9, 61.6), (-14.9, 48), (-14.5, 48), (-14.5, 8.1), (-15.2, 8.1), (-15.2, -15.8), (-15.5, -15.8)])]
    # The chequered gable on its piers, the bridge running off to the right.
    mark = ['...#.......',
            '..#.#......',
            '.#.#.#.....',
            '#.#.#.#....',
            '##.#.######',
            '#.#.#.#.#.#',
            '###########',
            '#.....#.#.#',
            '#.....#.#.#',
            '#.....#.#.#']
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}
