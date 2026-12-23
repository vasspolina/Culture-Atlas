"""Institute of Contemporary Art, University of Pennsylvania, 118 South 36th Street, Philadelphia (Adele Naude Santos,
built 1990, opened 1991).

The ICA has a building of its own: a clad box of two tall storeys at the north-west corner of 36th and Sansom streets,
built into the base of the Sansom Place East dormitory (two 23-storey towers of the 1970s, which are not part of this
drawing). Santos's limestone base wraps the foot of the west tower along Sansom Street. OpenStreetMap maps the whole
dormitory complex as one building (way 350146072, "Sansom Place East") whose parts include a two-level podium; the
ICA is the east part of that podium, between the west tower and 36th Street.

Sources: the architect's project page (Santos Prescott and Associates; photographs by Barry Halkin of the Sansom
Street front, the corner by day and at night, and the 36th Street front), Penn Facilities (30,575 sq ft gross, four
floors counting the basement, built 1990), and the mapped podium outline. An Esri aerial was looked at but the
towers' lean hides the ICA roof, so the roof is not drawn from above.

Published: the gross area and the date. Plan positions come from the mapped podium: Sansom Street front at
along = -9.1, 36th Street front at out = 5.4, the west tower's east face at out = -27.5, the north end at along = 26.8.
Estimated from the photographs: the main box 12.5 m (a glazed ground-floor lobby about 5.5 m high under an upper
gallery storey), one height along both street fronts; the corner box cantilevers over the lobby on 36th Street with a
single column at the corner; the rear between the towers, where the ramps to the dormitory entrances are, about
5 m; the limestone base along Sansom west of the ICA about 4 m.

`along` runs north up 36th Street (bearing 8.65, the Philadelphia grid), `out` runs east, towards 36th Street. The
origin is the pin, which stands on the building.
"""

MAIN = 12.5      # the box, both street fronts
LOBBY = 5.5      # the glazed ground floor under the corner cantilever
REAR = 5.0       # the back, at the ramps between the towers
BASE = 4.0       # Santos's limestone base along the west tower


def draw(h):
    s = h.site(8.65)
    P = h.part
    parts = [
        # the corner: lobby set back under the cantilever, column at the corner, upper storey over all
        P(s.box(-9.1, 12.0, -27.5, 2.4), 0, LOBBY),
        P(s.box(12.0, 26.8, -27.5, 5.4), 0, LOBBY),
        P(s.box(-9.1, -7.9, 4.6, 5.4), 0, LOBBY),
        P(s.box(-9.1, 26.8, -27.5, 5.4), LOBBY, MAIN),
        # the back, between the towers, up to the north tower
        P(s.ring([(26.8, -26.8), (26.8, 5.4), (30.9, 5.4), (30.9, 3.9), (33.0, 4.0), (33.0, -26.8)]), 0, REAR),
        P(s.box(26.8, 30.7, -30.7, -26.8), 0, REAR),
        # limestone base along Sansom Street, wrapping the foot of the west tower
        P(s.box(-10.8, -2.4, -56.3, -27.5), 0, BASE),
    ]
    outline = s.ring([(-10.8, -56.3), (-10.8, -27.5), (-9.1, -27.5), (-9.1, 5.4), (30.9, 5.4), (30.9, 3.9),
                      (33.0, 4.0), (33.0, -26.8), (30.7, -26.8), (30.7, -30.7), (26.8, -30.7), (26.8, -27.5),
                      (-2.4, -27.5), (-2.4, -56.3)])
    return {
        'o': [outline],
        'p': parts,
        'v': 30,
        'g': [
            "...........",
            "...........",
            "...........",
            "###########",
            "#.........#",
            "#.#######.#",
            "#.........#",
            "###########",
            "##..#.....#",
            "##..#.....#",
            "#####.....#",
        ],
    }
