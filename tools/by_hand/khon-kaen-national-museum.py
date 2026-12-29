"""Khon Kaen National Museum: a white two-storey building with three steep Thai gables over its north front.

The middle gable is larger and stands forward over the entrance canopy; a smaller one stands at each side, between flat
white roofs. Behind, three steep-roofed ranges close a small court with a pool.

The outline is OpenStreetMap's (34.6 m across the front); the gables, the court and the canopy are read from an Esri
satellite picture. Photograph seen: the north front, close to. No second side was found on the ground, so the back is
drawn from above only. No height is published: the flat roofs (11.6 m) and the gables (17 and 15.9 m) are scaled from the
photograph against the width of the gables in the satellite picture. The sheds to the west are left out.
`along` runs west with the front (276 degrees), `out` north, towards the entrance.
"""


def draw(h):
    s = h.site(276, 16.446, 102.8386)
    part, box = h.part, s.box
    c = -3.5
    p = [part(box(-20.8, 13.8, 9.0, 19.6), 0, 5.6),
         part(box(-21.2, 14.2, 8.8, 20.6), 5.6, 6.2),               # the roof band between the floors
         part(box(-20.6, 13.6, 9.0, 19.6), 6.2, 11.0),
         part(box(-21.2, 14.2, 8.8, 20.3), 11.0, 11.7),
         part(box(c - 3.4, c + 3.4, 9.0, 20.9), 0, 12.6),           # the middle bay and its gable
         part(box(c - 4.0, c + 4.0, 7.0, 21.6), 12.6, 13.1),
         part(box(c - 3.8, c + 3.8, 7.0, 21.6), 13.1, 17.0, 3.9, 'gabled')]
    for a in (c - 7.4, c + 7.4):
        p += [part(box(a - 3.0, a + 3.0, 8.8, 19.8), 11.7, 12.3),
              part(box(a - 3.5, a + 3.5, 8.6, 20.2), 12.3, 15.9, 3.6, 'gabled')]
    p += [part(box(c - 5.5, c + 5.5, 20.9, 26.2), 5.7, 6.9),        # the entrance canopy
          part(box(c - 3.7, c - 3.1, 25.0, 25.6), 0, 5.7),
          part(box(c + 3.1, c + 3.7, 25.0, 25.6), 0, 5.7),
          part(box(c - 3.8, c + 3.8, 20.9, 26.0), 0, 0.8)]
    # The ranges round the court, with flat roofs outside them.
    p += [part(box(-18.1, -6.6, -14.9, 9.0), 0, 6.2),
          part(box(2.4, 11.4, -14.9, 9.0), 0, 6.2),
          part(box(-6.6, 2.4, -14.9, -9.2), 0, 6.2),
          part(box(-13.2, -6.6, -14.5, 9.0), 6.2, 10.6),
          part(box(2.4, 9.0, -14.5, 9.0), 6.2, 10.6),
          part(box(-6.6, 2.4, -14.5, -9.2), 6.2, 9.8),
          part(box(-13.6, -6.2, -14.9, 9.0), 10.6, 14.2, 3.6, 'gabled'),
          part(box(2.0, 9.4, -14.9, 9.0), 10.6, 14.2, 3.6, 'gabled'),
          part(box(-7.0, 2.8, -14.9, -8.8), 9.8, 12.6, 2.8, 'gabled')]
    mark = ['.....#.....',
            '.#..###..#.',
            '###.#.#.###',
            '#.###.###.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###']
    outline = [s.ring([(-20.8, 21.4), (13.8, 21.4), (13.8, 9.0), (11.4, 9.0), (11.4, -14.9), (-18.1, -14.9), (-18.1, 9.0),
                       (-20.8, 9.0)])]
    return {'o': outline, 'p': p, 'v': 186, 'g': mark}
