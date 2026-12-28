"""Florina Museum of Contemporary Art: the Exarchos mansion, corner of Mitropoleos and Tagmatarchou Fouledaki streets.

A two-storey town house of 1922 to 1923 on a stone base, cut off at an angle on its street corner, with a flat cornice, a
bay with a pediment towards the yard, and a low tiled roof. The state bought the whole house for the museum in 1998
(University of Western Macedonia's note on the house, which carries the photograph used here).

Plan: OpenStreetMap (way 165072741, Mitropoleos 3), whose cut corner, step and yard bay match the aerial and photograph.
The record's pin stood about 135 m away, on another building beside the river.
Heights: no survey is open here. The cornice (9 m) and the point of the pediment (10.3 m) were solved with the plan from
the photograph of the Fouledaki and yard fronts, to within about half a metre. Estimated: the rise of the roof, whose
ridges are seen only from above. The north and east sides were seen only from the air.

`along` runs east-north-east with Mitropoleos street (bearing 71), `out` runs south-south-east into the yard.
"""


def draw(h):
    s = h.site(71, 40.77847, 21.40549)
    part = h.part
    p = []

    def roof(ring, base, top, rise, shape):
        p.append([[ring], base, top, rise, shape, None, 0])

    E = 9
    body = [(-6.6, -8.5), (6.7, -9.5), (7.6, -4.7), (6.2, -4.5), (6.7, 5.9), (-7.4, 6.3), (-8.3, -5.7)]
    p.append(part(s.ring(body), 0, E))
    # The bay towards the yard, with its pediment.
    bay = [(-3, 6), (2.1, 5.8), (2.2, 8.7), (-3, 9.1)]
    p.append(part(s.ring(bay), 0, E))
    roof(s.ring([(-3.2, 1), (2.4, 1), (2.4, 8.9), (-3.2, 9.3)]), E, 10.3, 1.3, 'gabled')
    # The main roof, set in behind the cornice.
    roof(s.ring([(-7, -7.6), (6.3, -8.6), (6.3, 5.5), (-7, 5.9)]), E, 11, 2, 'hipped')

    outline = s.ring(body[:5] + [(2.1, 5.9), (2.2, 8.7), (-3, 9.1), (-3, 6.2)] + body[5:])
    # The yard front: the pediment on its bay between two wings.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 20, 'g': mark}
