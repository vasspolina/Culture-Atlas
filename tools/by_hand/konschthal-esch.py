"""Konschthal Esch, 29-33 boulevard Prince Henri, Esch-sur-Alzette: a former furniture shop (Espace Lavandier), bought by the
city in 2020 and turned into an exhibition house on four floors (Visit Luxembourg, the venue's address and history).

A long front clad in metal stripes, with a narrower concrete block at its north-west end that oversails the pavement.

Plan: OpenStreetMap's outline (38.6 m of front), kept because the street map draws it; it lies some 6 to 9 m off the aerial
photograph (Esri World Imagery) and is squared, where the photograph shows side walls running back at a slant. Seen in
photographs: the street front (Visit Luxembourg) and the roofs from above. The front's two parts, 6.8 and 31.8 m, agree in
both. No height is published: 13.5 m for the front is scaled from that photograph and is good to about 1.5 m. Estimated:
the roof terrace just behind the front, the set-back top storey and the curved roof beside it, the part behind the
south-east end of the front, and the low halls at the back, whose roofs lie in shadow in the aerial photograph.

`along` runs south-east with the front (bearing 138.7) from its north-west corner, `out` south-west to the street.
"""
import math


def draw(h):
    lat, lon = h.pin
    s = h.site(138.7, lat + 11.3 / 111320, lon - 14.7 / (111320 * math.cos(math.radians(lat))))
    part, box = h.part, s.box
    p = []
    outline = s.ring([(0, 0), (38.6, 0), (38, -26.3), (19.1, -31.9), (19.1, -28.8), (18.4, -17.8), (6.2, -19.2), (5.4, -14.4), (1.1, -15.2), (.7, -13.1)])
    # The low halls at the back.
    p.append(part(outline, 0, 5))
    # The concrete block, stepping out over a recessed ground floor.
    p.append(part(box(0, 6.8, -10, -1.2), 0, 4))
    p.append(part(box(0, 6.8, -10, .8), 4, 12.2))
    # The metal front with the floors and the roof terrace behind it.
    p.append(part(box(6.8, 38.6, -.5, 0), 0, 13.5))
    p.append(part(box(6.8, 32, -13.4, -.5), 0, 12.5))
    p.append(part(box(32, 38.6, -10, -.5), 0, 8))
    # On the terrace: the set-back top storey, the quarter-round roof against it, and a small penthouse.
    p.append(part(box(19.6, 32, -13.4, -2), 12.5, 15.3))
    p.append(part(s.ring([(19.6, -13.4)] + [(19.6 - 9 * math.cos(math.radians(a)), -13.4 + 10 * math.sin(math.radians(a))) for a in range(0, 91, 10)]), 12.5, 14.8))
    p.append(part(box(7.4, 11, -12.6, -7), 12.5, 15))
    # The striped front with its banner, the round windows under it, and the concrete block on the left.
    mark = ['....#######',
            '###.......#',
            '#.#######.#',
            '###....##.#',
            '#.#######.#',
            '###....##.#',
            '.##########',
            '.#.#.#.####',
            '.##########',
            '.#..#..#..#']
    return {'o': [outline], 'p': p, 'v': 28, 'g': mark}
