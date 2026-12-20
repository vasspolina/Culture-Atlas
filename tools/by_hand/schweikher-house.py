"""Schweikher House (Paul Schweikher House and Studio, now the Schweikher-Langsdorf Home & Studio), 645 N. Meacham
Road, Schaumburg, Illinois (Paul Schweikher, built 1937-38; son's bedroom wing, cantilevered conference room and the
detached garage and architect's office added 1946-50).

A one-storey house of Chicago common brick and horizontal redwood boards under thin, flat, overhanging roofs, laid out
as a T: the living-dining room and the bedroom wing run east-west along the south, the drafting studio runs north from
the breezeway, and the carport forms the stem towards the gravel auto court on the west. Two big brick chimney masses
rise above the roofs. The garage and architect's office stands apart on the west side of the court.

Sources: OpenStreetMap way 557542435 "Schweikher-Langsdorf Home & Studio" (a rough L of about 30 by 37 m, no heights;
its extent and position are kept, its shape is not); the measured drawings published by the house's foundation
(schweikherhouse.org: overall floor plan at 1/8 in = 1 ft with dimension strings 188'-1", 71'-10", 22'-3", 132'-0",
73'-4", 51'-7", 32'-5"; site plan; four elevations with a scale bar); photographs seen: Wikimedia Commons
"Westside of Paul Schweikher House and Studio" (the auto court, brick wall and both chimneys) and "Schweikher House"
(the long board wall of the bedroom wing from the courtyard). Published: the plan dimensions above, the living-dining
room 22 by 32 ft with an 11 ft ceiling, the drafting room 20 by 32 ft (Wikipedia). Estimated: every height, scaled off
the elevations (roofs about 3 m, the living room about 3.6 m, chimney masses about 4.8 to 5.2 m). The studio's north
end stands two storeys above the falling ground towards Salt Creek; the model stands on the upper grade.

The parts are traced from the floor plan in its pixels (north up, 16.9 px to the metre), centred on the middle of the
OpenStreetMap outline. Frame: h.site(90) there: `along` runs east, `out` runs south, in metres.
"""

LAT, LON = 42.0170104, -88.0436307     # middle of the OpenStreetMap outline
S = 16.9                               # plan pixels per metre
X0, Y0 = 950, 452.5                    # plan pixel of that middle (house without the garage)

# (west, east, north, south) in plan pixels, base, top in metres.
PARTS = [
    ((1098, 1195, 110, 290), 0, 3.2),     # north end of the studio: master bedroom over the falling ground
    ((1082, 1175, 285, 495), 0, 3.0),     # drafting studio
    ((1090, 1185, 495, 540), 2.6, 3.0),   # breezeway: roof only
    ((705, 850, 418, 505), 2.4, 2.8),     # carport roof
    ((705, 1090, 505, 540), 2.4, 2.8),    # covered walkway roof to the breezeway
    ((715, 1050, 540, 635), 0, 2.9),      # bedroom wing: bath and solar dressing room
    ((715, 885, 635, 715), 0, 2.9),       # bedroom (1946) and its overhang
    ((1050, 1175, 540, 625), 0, 3.1),     # entry and kitchen
    ((1010, 1160, 620, 795), 0, 3.6),     # living-dining room, 11 ft ceiling
    ((1060, 1100, 548, 600), 0, 5.2),     # brick chimney mass by the kitchen (two fireplaces and boiler stack)
    ((1132, 1165, 697, 773), 0, 4.8),     # brick chimney mass of the living-room fireplace
    ((1150, 1170, 150, 185), 0, 4.4),     # flue at the north end of the studio
    ((222, 392, 365, 540), 0, 2.7),       # garage and architect's office, west of the auto court
]


def draw(h):
    s = h.site(90, LAT, LON)
    part = h.part

    def box(w, e, n, so):
        return s.box((w - X0) / S, (e - X0) / S, (n - Y0) / S, (so - Y0) / S)

    p = [part(box(*xy), base, top) for xy, base, top in PARTS]
    o = [box(*xy) for xy, base, top in PARTS if base == 0 and top < 4.4]
    # Its mark: a long low flat roof with a carport on stilts, the two brick chimneys standing up out of it.
    mark = ['.....##....',
            '.....##.#..',
            '.....##.#..',
            '###########',
            '.#####.####',
            '.#####.####',
            '.#####.####']
    # From the south-west, looking north-east across the courtyard at the bedroom wing and the living room.
    return {'o': o, 'p': p, 'v': 45, 'g': mark}
