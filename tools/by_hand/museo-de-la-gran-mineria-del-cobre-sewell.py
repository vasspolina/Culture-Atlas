"""Museo de la Gran Mineria del Cobre, Sewell: the old Escuela Industrial of 1936, a yellow "ship style" school with one round corner.

Date and style as the Fundacion Sewell gives them. The outline is OpenStreetMap's; Esri's aerial picture agrees with it to about
2 m. The front comes from eight photographs: a round corner beside the blue Building 125, four storeys, and a parapet that
steps down three times to the right. No height is published: they are scaled from the front's width (15.6 m on the map)
and the even storeys, good to about 1.5 m. No photograph shows the roof from above: the aerial picture shows it red and plain, and that
it falls from the high side to the low one behind the parapet is an estimate, as is the back.
The small Building 129 against its side is not the museum and is left out.

`along` runs south-east from the front, `out` south-west across it.
"""
import math


def draw(h):
    s = h.site(139, -34.085367, -70.382997)
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    r = 5.2
    curve = [(-16.2 + r - r * math.cos(t), -7.8 + r - r * math.sin(t)) for t in [math.radians(90 * i / 8) for i in range(9)]]
    walls = [(-16.2, 7.6)] + curve + [(10.9, -7.5), (10.9, 7.6)]
    flat(s.ring(walls), 11.0)
    # The body behind the parapet, falling to the south-west.
    inner = [(-15.7, 7.2), (-15.7, -2.6), (-14.2, -5.8), (-11, -7.3), (10.4, -7.0), (10.4, 7.2)]
    p.append([[s.ring(inner)], 11.0, 15.6, 4.6, 'skillion', 229, 0])
    # The front parapet: the round corner carries the school's name, then three steps down.
    in_ = [(-16.2 + r - (r - 0.5) * math.cos(t), -7.8 + r - (r - 0.5) * math.sin(t)) for t in [math.radians(90 * i / 8) for i in range(9)]]
    flat(s.ring([(-16.2, -2.2)] + curve + [(-9.5, -7.8), (-9.5, -7.3)] + in_[::-1] + [(-15.7, -2.2)]), 17.4, 11.0)
    flat(s.box(-16.2, -15.7, -2.2, 1.7), 15.3, 11.0)
    flat(s.box(-16.2, -15.7, 1.7, 5.4), 13.3, 11.0)
    flat(s.box(-16.2, -15.7, 5.4, 7.6), 11.4, 11.0)
    # The long side wall on the high side.
    flat(s.box(-9.5, 10.9, -7.7, -7.2), 16.4, 11.0)
    # The string courses round the corner, over the ground floor and under the name.
    out = [(-16.2 + r - (r + 0.25) * math.cos(t), -7.8 + r - (r + 0.25) * math.sin(t)) for t in [math.radians(90 * i / 8) for i in range(9)]]
    for z in (2.7, 13.3):
        flat(s.ring([(-16.45, -2.2)] + out + [(-9.5, -8.05), (-9.5, -7.3)] + in_[::-1] + [(-15.7, -2.2)]), z + 0.3, z)
    # The stair up to the door along the front, its landing, and the canopy.
    for i in range(5):
        flat(s.box(-18.4, -16.2, -5.6 + i, -4.6 + i), 0.5 * (i + 1))
    flat(s.box(-18.4, -16.2, -0.6, 3.4), 2.6)
    flat(s.box(-17.4, -16.2, -1.0, 1.6), 5.7, 5.3)
    mark = ['.####......',
            '######.....',
            '########...',
            '##########.',
            '#.#.#.#####',
            '###########',
            '#.#.#.##.##',
            '###########',
            '#.#.#..#.##',
            '######.####',
            '#.#########']
    # Seen from the plaza, on the round corner.
    return {'o': [s.ring(walls)], 'p': p, 'v': 165, 'g': mark}
