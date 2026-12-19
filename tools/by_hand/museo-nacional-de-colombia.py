"""Museo Nacional de Colombia, Bogota (the old Panoptico de Cundinamarca; Thomas Reed, designed 1849 to 1850, built
from 1874; a prison until 1946, the museum since 1948).

OpenStreetMap outlines the building well (way 24518462; it matches the Esri aerial picture), but stands it at one
height, 14.4 m, under a single roof. The outline is kept here. On it the building as the aerial picture and an oblique
photograph from the south-west (Wikimedia Commons, "Fachada Museo Nacional de Colombia") and a street view from the
Carrera Septima show it: a stone cross plan in tiled ranges, the north, south and east arms and a short west arm
meeting at an octagon under a hipped roof; the west arm runs into the front range on the Carrera Septima, which is
screened by a tall stone wall with pilasters and the arched entrance; two lower ranges run beside the courts west of
the north and south arms; small lanterns stand on the east arm. No heights are published that I found: the stone wall
at 9.5 m, the ranges at 12 m to the eaves and 15.5 to 16 m to the ridge, the octagon at 18.5 m and the lower ranges at
7 to 9 m are estimates from the photographs (people and the entrance arch for scale). The plan dimensions are the
mapped outline's.

`along` runs north-north-east (bearing 25), with the front and with the north and south arms; `out` runs
east-south-east, from the front (out = -23.5) through the crossing (out about 15) to the end of the east arm
(out = 67.8).
"""

OUTLINE = [[[-74.068463, 4.61493], [-74.068251, 4.61538], [-74.067883, 4.615208], [-74.067831, 4.615317],
            [-74.068201, 4.61549], [-74.068014, 4.615886], [-74.068115, 4.615933], [-74.068293, 4.615558],
            [-74.06838, 4.615599], [-74.06816, 4.616066], [-74.068221, 4.616094], [-74.068353, 4.615814],
            [-74.068478, 4.615872], [-74.068704, 4.615391], [-74.068601, 4.615342], [-74.068727, 4.615073],
            [-74.068635, 4.61503], [-74.068428, 4.61547], [-74.06836, 4.615438], [-74.068575, 4.614982],
            [-74.068463, 4.61493]]]


def draw(h):
    s = h.site(25)
    part = h.part
    p = []
    # The front on the Carrera Septima: the stone screen wall with the entrance, low roofs behind it, then the tall range.
    p.append(part(s.box(-26.8, 32.3, -23.5, -21.8), 0, 9.5))
    p.append(part(s.box(-26.8, 32.3, -21.8, -17), 0, 8, 1.5, 'skillion'))
    p.append(part(s.box(-26.8, 32.3, -17, -8.1), 0, 15.5, 3.5, 'gabled'))
    # The short west arm, from the front range to the crossing.
    p.append(part(s.box(-6, 9.4, -17, 9), 0, 16, 4, 'gabled'))
    # The arms of the cross: north, south and east.
    p.append(part(s.box(6.8, 55.5, 10.2, 22.6), 0, 16, 4, 'gabled'))
    p.append(part(s.box(-62, -6.8, 8.7, 22.5), 0, 16, 4, 'gabled'))
    p.append(part(s.box(-6.8, 6.7, 22.5, 67.8), 0, 16, 4, 'gabled'))
    # The octagon at the crossing, under its hipped roof.
    p.append(part(s.circle(0, 15.6, 9.5, 8), 0, 18.5, 4, 'pyramidal'))
    # Lanterns on the ridge of the east arm.
    for o in (32, 41, 50, 59):
        p.append(part(s.box(-1.3, 1.3, o - 1.3, o + 1.3), 15, 17.5, 1.2, 'pyramidal'))
    # The lower ranges west of the courts: the narrow one to the north, and the south-west one behind its own wall.
    p.append(part(s.box(9.4, 66.8, -8, -0.5), 0, 9, 2, 'gabled'))
    p.append(part(s.box(-60, -6, -9.3, 0.4), 0, 9, 2, 'gabled'))
    p.append(part(s.box(-60, -26.9, -10.8, -9.3), 0, 9.5))
    p.append(part(s.box(-26.9, -25.4, -23.5, -10.8), 0, 9.5))
    # Its mark: the front, a tiled range behind the pilastered stone wall with the arched door.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Carrera Septima, looking east-south-east at the front.
    return {'o': OUTLINE, 'p': p, 'v': 115, 'g': mark}
