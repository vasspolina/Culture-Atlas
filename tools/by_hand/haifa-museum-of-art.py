"""Haifa Museum of Art, 26 Shabbetai Levi Street, Wadi Nisnas, Haifa: the former English High School for Girls, built
by the Anglican bishop of Jerusalem and dedicated in 1930 (two storeys with a sports hall; a third storey added later),
an immigrant centre and schools after 1948, the art museum since 1978.

Sources: the building's own heritage plaque (Wikimedia Commons, "English school for girls - Haifa 1.jpg"), and the
photographs "Haifa Museum of Art.JPG", "English school for girls - Haifa 3.jpg" (both from the street corner to the
south, showing the long street front and the entrance end), "PikiWiki Israel 14127 Haifa Museum of Art.JPG" (the
entrance end, square on) and "Yanobe Sun Child Haifa 090912 01.jpg" (the plaza at the entrance). OpenStreetMap
outlines the building (way 190304714, no heights; its museum node, Q597398, stands inside it): a bar 45 m by 15 m along
the street with a wing of 16 m by 14 m on its back.

The photographs show a plain stone block of three storeys with a flat roof and parapet; the entrance end on the plaza
(three tall glazed doors, the museum's name above the middle one) is a little proud of the street front; at the
north-west end a taller stair block with a round window rises above the roof, its top stepped down on the shoulders.
The back wing is not seen in any photograph: it is drawn at the main block's height less a little, as an estimate.

Published: none of the heights. Estimated from the photographs: main block 13 m (three storeys of about 4 m and a
parapet), the entrance end 13.5 m, the north-west block 17 m to its shoulders and 19 m at the top, the back wing 11 m.
Plan positions are the mapped outline's.

`along` runs north-north-west (bearing 330) with Shabbetai Levi Street, from the entrance end (along = -21.7) to the
north-west end (along = 23.4); `out` runs east-north-east, away from the street: the street front is at out = -11,
the back wing reaches out = 18.4. The pin stands on the building.
"""


def draw(h):
    s = h.site(330)
    P = h.part
    o = s.ring([(23.4, 3.9), (23.3, -11.1), (-21.7, -10.8), (-21.6, 2.6), (-9.0, 2.5), (-8.9, 18.4),
                (6.9, 18.3), (6.8, 4.0)])
    p = [
        P(s.box(-8.0, 14.0, -11.0, 3.2), 0, 13.0),                 # the long main block on the street
        P(s.box(-21.7, -8.0, -11.3, 2.6), 0, 13.5),                # the entrance end on the plaza
        P(s.box(-21.7, -8.0, -11.3, 2.6), 13.5, 14.2),             # its parapet band over the sign
        P(s.box(-9.0, 6.9, 3.2, 18.4), 0, 11.0),                   # the back wing (not seen; estimated)
        P(s.box(14.0, 23.4, -11.1, 3.9), 0, 17.0),                 # the north-west stair block
        P(s.box(14.0, 23.4, -8.0, 0.8), 17.0, 19.0, 2.0, 'gabled'),  # its stepped top
    ]
    g = [
        "...........",
        "..##.......",
        ".####......",
        ".####......",
        ".##########",
        ".##.#.#.#.#",
        ".##########",
        ".##.#.#.#.#",
        ".##########",
        ".##.#.#.#.#",
        "###########",
    ]
    return {'o': [o], 'p': p, 'v': 40, 'g': g}
