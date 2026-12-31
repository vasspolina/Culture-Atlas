"""Randyland, 1501 Arch Street at the corner of Jacksonia Street, Pittsburgh: Randy Gilson's painted house and yard. The house is a plain,
narrow, three-storey corner building with a flat roof behind a low parapet; what makes it known is its paint, which a white model cannot show.

Measured, from the USGS laser scan of 2019 (PA_WesternPA_2_2019), in metres above the pavement at the narrow front: parapet 12.15, roof 11.75
at the front falling to 11.2 at the back, about 14.9 by 6.6 m in plan. The scan lies about 0.9 m south-east of OpenStreetMap's outline
(way 533502022), which has nearly the same size; the map was followed.
Checked against photographs of the painted corner (uncoveringpa.com, tripadvisor.de, silverstravels.blogspot.com): three storeys, flat top,
no wing; the narrow front has three windows, the long side along Jacksonia Street four.
Left out: the painted yard with its fences and arbours, the shopfront's cornice, signs, and the separate green house behind.
Seen: the two street sides and, at an angle, the plain yard side in photographs; the back only in the scan and from the air.

`along` runs east-north-east to the narrow front (bearing 76.2); `out` runs south-south-east; 0, 0 is 40.457933, -80.009745.
"""


def draw(h):
    b = 76.2
    s = h.site(b, 40.457933, -80.009745)
    part, box = h.part, s.box
    a, o, t = 7.4, 3.3, .35       # half the length, half the width, the parapet's thickness
    roof = part(box(-a + t, a - t, -o + t, o - t), 0, 11.75, .55, 'skillion')
    roof[5] = (b + 180) % 360
    p = [roof,
         part(box(-a, a, -o, -o + t), 0, 12.15), part(box(-a, a, o - t, o), 0, 12.15),
         part(box(-a, -a + t, -o + t, o - t), 0, 12.15), part(box(a - t, a, -o + t, o - t), 0, 12.15)]
    # The narrow front: two rows of three windows over the painted shop window with the door in its middle.
    mark = ['#########',
            '#########',
            '##.#.#.##',
            '##.#.#.##',
            '#########',
            '##.#.#.##',
            '##.#.#.##',
            '#########',
            '#..###..#',
            '#..#.#..#',
            '#..#.#..#']
    return {'o': [box(-a, a, -o, o)], 'p': p, 'v': 305, 'g': mark}
