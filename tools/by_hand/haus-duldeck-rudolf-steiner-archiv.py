"""Haus Duldeck (Rudolf Steiner Archiv), Rüttiweg 15, Dornach (Rudolf Steiner, 1915-16; cast concrete).

The house south-west of the Goetheanum, not the Goetheanum itself (no other file here draws that). From three Wikimedia
Commons photographs ("Dornach - Haus Duldeck 2013.jpg", "Dornach - Haus Duldeck.jpg", both of the long north-east front
with its five bays and recessed middle balcony, and "Haus Duldeck.jpg", a far view from above of the short side and the
slate top) and OpenStreetMap's footprint (way 55599171, "Rudolf Steiner Archiv"), which is kept as the walls' outline.
No heights are published that I found: all are estimated from the photographs against the plan, about 19.5 m long and
12 m deep. Two storeys of white walls to about 6.8 m; the heavy sculpted concrete roof band overhanging them, to about
9.2 m, its brow lifted over the middle bay to about 10.4 m; above it a low slate hipped top to about 12.6 m; two
chimneys to about 13.8 m. `along` runs with the north-east front, from north-west to south-east; `out` runs from that
front to the back (out = -5.8 is the front).
"""


def draw(h):
    s = h.site(137, 47.485788, 7.618703)
    part = h.part
    # The walls on OpenStreetMap's footprint (way 55599171), squared off: a block with the front's two bowed bays
    # standing out either side of the recessed middle, as the photographs show.
    walls = s.ring([(-9.2, -5.0), (-6.2, -5.0), (-6.2, -5.8), (-2.4, -5.8), (-2.4, -4.8), (2.4, -4.8), (2.4, -5.8),
                    (6.2, -5.8), (6.2, -5.0), (9.6, -5.0), (9.6, 5.4), (-9.2, 5.4)])
    p = []
    # The two storeys of white rendered concrete.
    p.append(part(walls, 0, 6.8))
    # The middle bay's first-floor balcony.
    p.append(part(s.box(-2.2, 2.2, -5.6, -4.8), 3.2, 4.2))
    # The roof band: a thick concrete brim overhanging the walls all round.
    p.append(part(s.box(-10.0, 10.4, -6.6, 6.0), 6.8, 8.2))
    p.append(part(s.box(-9.4, 9.8, -6.0, 5.4), 8.2, 9.2))
    # Its brow, swelling up over the recessed middle bay of the front.
    p.append(part(s.box(-2.8, 2.8, -6.6, -3.0), 8.2, 10.4, 1.4, 'round'))
    # The slate top: a low hipped roof with its ridge along the house.
    p.append(part(s.box(-8.2, 8.6, -4.6, 4.0), 9.2, 12.6, 3.4, 'hipped'))
    # Two chimneys, one at the front left, one at the back right.
    p.append(part(s.box(-5.2, -4.2, -3.2, -2.2), 10.0, 13.8))
    p.append(part(s.box(4.6, 5.4, 1.6, 2.4), 10.0, 13.6))
    # Its mark: the north-east front, the heavy roof over two storeys and the middle bay.
    mark = ['....#...#..',
            '...#######.',
            '..#########',
            '.##########',
            '.#.##...##.',
            '.#.#.###.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.']
    # Seen from the Goetheanum side: the camera looks south-west at the long front.
    return {'o': [walls], 'p': p, 'v': 227, 'g': mark}
