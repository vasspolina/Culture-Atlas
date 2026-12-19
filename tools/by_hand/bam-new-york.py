"""Brooklyn Academy of Music, Peter Jay Sharp Building, 30 Lafayette Avenue, Brooklyn (Herts & Tallant, 1907-1908).

The Renaissance Revival building of 1908: a front block on Lafayette Avenue with five tall arched windows over a granite
and rusticated ground storey, a heavy cornice and a balustrade with ornaments; behind it two theatre wings with an open
court between them above the first storey (Wikipedia; the NRHP form it cites). The opera house (now the Howard Gilman
Opera House) is the west wing, on Ashland Place, with its stage house at the rear; the former music hall (now BAM Rose
Cinemas) is the east wing, on St Felix Street. Sources: Wikimedia Commons photographs "2013 BAM Peter Jay Sharp
Building from west.jpg", "... from east.jpg", "BAM Sharp bldg PM sun jeh.jpg" (OPERA carved on the Ashland Place end,
MUSIC on the St Felix end) and "Brooklyn Academy of Music, 1910." (Detroit Publishing; shows the opera wing with blind
arches and the stage house rising at its rear), and Esri satellite imagery of the roofs.

The footprint is OpenStreetMap's (way 250979163, NYC building import): 54.0 m along Lafayette Avenue, 60.8 m deep, its
west side running 2 m out of square at the rear; its 4.9 m slot from 19 m behind the front to the rear is the court,
which is drawn as a one-storey link. Published: the plan (U-shaped, court above the first storey), which wing is which.
Estimated from the photographs (people and doors for scale) and OSM's 21.7 m: the front block's cornice at 21.7 m with
the balustrade to 23.4 m, the ground storey band at 8.5 m, the opera wing at 19 m, the stage house at 25.5 m and 19 m
deep (its shadow on the satellite image), the music hall wing at 18 m, the court link at 6 m.

`along` runs east along Lafayette Avenue from the corner of Ashland Place (bearing 81.4); `out` runs south, away from
the avenue, to the rear. The front is out = 0.
"""


def draw(h):
    s = h.site(81.4, 40.6866966, -73.9780589)
    part = h.part
    W, D = 54.0, 60.8           # front along the avenue, depth to the rear
    F = 19.0                    # depth of the front block; the court starts behind it
    c0, c1 = 27.0, 31.9         # the court between the two theatre wings

    def west(o):                # the Ashland Place side runs a little out of square
        return -2.1 * o / D

    p = []
    # The front block: granite base and rusticated ground storey, the wall of arched windows, cornice and balustrade.
    p.append(part(s.box(-0.3, W + 0.3, -0.3, F), 0, 8.5))
    p.append(part(s.box(0, W, 0, F), 8.5, 19.6))
    p.append(part(s.box(-0.9, W + 0.9, -0.9, F + 0.4), 19.6, 21.7))
    p.append(part(s.box(-0.2, W + 0.2, -0.2, F - 0.3), 21.7, 23.4))
    # The opera wing on Ashland Place: the auditorium, then the stage house rising at the rear.
    p.append(part(s.ring([(west(F), F), (c0, F), (c0, 42.0), (west(42.0), 42.0)]), 0, 19.0))
    p.append(part(s.ring([(west(42.0), 42.0), (c0, 42.0), (c0, D), (west(D), D)]), 0, 25.5))
    # The court: open above the first storey.
    p.append(part(s.box(c0, c1, F, D), 0, 6.0))
    # The music hall wing on St Felix Street (now the cinemas).
    p.append(part(s.box(c1, W, F, D), 0, 18.0))
    o = s.ring([(0, 0), (W, 0), (W, D), (west(D), D)])
    # Its mark: the Lafayette Avenue front, balustrade with ornaments, cornice, five arched windows, five doors.
    mark = ['#.#.#.#.#.#',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The front faces north-north-west on Lafayette Avenue; the camera looks from the Ashland Place corner, as in the photographs.
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
