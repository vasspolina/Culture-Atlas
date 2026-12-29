"""Musée Matisse, Nice: the red villa on the hill of Cimiez, with the museum's newer half sunk beside it.

A three-storey block under a hipped tile roof stands between two lower wings that carry balustraded terraces. The extension to
the west lies below ground: only its roof terrace, about a metre above the square, shows from this side.

Measured: the outlines from OpenStreetMap; every height from IGN's open lidar models (LiDAR HD, surface and terrain, half-metre
cells), above the square in front of the villa. The map's ground is flat, so the sunken court beside the extension, 6 m down, is
not drawn. Seen in photographs: the entrance front twice (Wikimedia Commons), the west end from the roof terrace (the museum's
own site), the whole from above on IGN's aerial photograph. Estimated: the height of the balustrades and the chimney. The lidar
also has a flat 7 m block standing against the entrance front; no photograph shows one, so it is left out as temporary.

`along` runs along the villa to the east-south-east; `out` runs away from the square, to the south-south-west.
"""


def draw(h):
    s = h.site(112.43, 43.719385, 7.276208)
    part = h.part
    p = [
        part(s.box(-11.6, 11.2, -9.6, 6.2), 0, 18.5, 3.4, 'hipped'),
        part(s.box(-6, -4.8, -2, -0.8), 17, 19.3),
        part(s.box(-17.2, -11.6, -9.3, 5.6), 0, 9.7),
        part(s.box(11.2, 15.9, -9.3, 6.5), 0, 9.7),
    ]
    # The balustrades of the two terraces.
    for a0, a1, o1 in ((-17.2, -16.8, 5.6), (15.5, 15.9, 6.5)):
        p.append(part(s.box(a0, a1, -9.3, o1), 9.7, 10.7))
    for a0, a1, o1 in ((-16.8, -11.6, 5.6), (11.2, 15.5, 6.5)):
        p.append(part(s.box(a0, a1, -9.3, -8.9), 9.7, 10.7))
        p.append(part(s.box(a0, a1, o1 - 0.4, o1), 9.7, 10.7))
    # The roof of the extension, its raised square, the strip of rooflights, the terrace wall by the villa.
    roof = s.ring([(-22.6, -11.2), (-33.3, -11.6), (-40.6, -11.6), (-45.7, -10.7), (-48.6, -8.9), (-53.9, -4.1), (-60.4, -2.1), (-64.7, 1.8),
                   (-66.4, 4.9), (-66.6, 12.3), (-58.6, 12.5), (-58.2, 10.7), (-12.9, 12.2), (-13.1, 5.6), (-22.6, 5.6)])
    p.append(part(roof, 0, 0.8))
    p.append(part(s.box(-36.5, -23, -10, 3.4), 0.8, 1.5))
    p.append(part(s.box(-58, -24, 5.5, 10.6), 0.8, 1.4))
    p.append(part(s.box(-24, -13, 8, 11.8), 0.8, 2.8))
    villa = s.ring([(15.6, -9.3), (-17.2, -9.3), (-17.4, 5.5), (-13.1, 5.6), (16, 6.6)])
    # Its mark: the tall middle under its roof, the two terraces, the windows.
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # From the square, at the entrance front.
    return {'o': [villa, roof], 'p': p, 'v': 202, 'g': mark}
