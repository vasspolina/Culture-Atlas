"""Mosaic Rooms, The Tower House, 226 Cromwell Road, Earl's Court, London SW5: a Victorian stucco-and-stock-brick
house of the later 19th century (architect not found) at the north-east corner of Cromwell Road and Earl's Court
Road, in the South Kensington Conservation Area. Home of the Mosaic Rooms since 2008; until 2025 a mixed building
(offices, a flat, galleries, sublet units), then unified by A Small Studio (2025-26) into the one cultural building,
entered from a new garden on Earl's Court Road, with the tower turned into a broadcast room ("The Satellite"). So the
record holds the whole house, and it is drawn.

The house: a raised ground floor over a basement and two upper storeys behind a balustraded parapet; a two-storey bay
window on the east half of the Cromwell Road front; a pillared entrance in the middle; a square tower over the west
bay, one storey above the parapet, with a round window and a low hipped roof and a chimney; a lower wing on the west.

Sources: OpenStreetMap way 113678044 "Tower House", 226 Cromwell Road (3 levels, no heights), whose ring is kept as the
outline and gives every corner; the front photograph in The Art Newspaper (11 Feb 2026) seen from Cromwell Road; the
RIBA Find an Architect page and the Mosaic Rooms' own "building reimagined" page for the use and the tower. Nothing is
published on heights: all are estimated from that photograph, scaled on the main block's width (about 11 m): parapet
13 m above the pavement, tower eaves 16.3 m, its roof 17 m, chimney 17.8 m, bay window 9 m, west wing 10 m, porch
5 m. The tower's depth and the wing's extent behind the front are guesses; no aerial or side view was examined.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The pin lies on the house.
"""

# OpenStreetMap way 113678044, corners as (east, north) metres from the pin, in its order.
V = [(6.4, 10.8), (-7.2, 10.5), (-7.0, 4.7), (-6.3, 4.7), (-6.2, -0.1), (-6.9, -0.1), (-6.8, -4.8),
     (-3.6, -4.7), (-3.7, -3.0), (-1.2, -2.9), (-1.1, -4.5), (1.9, -4.5), (1.9, -3.0), (2.9, -3.9),
     (5.2, -3.8), (6.2, -2.8), (6.8, -2.8)]
WEST = -4.3     # where the main block meets the lower west wing


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The main block: raised ground floor and two upper storeys to the balustrade.
    p.append(part(ring([(WEST, -3.0), (6.8, -2.8), (6.4, 10.8), (WEST, 10.6)]), 0, 12.2))
    # The balustraded parapet round a flat-looking roof.
    p.append(part(ring([(WEST, -3.0), (6.8, -2.8), (6.6, -2.3), (WEST, -2.5)]), 12.2, 13.0))
    p.append(part(ring([(6.1, -2.3), (6.6, -2.3), (6.4, 10.8), (5.9, 10.8)]), 12.2, 13.0))
    # The lower west wing towards Earl's Court Road.
    p.append(part(ring([(-7.2, 10.5), (-7.0, 4.7), (-6.3, 4.7), (-6.2, -0.1), (-6.9, -0.1), (-6.8, -3.0),
                        (WEST, -3.0), (WEST, 10.6)]), 0, 10.0))
    # The low front projection at the south-west corner, and the pillared porch in the middle.
    p.append(part(ring([(-6.8, -4.8), (-3.6, -4.7), (-3.7, -3.0), (-6.8, -3.0)]), 0, 4.0))
    p.append(part(ring([(-1.2, -2.9), (-1.1, -4.5), (1.9, -4.5), (1.9, -3.0)]), 0, 5.0))
    # The two-storey bay window on the east half of the front.
    p.append(part(ring([(1.9, -3.0), (2.9, -3.9), (5.2, -3.8), (6.2, -2.8)]), 0, 9.0))
    # The tower over the west bay: one storey above the parapet, low hipped roof, chimney.
    p.append(part(ring([(WEST, -2.6), (0.0, -2.6), (0.0, 2.0), (WEST, 2.0)]), 12.2, 17.0, 0.7, 'hipped'))
    p.append(part(ring([(-3.6, 1.0), (-2.8, 1.0), (-2.8, 1.8), (-3.6, 1.8)]), 16.0, 17.8))

    o = [s.ring([(n, e) for e, n in V])]
    # Its mark: the Cromwell Road front, the tower over the left bay, the bay window on the right.
    mark = ['..###......',
            '..#.#......',
            '..###......',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#####.',
            '.#########.',
            '.#.#...#.#.',
            '#####.#####']
    # The front faces Cromwell Road, to the south: the camera looks north, a little east to show the tower's side.
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
