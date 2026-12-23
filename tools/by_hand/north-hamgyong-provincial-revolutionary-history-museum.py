"""North Hamgyong Provincial Revolutionary History Museum, Chongjin (architect and date not published).

A square, three-storey block of pale stone around a courtyard, on the west side of the statue lawn of Chongjin's
central square: flat pilasters between seventeen bays of windows, a low flat-roofed porch across the middle of the
front, a parapet that carried a slogan in large letters, and a dark pitched roof behind it. Established as this
building by Koryo Tours' page on the museum: a picture of the front from its right-hand corner (2008), and one taken
through a window on the far side of the square in which the building stands straight behind the statue; the page puts
the museum beside the statues and the library across from it. The only other view is Esri World Imagery from above.
OpenStreetMap does not map the building. Published: three storeys (Young Pioneer Tours). Everything else is an
estimate. The plan is measured off the aerial view: about 63 m by 63 m, the courtyard about 25 m across (half of it
in shadow, so its size is the least certain figure), the porch about 22 m by 5 m. Heights are scaled from the people
in the 2008 picture: porch 5.5 m, parapet 16 m; the roof's rise (2.5 m) is a guess, as it does not show from the
ground. The inner faces of the courtyard and the back were not seen in any photograph. The record's pin lies on the
front, at the porch. The frame is set at the middle of the front: `along` runs with the front, from south-south-east
to north-north-west; `out` runs forward from it, towards the statues, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(334.5, 41.788172, 129.794074)
    part = h.part
    HALF, DEEP, WING = 31.5, 63.0, 19.0     # half the front; front to back; the depth of each range
    WALL, RISE = 16.0, 2.5
    p = []
    # The front and back ranges, the full width, each under its own pitched roof.
    p.append(part(s.box(-HALF, HALF, -WING, 0), 0, WALL + RISE, RISE, 'hipped'))
    p.append(part(s.box(-HALF, HALF, -DEEP, -DEEP + WING), 0, WALL + RISE, RISE, 'hipped'))
    # The two side ranges between them, which close the courtyard.
    for k in (-1, 1):
        a = sorted((k * (HALF - WING), k * HALF))
        p.append(part(s.box(a[0], a[1], -DEEP + WING, -WING), 0, WALL + RISE, RISE, 'gabled'))
    # The porch across the middle of the front.
    p.append(part(s.box(-11, 11, 0, 5), 0, 5.5))
    return {
        'o': [s.box(-HALF, HALF, -DEEP, 0), s.box(-11, 11, 0, 5)],
        'p': p,
        'v': 245,
        'g': [
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#######.#',
            '###.#.#.###',
        ],
    }
