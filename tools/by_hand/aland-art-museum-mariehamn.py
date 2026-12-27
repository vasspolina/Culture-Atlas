"""Alands konstmuseum, the Aland Art Museum, Storagatan 1, Mariehamn, under one roof with the cultural history museum.

One low house of white brick, 67 by 39 m, flat-roofed in several levels: bands of high windows under the roof edge, a
row of blocks stepping along the entrance side to the west with a canopy over the door, a long rooflight strip behind
them that ends to the north in a block faced with rusted steel, and a higher range of galleries across the north end.

Sources: OpenStreetMap way 162297291 (outline only); a photograph from the northwest (Wikimedia Commons, "Aland Museum
2022.jpg"); an aerial view (Esri World Imagery) for the levels and rooflights. The south and east sides were seen from
above only. The house was put up in the 1970s (a museum history on museum.ax); no architect was found.
No height is published. Estimated from the entrance door: walls 5.2 m, high parts 6.4 m, rooflight strip 6.8 m. How far
the steel-faced block and the entrance blocks stand out is judged by eye. The ground falls a little to the north; it is
drawn level.

`along` runs south down the entrance side (bearing 173.7), `out` runs west to the street, from the record's pin.
"""


def draw(h):
    s = h.site(173.7)
    part, b = h.part, s.box
    p = [
        # The body, and the narrower south end with its plant boxes.
        part(b(-24.0, 24.0, -19.4, 10.0), 0, 5.2),
        part(b(24.0, 42.6, -14.1, 16.8), 0, 5.2),
        part(b(20.5, 24.5, -7.5, 2.0), 5.2, 6.8), part(b(22.0, 26.5, -13.0, -8.8), 5.2, 6.5),
        # The higher galleries across the north end.
        part(b(-24.0, -13.8, -19.4, 6.4), 0, 6.4),
        # The blocks along the entrance side, stepping in and out.
        part(b(-24.0, -14.0, 10.0, 17.8), 0, 5.6), part(b(-22.4, -9.0, 10.0, 19.5), 0, 5.6),
        part(b(-9.0, 0.5, 10.0, 18.6), 0, 5.4), part(b(0.5, 10.5, 10.0, 19.5), 0, 5.4), part(b(10.5, 24.0, 10.0, 18.9), 0, 5.2),
        # The canopy on its low walls.
        part(b(-6.5, 0.0, 18.6, 21.8), 2.8, 3.3), part(b(-6.5, -6.1, 18.6, 21.6), 0, 2.8), part(b(-1.8, -1.4, 18.6, 21.6), 0, 2.8),
        # The rooflight strip, and the steel-faced block at its north end.
        part(b(-24.0, 24.0, 6.6, 10.2), 0, 6.2),
        part(b(-26.0, -22.0, 6.4, 11.0), 0, 5.4),
    ]
    for a0, a1 in ((-23.0, -12.0), (-9.8, 0.0), (1.2, 11.4), (12.6, 23.4)):
        p.append(part(b(a0, a1, 7.2, 9.6), 6.2, 6.8))
    # The small domed rooflights.
    for a, o, z in ((-18.8, 14.2, 5.6), (-18.8, -0.4, 6.4), (-18.8, -11.6, 6.4), (17.5, 14.0, 5.2), (28.5, 6.5, 5.2), (31.0, 6.5, 5.2), (33.5, 6.5, 5.2)):
        p.append(part(s.circle(a, o, 1.0, 12), z, z + 0.7, 0.5, 'dome'))
    outline = s.ring([(-24, 17.8), (-22.4, 17.8), (-22.4, 19.5), (24, 19.5), (24, 16.8), (42.6, 16.8), (42.6, -14.1), (24, -14.1),
                      (24, -19.4), (-24, -19.4), (-24, 6.4), (-26, 6.4), (-26, 11), (-24, 11)])
    # Its mark: the low flat blocks, the high window band and the door under its canopy.
    mark = ['##.........',
            '######.....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '######...##',
            '######.#.##']
    # From the crossing at the northwest corner, as in the photograph.
    return {'o': [outline], 'p': p, 'v': 145, 'g': mark}
