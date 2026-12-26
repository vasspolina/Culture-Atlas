"""Kunst Museum Winterthur, Museumstrasse 52, with the extension behind it (Gigon Guyer, 1993 to 1995).

The old museum, which the natural history museum shares, has a tall ridge-roofed middle block that ends in a columned
portico on the street; a long wing runs beside it at a slant, joined to it round a court, and a shorter wing stands on the
east. The extension to the north is one long glass-clad box under twelve saw-tooth rooflights, reached by a closed bridge.
The town hall park lies in front.

Measured: outlines from OpenStreetMap; all roofs and heights from swisstopo's lidar surface and terrain models (2024 and
2026), read against the swisstopo aerial photograph. Seen in photographs (Wikimedia Commons): the street front from the
park, and one long side of the extension. The court was seen only from above. Estimated from the photograph: the depth of
the portico and the height of its columns. The museum's two other houses in the town are not drawn.

`along` runs east with the street front, `out` south toward the park.
"""


def draw(h):
    s = h.site(81.7, 47.50175, 8.73028)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None):
        q = part(ring, base, top, rise, shape)
        q[5] = to
        p.append(q)

    outer = s.ring([(-36, 40.1), (-35.7, 40.8), (-25.5, 43.1), (-25, 42.7), (-21.9, 28.9), (-2.3, 28.9), (-2, 31.1), (13.2, 31), (13.7, 28.8),
                    (24, 28.6), (24, 11.6), (12.9, 11.7), (12.9, -14.9), (-1.8, -14.9), (-1.8, -23.3), (13.9, -23.4), (13.8, -68.1), (-10.9, -68.1),
                    (-10.8, -23.3), (-5.1, -23.3), (-5.1, -16.6), (-6, -18.8), (-22.1, -18.8), (-22.6, -18.4)])
    court = s.ring([(-13, -9.4), (-1.9, -9.4), (-1.9, 6.9), (-14, 6.9), (-14.3, 8.2), (-17, 8.1)])

    # The slanting west wing, the north and south links and the east wing, up to their cornice.
    p.append(part(s.ring([(-36, 40.1), (-35.7, 40.8), (-25.5, 43.1), (-25, 42.7), (-14.9, -1.2), (-13, -9.4), (-10.9, -18.8), (-22.1, -18.8), (-22.6, -18.4)]), 0, 11.8))
    p.append(part(box(-14, -5.5, -18.8, -9.4), 0, 11.8))
    p.append(part(box(-5.5, -1.9, -14.8, -9.4), 0, 13.6))
    p.append(part(s.ring([(-24, 28.9), (-21.8, 19.2), (-1.9, 19.2), (-1.9, 28.9)]), 0, 11.8))
    p.append(part(box(13.2, 24, 11.6, 28.8), 0, 12))
    # The attic storeys set back behind it, under tiled hips. The north half of the west wing stands a metre higher.
    roof(s.ring([(-33.9, 39.1), (-26.3, 40.8), (-16.9, 0), (-24.9, 0)]), 11.8, 16.4, 2.2, 'hipped')
    roof(s.ring([(-24.9, 0), (-16.9, 0), (-13.1, -16.8), (-21, -16.8)]), 11.8, 17.6, 2.7, 'hipped')
    roof(box(-19, -7.3, -16.9, -9.4), 11.8, 16.6, 2.4, 'hipped')
    roof(box(-7.3, -1.9, -13.8, -9.4), 11.8, 16, 1.6, 'gabled', 171.7)
    roof(box(-24, -1.9, 19.5, 27.4), 11.8, 16.5, 2.2, 'gabled', 171.7)
    roof(box(13.2, 22.6, 13.5, 27.2), 12, 16.4, 1.7, 'hipped')
    # The low rooms in the court.
    p.append(part(box(-19.7, -1.9, 11.6, 19.5), 0, 11.8))
    p.append(part(box(-14, -1.9, 6.9, 11.6), 0, 2.8))
    p.append(part(s.ring([(-17, 8.1), (-14, 8.1), (-14, 11.6), (-17.8, 11.6)]), 0, 9))

    # The middle block, with its long ridge running out over the portico: four columns before a wall set back.
    p.append(part(box(-1.9, 13.2, -14.9, 28.6), 0, 14.6))
    roof(box(-1.9, 13.2, -14.9, 31), 14.6, 21.5, 4.5, 'gabled', 81.7)
    for a in (-0.9, 3.4, 7.9, 12.2):
        p.append(part(s.circle(a, 30.1, .65, 12), 0, 14.6))

    # The extension: the glass box, a level strip at its south end, and the twelve rooflights, each steep to the north.
    p.append(part(box(-10.9, 13.9, -68.1, -23.3), 0, 8.8))
    p.append(part(box(-10.9, 13.9, -28.1, -23.3), 8.8, 10.9))
    w = (68.1 - 28.1) / 12
    for i in range(12):
        roof(box(-10.9, 13.9, -68.1 + i * w + .5, -68.1 + (i + 1) * w), 8.8, 10.7, 1.9, 'skillion', 171.7)
    p.append(part(box(-5.1, -1.8, -23.3, -14.9), 0, 10.9))

    # Its mark: the pediment on its columns between the two wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###.....###',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # From the park, looking north and a little east, along the slant of the west wing.
    return {'o': [outer, court], 'p': p, 'v': 10, 'g': mark}
