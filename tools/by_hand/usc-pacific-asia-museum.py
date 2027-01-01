"""USC Pacific Asia Museum (the Grace Nicholson Building), 46 North Los Robles Avenue, Pasadena, California.

A two-storey house in the manner of a Chinese palace, built for the dealer Grace Nicholson by Marston, Van Pelt and Maybury
(built in 1926, Wikipedia; OpenStreetMap way 311986640, on the National Register): four wings with green tiled roofs round a garden
court, the entrance front on Los Robles Avenue to the west with a raised roof over its middle, and two plain blocks at the
back, one low and one tall.

Sources: the Los Angeles County laser survey (USGS 3DEP, CA_LosAngeles_1_B23): every height and wall line, above the
pavement in front (259.9 m above sea). OpenStreetMap's outline agrees with it to a metre. Esri aerial. Photographs of the
front and both street corners (Visit Pasadena, USC Today, Los Angeles Times, Wikipedia, apiahip.org), tied by the museum's
banners and the building's name.
Measured: walls 7.4; front roof ridge 10, its raised middle 12.2; court-side roof of the front wing 9.7; north, south and
east wings 9.7 with a middle of 10.7 on the north and south; low block behind 4.5 (parapet 5); tall block behind 9.6 to 11.4.
Left out: the curled eaves and roof figures, the stepped gable walls, balconies, the garden's pond and trees.

`along` runs east (bearing 90) from the pin; `out` runs south. The street front is the west wall, along = -29.
"""


def draw(h):
    s = h.site(90)
    p = []

    def rect(a0, a1, o0, o1):
        return s.ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(rect(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1, eave, top, shape, falls=None, base=None):
        q = h.part(rect(a0, a1, o0, o1), eave if base is None else base, top, round(top - eave, 2), shape)
        q[5] = falls
        p.append(q)

    W, E, N, S = -29, 14, -8.7, 22
    # front wing on Los Robles Avenue: walls, the tiled roof over the street side, the roof falling to the court
    box(W, -14, N, S, 7.4)
    roof(W, -20.5, N, S, 7.4, 10, 'hipped', 90)
    p.append(s.slope([(-14, N), (-14, S)], [(-20.5, N), (-20.5, S)], 7.4, 9.7))
    roof(-28, -22, 1, 12.5, 10.2, 12.2, 'hipped', 90, 9)
    # north and south wings with their raised middles, east wing
    for o0, o1 in ((N, -1), (13, S)):
        box(-14, E, o0, o1, 7.4)
        roof(-14, -7, o0, o1, 7.4, 9.7, 'gabled', 0)
        roof(-7, 3, o0, o1, 7.4, 10.7, 'gabled', 0)
        roof(3, E, o0, o1, 7.4, 9.7, 'gabled', 0)
    box(4, E, -1, 13, 7)
    roof(4, E, -1, 13, 7, 9.6, 'gabled', 90)
    # the two blocks behind
    box(E, 24, N, 6, 4.5)
    box(20, 24, -13, N, 4.5)
    box(E, 24, 6, 22.5, 9.6)
    roof(E, 24, 6, 22.5, 9.6, 11.4, 'gabled', 90)
    o = [(W, N), (20, N), (20, -13), (24, -13), (24, 22.5), (E, 22.5), (E, S), (W, S)]
    court = [(-14, -1), (4, -1), (4, 13), (-14, 13)]
    return {'o': [s.ring(o), s.ring(court)], 'p': p, 'v': 90, 'g': [
        '...#####...',
        '..#######..',
        '.#########.',
        '###########',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#.#...#.#.',
        '.####.####.']}
