"""Eisei Bunko Museum, Mejirodai, Tokyo (1930): the white three-storey estate office of the Hosokawa family.

The date and first use are given by walkerplus.com (caption supplied by the museum) and the ward's tourist pages.
Measured: outline and 12.7 m middle height from the city's 3D model (Project PLATEAU, 2025), which matches the roofs in
the aerial of Japan's mapping agency; that aerial also gives the two crossing ridges and the lower grey-roofed wing.
Photographs show the south gable front and the east side with the present entrance. Estimated from them: canopy 4.2 m,
eaves band above the second storey 8.5 m, top eaves 11.7 m, ridge 14.3 m, front projection 2.4 m. Hidden by trees and
so a guess: the height of the lower wing (9 m eaves, 11 m ridge) and the north and west sides.
`along` runs from the front's left corner to its right (119.7 degrees), `out` runs south-west, out of the front.
"""


def draw(h):
    s = h.site(119.7, 35.713171, 139.723296)
    main = (-15, -3.7, -8, 9.9)
    p = [
        h.part(s.box(*main), 0, 11.7),
        h.part(s.box(-3.7, 1.2, -8, 0.6), 0, 11.7),
        h.part(s.ring([(-16.1, -8.9), (-3.7, -8.9), (-3.7, 0.6), (-2.6, 0.6), (-2.6, 11), (-16.1, 11)]), 8.1, 8.5),
        h.part(s.box(-16, -2.7, -8.8, 10.9), 11.7, 12),
        h.part(s.box(-16, -2.7, -8.8, 10), 12, 14.3, 2.3, 'gabled'),
        h.part(s.box(-9.4, 2.1, -8.8, 1.5), 11.7, 14.1, 2.1, 'gabled'),
        h.part(s.box(1.2, 15.4, -7.9, 0), 0, 9),
        h.part(s.box(2, 16, -8.5, 0.6), 9, 11, 1.8, 'hipped'),
        h.part(s.box(-15, -4.4, 9.9, 12.3), 0, 3.9),
        h.part(s.box(-16.3, -3.6, 9.9, 13.3), 3.9, 4.2),
        h.part(s.box(-3.7, 3.2, 0.6, 4.6), 3.5, 3.7),
        h.part(s.box(2.6, 2.9, 4, 4.3), 0, 3.5),
        h.part(s.box(-1.2, -0.9, 4, 4.3), 0, 3.5),
    ]
    mark = ['...##......',
            '.######....',
            '###########',
            '.####.####.',
            '.####.####.',
            '#######....',
            '.#.##.####.',
            '######.....',
            '.#..#.####.',
            '.#..#.#..#.']
    outline = [(-15, -8), (15.4, -7.9), (15.4, 0), (1.2, 0), (1.2, 0.6), (-3.7, 0.6), (-3.7, 9.9), (-4.4, 9.9), (-4.4, 12.3), (-15, 12.3)]
    return {'o': [s.ring(outline)], 'p': p, 'v': 355, 'g': mark}
