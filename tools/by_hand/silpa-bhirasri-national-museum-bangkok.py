"""Silpa Bhirasri National Museum (National Museum Silpa Bhirasri Memorial), Bangkok, inside the Fine Arts Department's
compound: one long, plain, ochre-walled building, tall as two storeys, with wide green eaves under a low hipped roof,
great studio windows and the museum's door on the lane.

Which building: OpenStreetMap's museum point lies on it, and in the photographs of the front, which carry the museum's
name over the door, the wide eaves turn the corner at the left, a lane passes it and red roofs close the far end: only this one fits. The roof (27 x 10.5 m), its ridge and the lower wing behind the
west half are read on six dated Esri satellite pictures (2015 to 2023). No height is published: the eaves (6.2 m) are scaled
on two photographs of the front from its door; the ridge (8.6) and the wing behind (5) are estimates, seen only from above.
The front looks north, a little to the east.
`along` runs 104 degrees, east along the lane; `out` runs 194 degrees, away from it.
"""


def draw(h):
    s = h.site(104, 13.75269, 100.490952)
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    # The walls and the roof.
    add(s.box(-12.8, 12.8, -4.3, 4.2), 0, 6.2)
    add(s.box(-13.6, 13.6, -5.5, 5), 6.1, 8.6, 2.3, 'hipped')
    # The lower wing behind the west half; its back follows the shop-houses' line.
    add(s.ring([(-12.4, 4.2), (-12, 9.4), (-.3, 6.6), (-.3, 4.2)]), 0, 5)
    # The front from the lane: roof, eaves, great windows and door.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '.#.......#.',
            '.#.#.#.#.#.',
            '.#...#.#.#.',
            '.#.#.....#.',
            '.#.#.....#.',
            '.#########.']
    return {'o': [s.ring([(-12.8, -4.3), (12.8, -4.3), (12.8, 4.2), (-.3, 4.2), (-.3, 6.6), (-12, 9.4), (-12.4, 4.2), (-12.8, 4.2)])],
            'p': p, 'v': 194, 'g': mark}
