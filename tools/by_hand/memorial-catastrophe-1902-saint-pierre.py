"""Mémorial de la catastrophe de 1902, Musée Frank A. Perret, Saint-Pierre: the volcanologist's museum of 1933 on the
terrace over the ruins, rebuilt in 2019 as a long box of burnt timber with a white glazed frame along the street side.

Plan: OpenStreetMap's outline (way 119897854, "Musée Vulcanologique Franck A. Perret", from the French cadastre of 2010),
25 by 6 m with a porch on the street side; the rebuilding kept the long body. No aerial picture is sharp enough here.
Photographs: the Martinique tourist board's page for the museum and press pictures of the 2019 opening, all with the
museum's name in letters on the south end wall.
No height is published. Read from the photographs: the timber box about 5 m (the south end wall is about four fifths as
high as its 6.1 m width), the white frame about 3.9 m against its glazed doors, the dark roof strip half a metre more.
Estimated: how far the white frame runs and stands out (1.3 m), the entrance piece taken from the cadastre's porch.
Left out: the lettering, the railings and the plinth.
`along` runs north (bearing 349.4) with the long body, `out` runs east to rue Victor-Hugo.
"""


def draw(h):
    s = h.site(349.4)
    p = [
        h.part(s.box(-13.6, 11.4, -3, 3), 0, 5),               # the timber box
        h.part(s.box(-12.6, 10.4, -2.2, 2.2), 5, 5.5),         # the roof strip
        h.part(s.box(-9.6, 8, 3, 4.3), 0, 3.9),                # the white glazed frame on the street side
        h.part(s.box(1.4, 6.5, 4.3, 5.6), 0, 3.5),             # the entrance piece
    ]
    o = [(-13.6, -3), (11.4, -3), (11.4, 3), (8, 3), (8, 4.3), (6.5, 4.3), (6.5, 5.6), (1.4, 5.6), (1.4, 4.3),
         (-9.6, 4.3), (-9.6, 3), (-13.6, 3)]
    # The dark end wall with the white frame running off to the right.
    mark = ['...........',
            '...........',
            '####.......',
            '###########',
            '###########',
            '####.......',
            '####.#.#.#.',
            '####.#.#.#.',
            '####.......',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 315, 'g': mark}
