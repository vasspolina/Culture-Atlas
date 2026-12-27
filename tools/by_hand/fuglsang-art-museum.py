"""Fuglsang Kunstmuseum, Toreby on Lolland, by Tony Fretton Architects (Dezeen, 2008).

Long white brick boxes that slide past one another in a field beside the manor, an upper floor over the entrance half, and
grey brick rooflights standing on the galleries, the three on the south side turned at an angle to the walls.

Plan: OpenStreetMap's outline, which agrees with the satellite picture; the upper floor, the light shafts and the rooflights
were read off that picture. Seen in photographs: the south and west sides (four, Flickr). The north side was seen only from
above. All heights are estimated from the photographs, scaled by people at the entrance: walls 5 m, upper floor 8.4 m.

`along` runs a little south of east with the long walls, `out` to the south, toward the entrance and the open field.
"""


def draw(h):
    s = h.site(101.7, 54.72387, 11.79965)
    part, box = h.part, s.box
    outer = s.ring([(-42.3, -7.5), (-21.5, -7.5), (-21.5, -17.3), (28.9, -17.3), (28.9, -7.7), (35.5, -7.7), (35.5, 4.2), (41.7, 4.2),
                    (41.7, 12.9), (23.3, 12.9), (23.3, 19.4), (-21.5, 19.4), (-21.5, 11.1), (-42.3, 11.1)])
    p = [part(outer, 0, 5.0)]
    # The upper floor over the entrance half: set back behind the terrace at the west, forward beside it.
    p.append(part(s.ring([(-42.3, -7.5), (10, -7.5), (10, 7.2), (-26.5, 7.2), (-26.5, 5.6), (-42.3, 5.6)]), 5.0, 8.4))
    # Its roof runs out over the terrace.
    p.append(part(box(-42.3, -26.5, 5.6, 7.2), 7.8, 8.4))
    # The raised strip of light shafts over the central passage, and the small lantern at the east end.
    p.append(part(box(-17.5, 23.3, 7.2, 12), 5.0, 6.6))
    p.append(part(box(29.5, 34, -3.5, 2.5), 5.0, 6.2))
    p.append(part(box(26.5, 32.5, 7, 12), 5.0, 6.6))
    # The plant enclosure on the north roof.
    p.append(part(box(-10, 8, -13.6, -9.4), 5.0, 6.0))
    # Three grey rooflights turned to the walls, and four square to them over the east galleries.
    for a in (-13, -2.8, 7.8):
        p.append(part(s.ring([(a - 3.3, 15.2), (a, 11.9), (a + 3.3, 15.2), (a, 18.5)]), 5.0, 8.3))
    for a in (13.3, 23.2):
        for o in (-3.8, 3.2):
            p.append(part(box(a - 2.5, a + 2.5, o - 2.3, o + 2.3), 5.0, 7.5))

    # Its mark: the white boxes with three rooflights on top, the entrance at the left.
    mark = ['####.......',
            '#..###.##..',
            '####.#.##.#',
            '###########',
            '###########',
            '#..########',
            '#..########']
    # From the drive and the field, looking a little east of north.
    return {'o': [outer], 'p': p, 'v': 32, 'g': mark}
