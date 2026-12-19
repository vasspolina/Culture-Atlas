"""Neues Museum Nürnberg (Staatliches Museum für Kunst und Design), Klarissenplatz / Luitpoldstraße 5, Nuremberg.

Volker Staab, competition 1991, built 1996-1999, opened 15 April 2000. A block cut into a backyard of the old town
against the medieval wall: towards Klarissenplatz a glass front about 100 m long (published, Stadt Nürnberg and
Wikipedia), gently curved and concave to the square, under a thin cantilevered roof edge; behind it a flat roof with
four long gabled glass skylights over the southern galleries, a flat glass field over the north part and a round
light over the spiral stair. At the north-west corner the listed older houses on Luitpoldstraße are kept in the
museum (gabled, four storeys).

Sources: OpenStreetMap (way 35399404 'Neues Museum' and its two building parts), whose
outline traces the curved front and is kept as it is; Wikimedia Commons photographs: the 2021 aerial from above the
city wall (looking roughly west over the square), the 2021 view along the glass front, a roof view along the metal roof
edge, and a view of the north end with the entrance. Published: the facade length (~100 m), the 15,500 m² gross floor
area (Staab Architekten). Estimated from the photographs: glass front 15 m with the roof edge at 16 m (against the
revolving doors and the four-storey neighbour), skylight ridges 2.5 m high, their number and spacing, the round light.
The old houses keep OpenStreetMap's heights (19.2 m and 16 m, gabled).

Frame: h.site(0) at the pin, so `along` runs north and `out` runs east; points below are written (out, along), that
is (east, north) in metres from the pin, as read off the mapped outline. The glass front faces east-north-east onto
Klarissenplatz; the camera looks west-south-west at it.
"""
# OpenStreetMap's outline of the museum (way 35399404), [lon, lat], copied here so that the file does not read its own output
OUTLINE = [[11.079883, 49.448108], [11.080083, 49.448163], [11.080086, 49.448084], [11.080101, 49.447984], [11.080164, 49.447749],
           [11.080212, 49.447633], [11.080312, 49.447447], [11.080365, 49.447362], [11.080422, 49.447288], [11.080309, 49.447273],
           [11.080252, 49.447274], [11.079896, 49.447312], [11.079686, 49.447339], [11.079662, 49.44808], [11.079725, 49.448095],
           [11.079719, 49.448104], [11.079774, 49.448117], [11.079779, 49.448108], [11.079873, 49.44813], [11.079883, 49.448108]]
# the kept older houses on Luitpoldstraße (OpenStreetMap building parts): ring, top, roof height
OLD = [([[11.079719, 49.448104], [11.079774, 49.448117], [11.079779, 49.448108], [11.079873, 49.44813], [11.079925, 49.448014],
         [11.079666, 49.447957], [11.079662, 49.44808], [11.079725, 49.448095], [11.079719, 49.448104]], 19.2, 6.4),
       ([[11.079925, 49.448014], [11.080037, 49.448045], [11.08004, 49.44815], [11.079883, 49.448108], [11.079925, 49.448014]], 16.0, 3.2)]
# the curved glass front, north to south, (east, north) in metres from the pin, from the mapped outline
FRONT = [(11.3, 45.0), (12.4, 33.8), (16.9, 7.7), (20.4, -5.2), (27.6, -25.9), (31.5, -35.4), (35.6, -43.6)]


def front_x(y):
    """East of the glass front at a given north."""
    for (x0, y0), (x1, y1) in zip(FRONT, FRONT[1:]):
        if y1 <= y <= y0:
            return x0 + (x1 - x0) * (y0 - y) / (y0 - y1)
    return FRONT[0][0] if y > FRONT[0][1] else FRONT[-1][0]


def draw(h):
    s = h.site(0)

    def ring(pts):            # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    parts = []
    # the new block, the whole site but the old houses in the north-west corner
    block = [(11.3, 45.0)] + FRONT[1:] + [(27.4, -45.3), (23.3, -45.2), (-2.5, -41.0), (-17.7, -38.0), (-19.1, 30.8),
                                          (-0.4, 37.2), (7.7, 40.6), (8.0, 52.3), (11.1, 53.8)]
    parts.append(h.part(ring(block), 0, 15))
    # the cantilevered roof edge along the glass front: a band 4 m deep standing a metre above the roof
    band = FRONT + [(x - 4, y) for x, y in reversed(FRONT)]
    parts.append(h.part(ring(band), 14, 16))
    # four gabled glass skylights over the southern galleries, running back from the front
    for y0 in (-38.5, -27.5, -16.5, -5.5):
        y1 = y0 + 9
        parts.append(h.part(ring([(front_x(y0) - 5, y0), (front_x(y1) - 5, y1), (-10, y1), (-10, y0)]), 15, 17.5, 2.5, 'gabled'))
    # the flat glass field over the north part
    parts.append(h.part(ring([(front_x(12) - 6, 12), (front_x(38) - 6, 38), (-6, 38), (-6, 12)]), 15, 16))
    # the round light over the spiral stair, behind the glass near the entrance
    parts.append(h.part(s.circle(7, front_x(7) - 11, 4.5, 24), 15, 16.6))
    # the kept older houses on Luitpoldstraße, as OpenStreetMap maps them
    for r, top, roof in OLD:
        parts.append(h.part(r, 0, top, roof, 'gabled'))

    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 255,
        'g': [
            '..#..#..#..',
            '.###.###.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
