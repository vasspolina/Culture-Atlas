"""MO Museum, Pylimo g. 17, Vilnius (Studio Libeskind with Do Architects, 2016 to 2018, on the site of the demolished
Lietuva cinema; opened October 2018).

A white plastered box on a 55.6 by 34.6 m plot, square to Pylimo g., cut open in two places. At the south-east corner,
on the plaza by the street, the ground floor is pulled back behind a two-storey glazed lobby and the box hangs over it;
from the plaza a broad public stair runs west along the south side under the building, rising to an open terrace in
the south-west quarter. There the box drops to a low podium: stepped seats climb from the foot of a sloping glass wall
to a parapet on the south edge, and the glass wall, the front of the upper galleries, leans out over the terrace.

Sources: OpenStreetMap (way 25963535, "MO muziejus", the outline used as it is; the terrace seats, mapped as
leisure=bleachers, and the walkway at the foot of the glass); Esri World Imagery (the low L of podium roof along the
west and south edges, the seats in the south-west quarter); photographs on Wikimedia Commons ("MO by Augustas
Didzgalvis.jpg", an aerial view from the south-east; "Mo Museum, Vilnius.jpg", the corner and the stair under the
overhang; "MO museum from rear at dusk.jpg", the terrace and the glass wall from the south-west; three views inside
the passage) and Hufton + Crow's photographs on Dezeen (the Pylimo front, the corner, the glass wall over the seats).

Published: height 17 m, floor area 3,100 m2, the 5 m cantilever over the terrace (Wikipedia; Studio Libeskind).
Estimated from the photographs: the soffit over the lobby at 6.5 m, rising with the stair to 9 m; the lobby glass set
5 m back from both fronts; the podium at 4.5 m, the seats rising to 8 m at the parapet, the west strip at 4 m; the
glass wall from 9 m at its foot to the roof, leaning out 5 m.

`along` runs east-north-east (bearing 73.9) from the north-west corner along the north side; `out` runs
south-south-east, so Pylimo g. is beyond along = 55.6 and the plaza and garden are beyond out = 34.6. The record's pin
(54.679, 25.281) stands about 230 m east of the building, across the old town's ring street; the building is at
54.6793, 25.2775.
"""

TOP = 17.0        # published height
A, O = 55.6, 34.6  # the plot, from the mapped outline
EAST = 30.0       # where the tall east block begins
NORTH = 14.0      # depth of the tall north band
PODIUM = 4.5


def draw(h):
    s = h.site(73.9, 54.6794304, 25.2770079)
    P = h.part
    parts = [
        # the tall north band, the full length of the plot
        P(s.box(0, A, 0, NORTH), 0, TOP),
        # the east block on Pylimo g.: solid to the ground on its north part
        P(s.box(EAST, A, NORTH, 22), 0, TOP),
        # ... and hanging over the lobby and the stair at the south-east corner, its soffit rising westward
        P(s.box(44, A, 22, O), 6.5, TOP),
        P(s.box(37, 44, 22, O), 7.5, TOP),
        P(s.box(EAST, 37, 22, O), 9.0, TOP),
        # the glazed lobby under the overhang, 5 m back from both fronts, and the rooms behind it beside the passage
        P(s.box(37, A - 5, 22, O - 5), 0, 6.5),
        P(s.box(EAST, 37, 22, 27), 0, 7.5),
        # the podium under the terrace and the strip along the west edge
        P(s.box(5, EAST, NORTH, O), 0, PODIUM),
        P(s.box(0, 5, NORTH, O), 0, 4.0),
    ]
    # the public stair from the plaza, rising west under the building to the terrace
    for i, (a0, a1) in enumerate([(41, 45), (37, 41), (33, 37), (EAST, 33)]):
        parts.append(P(s.box(a0, a1, 27, O), 0, 1.1 * (i + 1)))
    # the terrace seats, climbing south from the foot of the glass wall to the parapet
    for i, o0 in enumerate([20, 23, 26, 29]):
        parts.append(P(s.box(3, 22, o0, O), PODIUM, PODIUM + 0.9 * (i + 1)))
    # the south parapet strip, rising east to meet the hanging block
    for i, (a0, a1) in enumerate([(5, 12), (12, 20), (20, EAST)]):
        parts.append(P(s.box(a0, a1, O - 3, O), PODIUM, 7.0 + 0.7 * i))
    # the glass wall over the terrace, leaning out 5 m from the north band
    for o0, o1, base in [(NORTH, 15.5, 9.0), (15.5, 17.0, 11.0), (17.0, 18.0, 13.0), (18.0, 19.0, 15.0)]:
        parts.append(P(s.box(5, EAST, o0, o1), base, TOP))
    return {
        'o': [s.ring([(0, 0), (A, 0), (A, O), (0, O)])],
        'p': parts,
        'v': 290,
        'g': [
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '#######....',
            '######.....',
            '######...#.',
            '######..##.',
            '######.###.',
            '######.###.',
        ],
    }
