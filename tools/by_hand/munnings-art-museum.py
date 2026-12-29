"""The Munnings Art Museum, Castle House, Castle Hill, Dedham: the painter Alfred Munnings's house, a Tudor gabled range and a
Georgian hipped block joined by a bowed room on the garden, with a two-storey wing and a long low one on the road, and
Munnings's thatched studio across the lawn.

Measured: ridges, roof levels and the bow, from the Environment Agency's open 1 m laser survey laid on the mapped buildings
(moved 2 m east, 1 m north), which agree with OpenStreetMap's outlines (ways 625162954 and 1557302504). Heights are above the
forecourt and garden front (23.1 m above sea level); the road side lies about 1 m higher, and the drawing is level.
Estimated: the eaves (from the slope of the roofs and the photographs), the roofs round the small inner well, and the studio's
eastern half, which the survey crop cuts off and is drawn like the western half.
Seen: the garden front, the forecourt side, the road side and the studio, each in photographs, and all roofs from the air.
Left out: chimneys, rooflights, the porch at the visitors' door, the studio's small step in the ridge.

`along` runs towards the garden (bearing 125), `out` runs south-west, metres from h.site's point.
"""


def draw(h):
    s = h.site(125, 51.949955, .996092)
    part, box, ring = h.part, s.box, s.ring

    def across(r, base, top, roof, shape='gabled'):         # a roof whose ridge runs along `out`
        return [[r], base, top, roof, shape, 215, 0]
    p = [
        part(box(-6.8, 8.3, -14.1, -7.6), 0, 9.2, 3, 'hipped'),                       # Georgian block
        across(box(-.7, 4.8, -9.5, 2.5), 0, 8.3, 2.1),                                # range behind the bow
        part(box(-8.8, 8.5, 0, 5.4), 0, 8.2, 2.7, 'gabled'),                          # Tudor range, gable to the garden
        across(box(-10.8, -5.4, -13.8, 1), 0, 7.8, 2.2, 'hipped'),                    # wing by the road
        part(box(-6, .5, -8, .5), 0, 6.3),                                            # round the inner well
        part(ring([(4.8, -7.4), (7.4, -7.3), (8.8, -6.6), (9.6, -5.4), (9.9, -4), (9.7, -2.6), (8.9, -1.2), (7.6, -.2), (4.8, 0)]), 0, 4.5),
        part(box(3.4, 8.7, 5.4, 9.7), 0, 3.9, .9, 'gabled'),                          # glass room
        across(ring([(-9, 6), (-3.9, 5.4), (3.8, 25.9), (-.9, 27.7)]), 0, 4.9, .9),   # low wing on the road
        part(ring([(-.2, 14.2), (2.8, 13), (4.6, 17.8), (1.4, 19)]), 0, 4.4),
        part(ring([(46.3, 20.4), (66.9, 19.6), (67.1, 26.2), (46.5, 27)]), 0, 5.1, 2.8, 'gabled'),    # the studio
    ]
    house = ring([(-11.3, -14.1), (-11.2, .1), (-9.5, 1.4), (-9.1, 6.3), (-.9, 27.7), (3.8, 25.9), (1.2, 19.1), (4.6, 17.8), (2.8, 13),
                  (0, 14.1), (-3.3, 5.5), (3.4, 5.4), (3.4, 9.8), (8.8, 9.7), (8.6, -.6), (9.8, -3.3), (9.7, -5.6), (8.3, -7.3), (8.3, -14.2)])
    studio = ring([(46.3, 20.4), (66.9, 19.6), (67.1, 26.2), (46.5, 27)])
    # The garden front: steep gable, bowed room in the middle, hipped block on the right.
    mark = ['..#.....##.',
            '.###...####',
            '#####.#####',
            '##.########',
            '##.####.#.#',
            '###########',
            '####...####',
            '#.##.#.#.##',
            '#.##.#.#.##']
    return {'o': [house, studio], 'p': p, 'v': 320, 'g': mark}
