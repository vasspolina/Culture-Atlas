"""Nara National Museum, the New Wings in Nara Park: the West New Wing (Yoshimura Junzo, 1972) and the East New Wing
(Yoshimura Junzo's design, 1997), joined by the entrance hall between them.

The pin stands on the joint between the two new wings, so these are what is drawn. The museum's other landmark, the
Nara Buddhist Sculpture Hall (the former main building, Katayama Tokuma, 1894), stands about 150 m to the west and
is not drawn here; it is linked to the new wings only by the underground corridor of 1997.

Sources: OpenStreetMap (way 921353198, "Nara National Museum", and its parts 97803807 "New West Wing" and 97803797
"New East Wing"), Japanese Wikipedia (architect, dates, the titanium roof of the East wing) and three photographs
on Wikimedia Commons (category "New Wings, Nara National Museum": "Nara national museum02st3200.jpg",
"Nara National Museum1.jpg", "奈良国立博物館新館 - panoramio.jpg"), all taken from the north-west, across the pool
and the forecourt. They show two long two-storey blocks: a recessed glazed ground floor behind square piers, a closed
cream upper floor of galleries on top, and low roofs edged with a row of round-tile eaves; the East wing stands a
little taller with a visible low hipped roof, the main entrance and flagpoles sit in the joint between them.

Published: dates, architects, galleries on the upper floor only. Plan positions are the mapped outline (good: about
72 by 41 m for the West wing and 63 by 40 m for the East wing). Estimated from the photographs (people for scale):
ground floor 5 m, upper floor to the eaves 12 m (West) and 13 m (East), the West wing's low roof 2 m, the East
wing's hipped roof 5 m, eaves 1 m beyond the walls, the ground floor set 2 m in behind the piers.

`along` runs east (bearing 90), `out` runs south; the origin is the pin. In the code x is east and y north in metres
from the pin (so out = -y).
"""

OUTLINE = [(-67.4, 14.8), (-67.4, -2.5), (-65.7, -2.5), (-65.7, -8.3), (-68.1, -8.3), (-68.0, -25.9), (-4.3, -25.8),
           (-4.3, -11.7), (4.1, -11.7), (4.1, -15.4), (67.4, -15.1), (67.4, 2.5), (64.4, 2.5), (64.4, 8.2),
           (67.0, 8.2), (66.9, 24.9), (4.0, 24.6), (4.1, 14.9)]


def draw(h):
    s = h.site(90)
    P = h.part

    def box(x0, x1, y0, y1):
        return s.box(x0, x1, -y1, -y0)

    p = [
        # West New Wing (1972)
        P(box(-66.0, -6.3, -23.9, 12.8), 0, 5),                     # recessed glazed ground floor
        P(box(-68.0, -4.3, -25.9, 14.8), 5, 12),                    # closed gallery floor
        P(box(-69.0, -3.3, -26.9, 15.8), 12, 14, 2, 'hipped'),      # low roof with tiled eaves
        # entrance hall in the joint
        P(box(-4.3, 4.1, -11.7, 14.9), 0, 10),
        P(box(-9.0, 9.0, 14.9, 20.0), 4.0, 4.8),                    # entrance canopy
        # East New Wing (1997)
        P(box(6.1, 65.4, -13.1, 22.9), 0, 5),
        P(box(4.1, 67.4, -15.1, 24.9), 5, 13),
        P(box(3.1, 68.4, -16.1, 25.9), 13, 18, 5, 'hipped'),        # titanium hipped roof
    ]
    # square piers under the overhang, along the north fronts
    for x in range(-63, -6, 8):
        p.append(P(box(x - 0.6, x + 0.6, 13.0, 14.2), 0, 5))
    for x in range(9, 66, 8):
        p.append(P(box(x - 0.6, x + 0.6, 23.1, 24.3), 0, 5))
    return {
        'o': [s.ring([(x, -y) for x, y in OUTLINE])],
        'p': p,
        'v': 150,
        'g': [
            '...........',
            '...........',
            '......#####',
            '.#####.....',
            '#######....',
            '#.....#####',
            '#.....#...#',
            '#######...#',
            '#.#.#.#####',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
