"""Asmara Theatre (Teatro Asmara, the opera house), Harnet Avenue, Asmara (Odoardo Cavagnari, 1918; enlarged 1936).

From photographs captioned as the theatre (Alamy and iStock views of the front and of the brick side,
Tripadvisor's page on the theatre, asmera.nl): a yellow front block under a hipped roof with a three-arched
loggia at the top of the garden steps; behind it the auditorium, in brick with a battlemented parapet and a
tower at its south-west corner; then the stage block under its own hipped roof. OpenStreetMap maps no footprint
here: the plan is measured on the Esri aerial view, where the three roofs stand in a row. Heights are read from
the side photograph against the pickup trucks parked at the wall: parapet about 12 m, tower about 16 m, front
block eaves about 9 m; the stage block's eaves are level with the parapet.
`along` runs east along the avenue front, `out` runs south, away from the avenue.
"""


def draw(h):
    s = h.site(90, 15.335804, 38.935458)
    part = h.part
    p = []
    # The loggia on the terrace, and the front block behind it.
    p.append(part(s.box(-8.0, 6.5, -22.5, -19.0), 0, 5.2))
    p.append(part(s.box(-10.5, 8.5, -19.0, -9.5), 0, 11.0, 2.0, 'hipped'))
    # The auditorium inside its parapet.
    p.append(part(s.box(-9.5, 9.5, -9.5, 6.5), 0, 12.0))
    p.append(part(s.box(-8.3, 8.3, -8.3, 5.5), 12.0, 13.2, 1.2, 'hipped'))
    # The tower on the west side, and the stage block.
    p.append(part(s.box(-10.5, -6.3, 3.5, 7.7), 0, 16.0, 1.6, 'pyramidal'))
    p.append(part(s.box(-10.0, 10.0, 6.5, 22.0), 0, 14.5, 2.0, 'hipped'))
    o = [(-8.0, -22.5), (6.5, -22.5), (6.5, -19.0), (8.5, -19.0), (8.5, -9.5), (9.5, -9.5), (9.5, 6.5), (10.0, 6.5),
         (10.0, 22.0), (-10.0, 22.0), (-10.0, 7.7), (-10.5, 7.7), (-10.5, -19.0), (-8.0, -19.0)]
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##']
    # Seen from Harnet Avenue: the camera looks south at the loggia.
    return {'o': [s.ring(o)], 'p': p, 'v': 180, 'g': mark}
