"""Recess, 46 Washington Avenue, Brooklyn (Wallabout), New York: a non-profit art space here since 2018, in a
small two-storey brick building on the west side of Washington Avenue, just south of Flushing Avenue.

The building: OpenStreetMap way 250362877 (addr 46 Washington Avenue, NYC building BIN 3054134, height 8.2 m), about
6.3 m of street front by 29 m deep; the gallery node "Recess" sits at its front. Recess fills it: the gallery on the
ground floor, offices up one flight, printshop and woodshop down one flight (Recess visit page), so the whole
building is drawn.

Sources: that outline and height; S. Spellen's 2014 photograph of 38-44 Washington Avenue for Brownstoner, seen from
across the avenue to the south-east, which shows No. 46 at its left edge: two storeys of brick under a corbelled
cornice on the street front, its top a little above the cornices of the two-storey row to the north. Published: the
address, the outline, the 8.2 m height. Estimated: the cornice band on the front, 8.2 to 8.9 m, 0.5 m deep.

Frame: h.site(171) at the north-east (front) corner of the mapped outline: `along` runs south along Washington Avenue,
`out` runs west, away from the street, so the front lies at out 0, along 0..6.3.
"""

NE = (40.6973996, -73.9678428)

RING = [[-73.9681713, 40.6973045], [-73.9681825, 40.6973611], [-73.9681059, 40.6973698], [-73.9680746, 40.6973733],
        [-73.9679283, 40.6973899], [-73.9678428, 40.6973996], [-73.9678316, 40.697343], [-73.9681713, 40.6973045]]


def draw(h):
    s = h.site(171, *NE)
    a_s, _ = s.of([-73.9678316, 40.697343])                         # the south front corner, ~6.3 m along
    parts = [
        h.part(RING, 0, 8.2),                                          # the two storeys, flat roof
        h.part(s.box(0, a_s, 0, 0.5), 8.2, 8.9),                       # the corbelled cornice on the street front
    ]
    g = [
        '...........',
        '.#########.',
        '..#######..',
        '..#.#.#.#..',
        '..#.#.#.#..',
        '..#######..',
        '..#######..',
        '..#.#.#.#..',
        '..#.#.#.#..',
        '..#######..',
        '..#######..',
    ]
    return {'o': [RING], 'p': parts, 'v': 261, 'g': g}
