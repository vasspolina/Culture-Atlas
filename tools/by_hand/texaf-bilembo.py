"""Texaf Bilembo, rue Esengo, Nouvelle Concession Utexafrica, Avenue Colonel Mondjiba, Kinshasa. A cultural and
educational centre opened in November 2013 in a preserved part of the Utexafrica textile works (factory opened 1928,
closed 2007). Texaf, the owner, gives it a floor ("plateau") of 1,000 m2 rent free (Texaf annual report 2022). The
architects of the factory halls are not published.

What the record occupies. OpenStreetMap maps the factory as one building (way 363492274, 27,470 m2, no name or height)
and puts a node "Espace Bilembo" (node 3123535426, amenity arts_centre, 372 Avenue Colonel Mondjiba) inside its
north-east wing, about 15 m in from the east wall and 17 m in from the north wall. The record's pin (-4.321, 15.272)
is rounded and lies about 45 m south-east of that node, outside the hall in the garden. The 2022 report's site map puts
the centre next to Avenue Colonel Mondjiba, near the Gombe river, on the concession side, which fits the node. The one
exterior photograph found (Kino Congo, and the same picture on texaf.be) shows a painted white block wall with two rows
of claustra vents and the letters BILEMBO, a small door with a red step, a paved terrace with tables and a garden of
palms running to the building's corner, with the dark edge of the roof sheets rising from that corner. The Google and
Esri satellite views show the north-east wing roofed in sawtooth rows running north to south, its east wall white along
its top and facing a garden of trees, the only side of the works that does. So the centre is taken to be the north-east
corner of the wing, behind that east wall. The line inside the hall where the centre's 1,000 m2 ends cannot be seen
from above or in any photograph found: the 30 by 34 m drawn here (1,020 m2) is sized to the published floor area and
set in the corner where the node and the garden are. The rest of the works is not drawn.

Published: the floor area (1,000 m2) and the factory's mapped outline, from which the north and east walls are taken.
Read off the imagery: the sawtooth rows run north to south at a pitch of about 6 m. Estimated from the photograph
(the door about 2.3 m high): the wall about 7.5 m to the eaves and the teeth rising to about 10 m. Which way the
glazed faces of the teeth look is a guess from the roof edge in the photograph: the slopes are drawn rising from east
to west, so each roof falls to the east.

Frame: the origin is the north-east corner of the wing as mapped; `along` runs south down the east wall (bearing 178,
as the mapped wall lies); `out` runs west into the hall.
"""

NE = (-4.3207761, 15.2717232)   # the north-east corner of the wing, from way 363492274
BEARING = 178
LONG = 30.0                     # north to south, metres
DEEP = 34.0                     # east to west, metres
EAVE = 7.5
PEAK = 10.0
TEETH = 6


def draw(h):
    s = h.site(BEARING, *NE)
    p = []
    # The walls, one storey of factory height, painted white on the garden side.
    p.append(h.part(s.box(0, LONG, 0, DEEP), 0, EAVE))
    # The sawtooth roof: rows running north to south, each slope rising westward from its low eave.
    w = DEEP / TEETH
    for i in range(TEETH):
        p.append([[s.box(0, LONG, i * w, (i + 1) * w)], EAVE, PEAK, PEAK - EAVE, 'skillion', (BEARING - 90) % 360, 0])
    o = [s.box(0, LONG, 0, DEEP)]
    # Its mark: the factory wall with the sawtooth profile above, the row of vents, the small door.
    mark = ['...........',
            '#..#..#..#.',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#######..##',
            '#######..##']
    return {'o': o, 'p': p, 'v': 245, 'g': mark}
