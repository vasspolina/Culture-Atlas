"""Hakutsuru Fine Art Museum, Kobe, the main building of 1934 (designed by Takenaka Corporation): a two-storey hall with a
skirt roof between its floors and a great green copper roof with a gable over the middle, joined by a long covered
passage to a second hall across the garden.

From two photographs of the garden front and one inside the passage (Kobe Shimbun, the museum's own site) and two aerial
pictures (Geospatial Information Authority of Japan, Esri). The plan follows the Japanese aerial, which has the main hall
about 2 m from where OpenStreetMap puts it. Heights are estimated from the front photograph against the roof's width in
the aerial: skirt roof from 4.9 m, main eaves 11 m, ridge 15.6 m. The second hall was seen only from above: its two
storeys and 9.5 m are a guess, from the height the garden front was photographed at. The sloping ground is drawn flat.
The lantern in the garden is left out, and so is the small carpet wing of 1995, which stands apart to the south.
`along` runs east (100 degrees) with the front, `out` runs south.
"""


def draw(h):
    s = h.site(100, 34.73083333, 135.2581)
    p = [
        # The main hall: ground floor, skirt roof, balcony, upper floor.
        h.part(s.box(-3.4, 16.4, -27.4, -11.6), 0, 4.9),
        h.part(s.box(-5, 18, -29, -10), 4.9, 5.5),
        h.part(s.box(-4.2, 17.2, -28.2, -10.8), 5.5, 6.1),
        h.part(s.box(-3.4, 16.4, -27.4, -11.6), 6.1, 6.7),
        h.part(s.box(-2.4, 15.4, -26.4, -12.6), 6.7, 11),
        # The great roof, hipped below and gabled above, and the gable over the middle of the front.
        h.part(s.box(-4.6, 17.6, -28.6, -10.4), 11, 11.4),
        h.part(s.box(-3.4, 16.4, -27.4, -11.6), 11.4, 12.2),
        h.part(s.box(-2, 15, -26, -13), 12.2, 15.6, 3.4, 'gabled'),
        [[s.box(1.8, 11.2, -19.5, -10)], 11, 14.6, 3.6, 'gabled', 100, 0],
        # The lower wing to the west.
        h.part(s.box(-12, -3.4, -24.5, -14), 0, 7.6),
        h.part(s.box(-13, -3.4, -25.5, -13), 7.6, 10.2, 2.6, 'hipped'),
        # The passage, with the taller porch where it meets the hall, and the small flat annexe beside it.
        h.part(s.box(-8, -4.2, -13, -8.5), 0, 5.6, 1.8, 'gabled'),
        h.part(s.box(-10.8, -6, -8.5, 11), 0, 4.6, 1.6, 'gabled'),
        h.part(s.box(-15.3, -10.8, -4, 4), 0, 3),
        # The second hall: a hipped range with a cross wing.
        h.part(s.box(-13.5, 12.2, 12, 24.5), 0, 6),
        h.part(s.box(-14.5, 13.2, 11, 25.5), 6, 9.5, 3.5, 'hipped'),
        [[s.box(3, 12.2, 11, 27)], 6, 9.2, 3.2, 'hipped', None, 0],
    ]
    o = s.ring([(-13, -25.5), (-5, -25.5), (-5, -29), (18, -29), (18, -10), (-4.2, -10), (-4.2, -8.5), (-6, -8.5), (-6, 11), (13.2, 11),
                (13.2, 25.5), (-14.5, 25.5), (-14.5, 11), (-10.8, 11), (-10.8, 4), (-15.3, 4), (-15.3, -4), (-10.8, -4), (-10.8, -8.5),
                (-8, -8.5), (-8, -13), (-13, -13)])
    mark = ['..#######..',
            '.####.####.',
            '####.#.####',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#######..']
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
