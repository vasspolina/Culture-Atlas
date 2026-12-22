"""Owens Art Gallery, 61 York Street, Sackville, on the Mount Allison campus (Edmund Burke, Toronto, 1894-95;
reworked 1972, when the rear entry was added and the three roof skylights were taken off).

Sources: OpenStreetMap's footprint (way 149812980, named Owens Art Gallery, the pin on it); a photograph from about
1894 in Mount Allison's library guide (the long front to York Street, the aedicule door in the middle, blind colonnades
either side, a broad hipped roof with deep eaves and three hipped skylight lanterns); a winter photograph on Wikimedia
Commons ("Owens Art Gallery, Mount A.jpg": the same roof without lanterns, the battered sandstone base, the terra-cotta
friezes); the Canadian Register of Historic Places (sandstone, bellcast roof, the front to York Street).
The plan, about 40 m by 24 m, is the mapped outline. Every height is estimated from the photographs: walls about 7.5 m
over a battered base, eaves about 1.2 m deep, a low roof to about 12 m. The lanterns are gone and are not drawn.
`along` runs down the York Street front from its west corner (bearing 108); `out` is square to it, negative going back
from the street, so the front is at out = 0 and the back at out = -24.4.
"""


def draw(h):
    s = h.site(108.3, 45.89913, -64.3735486)
    part = h.part
    p = []
    # The battered sandstone base, a little proud of the walls.
    p.append(part(s.box(-0.3, 40.4, -24.6, 0.3), 0, 1.3))
    # The walls: one hall under one roof; the small notch at the north-west corner and the 1972 rear entry stay inside.
    p.append(part(s.ring([(0, 0), (0.3, -18.1), (2.1, -18.3), (2.2, -24.4), (39.1, -24.2), (39.2, -17.7), (40.2, -17.7),
                          (40.0, 0)]), 0, 7.5))
    # The deep eaves and the low hipped roof over them.
    p.append(part(s.box(-1.2, 41.4, -25.6, 1.2), 7.1, 7.6))
    p.append(part(s.box(-1.2, 41.4, -25.6, 1.2), 7.6, 12.0, 4.4, 'hipped'))
    # The aedicule round the York Street door, its pediment under the eaves, and the steps up to it.
    p.append(part(s.box(17.6, 22.6, 0, 0.9), 0, 5.4))
    p.append(part(s.box(17.4, 22.8, 0, 1.1), 5.4, 6.8, 1.4, 'gabled'))
    p.append(part(s.box(17.0, 23.2, 0.9, 3.0), 0, 0.6))
    # The ends of the front, a shade proud of the colonnades between them.
    p.append(part(s.box(0, 6.0, 0, 0.4), 0, 7.5))
    p.append(part(s.box(34.0, 40.0, 0, 0.4), 0, 7.5))
    pts = [(0, 0), (0.3, -18.1), (2.1, -18.3), (2.2, -24.4), (39.1, -24.2), (39.2, -17.7), (40.2, -17.7), (40.0, 0)]
    o = [s.ring(pts)]
    # Its mark: the front under the broad hipped roof, the door in the middle.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#...#.#.',
            '.####.####.',
            '###########']
    # The front faces York Street, south-south-west: the camera looks north-north-east at it.
    return {'o': o, 'p': p, 'v': 18, 'g': mark}
