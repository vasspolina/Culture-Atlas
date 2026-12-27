"""Contemporary Art Museum Moengo (CAMM), Abraham Crijnssenlaan, Moengo, Suriname: a former works building lent to the
Kibii foundation by the state power company and opened as a museum in 2011.

A long shed of white block walls with slatted vents above them and wide eaves on struts, under a hipped metal roof; at its south end a
gate, then a second hipped block, plastered white; behind, a gabled wing to the east; at the north end a lean-to with tall
green doors standing forward towards the road.

How the building was found: Dutch Wikipedia's coordinates fall on it, and the museum's own banner stands before a wall from
which the town's water tower shows about 6 degrees right of the wall's line, as it does here and from no other large shed near.
Measured: the plan, from OpenStreetMap (way 865144693, whose west side takes in the roof's shadow) corrected by Esri's aerial
view; the eaves' height (about 5.4 m) agrees with the length of that shadow and with the block courses in the photographs.
Estimated: ridges (9.8, 9.2 and 8.6 m), the lean-to's size, the gate.
Seen: the long west wall from the south, its south end with the gate and second block, the aerial view. The east side and the
wing only from the air.

`along` runs north, `out` runs east, both from the record's pin.
"""


def draw(h):
    s = h.site(0, 5.622161, -54.404619)
    part, box = h.part, s.box

    def roof(r, base, top, rise, shape='hipped', direction=None):
        return [[r], base, top, rise, shape, direction, 0]
    p = [
        # The long shed: plinth, walls, roof on wide eaves, vent along the ridge.
        part(box(-10.2, 47.4, -13.4, -0.5), 0, 5.4),
        part(box(-10.2, 47.4, -13.65, -13.4), 0, 0.6),
        part(box(-10.2, 47.4, -13.6, -13.4), 3.4, 4.6),
        roof(box(-10.8, 48.6, -14.8, 0.7), 5.3, 9.8, 4.3),
        part(box(-1, 37, -7.6, -6.5), 9.5, 10.2),
        # The gate at the south end, and the second block.
        part(box(-13.6, -10.2, -13, -2), 0, 4.4),
        part(box(-23.4, -13.6, -13.6, 4.4), 0, 5),
        roof(box(-24.4, -10.8, -14.7, 5.6), 4.9, 9.2, 4.1),
        part(box(-22, -16, -14.8, -13.6), 0, 0.5),
        # The wing to the east.
        part(box(-5, 10.2, -0.5, 17), 0, 4.8),
        roof(box(-5.8, 11, 0.7, 18), 4.7, 8.6, 3.7, 'gabled'),
        # The lean-to with the green doors, at the north end.
        part(box(41, 47.4, -17.6, -13.4), 0, 4),
        roof(box(40.4, 48, -18.4, -13.4), 4, 5.2, 1.2, 'skillion', 270),
    ]
    # The piers of the west wall and the struts' posts.
    for k in range(10):
        a = -9.8 + 5.4 * k
        p.append(part(box(a, a + 0.4, -13.75, -13.4), 0, 3.4))
    outline = s.ring([(-24.4, -14.7), (48.6, -14.8), (48.6, 0.7), (11, 0.7), (11, 18), (-5.8, 18), (-5.8, 0.7), (-10.8, 0.7), (-10.8, 5.6), (-24.4, 5.6)])
    # Its mark: the long hipped roof over the slats and the wall.
    mark = ['...######..',
            '..########.',
            '.##########',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#######.#.',
            '.#######.#.']
    # From the road, south-west of it, as the banner's photograph looks: north-east.
    return {'o': [outline], 'p': p, 'v': 55, 'g': mark}
