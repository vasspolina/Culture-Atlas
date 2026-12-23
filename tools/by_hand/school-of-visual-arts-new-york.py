"""School of Visual Arts, New York: the head building at 209 East 23rd Street, between Second and Third Avenues.

The record is an organisation (a private art school with many buildings in Manhattan); the pin stands on its main
building and official address, which the school has occupied since 1960. Only that building is drawn. The 22-storey
brick tower just east of it (215 East 23rd Street, also used by SVA) and the eight-storey loft to the west are
separate buildings and are left to the map.

A painted-brick loft building, early twentieth century (architect and date not found), seven storeys under a
projecting cornice: a ground storey of piers with tall arched timber doorways and the lettered entrance in the middle
bay, a green fascia band above it, three bays of large windows, the middle bay recessed between the side bays.

Sources: OpenStreetMap way 264760583 (name, BIN 1019770, 6 levels, height 25.0 m) and its outline, which is right:
a rectangle 22.2 m on the street by 25.2 m deep, sharing its east wall with the tower; Wikimedia Commons photographs
"SVA-23rdStreet.jpg", "SVA East 23rd.jpg", "SVAMainBldg1.jpg" and "SVAMainBldg2.jpg" (all from 23rd Street, the
south side). Published: the 25 m height (OSM). Estimated from the photographs: ground storey 5.5 m, fascia band,
side-bay projection 0.3 m, cornice 0.6 m deep. The roof and rear were not seen; drawn flat over the whole lot.

Frame: origin at the building's front east corner on 23rd Street; `along` runs west along the street front
(bearing 299), `out` runs north-north-east, into the block (out 0 is the street front).
"""


def draw(h):
    s = h.site(299, 40.7385914, -73.9822069)
    W, D = 22.24, 25.17
    P = h.part
    side = 7.2   # width of each side bay
    parts = [
        P(s.box(0, W, 0, D), 0, 5.5),                        # ground storey
        P(s.box(0, W, 0.3, D), 5.5, 24.4),                    # upper body, middle bay face recessed
        P(s.box(0, side, 0, 1.0), 5.5, 24.4),                   # east bay, flush with the street line
        P(s.box(W - side, W, 0, 1.0), 5.5, 24.4),               # west bay
        P(s.box(0, W, -0.5, 1.0), 5.2, 6.2),                 # green fascia band over the doorways
        P(s.box(0, W, -0.6, 1.0), 24.4, 25.0),               # cornice
        P(s.box(0.2, W - 0.2, 0.4, D - 0.3), 25.0, 25.2),    # roof deck edge
    ]
    o = [s.box(0, W, 0, D)]
    g = [
        '###########',
        '#.........#',
        '#.##.#.##.#',
        '#.........#',
        '#.##.#.##.#',
        '#.........#',
        '#.##.#.##.#',
        '#.........#',
        '###########',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
    ]
    return {'o': o, 'p': parts, 'v': 29, 'g': g}
