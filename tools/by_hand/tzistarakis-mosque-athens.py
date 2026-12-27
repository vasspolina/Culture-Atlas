"""Tzistarakis Mosque on Monastiraki Square, Athens (1759), now a branch of the Museum of Modern Greek Culture: a
square domed prayer hall with an open porch of three arches and three small domes, raised on a floor of shops.

Sources: a measured plan with a 10 m scale bar, reproduced on the blog Churches in Greece (hall 12.6 x 12.9 m outside,
dome 9.6 m across inside, porch 3.6 m deep on four columns 10 m from first to last, its north side cut off at a slant);
photographs from the square, from Hadrian's Library behind it and from above (Flickr, a postcard of about 1910); and
OpenStreetMap's outline (way 729674900), which agrees with the plan to within half a metre and places it. The plan's
dimensions are measured; the heights are estimated from the postcard against the column spacing: shops 4.4 m, porch
cornice 10.8, hall eaves 11.7, drum 14.2, crown of the dome 17.6. The market stalls round the foot are left out.

`along` runs north-east, the length of the porch front; `out` runs south-east, from the porch to the mihrab wall.
0, 0 is the centre of the prayer hall.
"""
import math


def draw(h):
    s = h.site(35.7)
    A, O = s.of(s.at(0, 0))
    # centre of the hall, 10.5 m east and 1.2 m north of the pin
    e, n = 10.5, 1.2
    A, O = e * s.u[0] + n * s.u[1], e * s.v[0] + n * s.v[1]

    def ring(pts):
        return s.ring([(a + A, o + O) for a, o in pts])

    def box(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def octagon(across):
        r = across / 2 / math.cos(math.pi / 8)
        return ring([(r * math.cos(math.pi / 8 + k * math.pi / 4), r * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)])

    P = h.part
    porch = [(6.3, -6.45), (5.4, -10.05), (-5.25, -10.05), (-5.25, -6.45)]
    p = [
        # the floor of shops under hall and porch
        P(box(-6.3, 6.3, -6.45, 6.45), 0, 4.4),
        P(ring(porch), 0, 4.4),
        # the prayer hall, its eaves, the eight-sided drum and the tiled dome
        P(box(-6.3, 6.3, -6.45, 6.45), 4.4, 11.4),
        P(box(-6.6, 6.6, -6.75, 6.75), 11.4, 11.7),
        P(octagon(11.6), 11.7, 14.0),
        P(octagon(12.0), 14.0, 14.25),
        P(s.circle(A, O, 5.3), 14.25, 17.6, 3.35, 'dome'),
        # the porch roof on its arches
        P(ring([(6.3, -6.45), (5.4, -10.05), (-5.25, -10.05), (-5.25, -6.45)]), 9.9, 10.5),
        P(ring([(6.6, -6.45), (5.7, -10.35), (-5.55, -10.35), (-5.55, -6.45)]), 10.5, 10.8),
    ]
    cols = [5.0, 1.75, -1.55, -4.9]
    for c in cols:
        p.append(P(s.circle(c + A, -9.7 + O, 0.27, 10), 4.4, 8.0))
        # the arches spring from the columns: piers that widen upwards
        a0, a1 = max(c - 0.45, -5.25), min(c + 0.45, 5.4)
        p.append(P(box(a0, a1, -10.0, -9.4), 8.0, 8.9))
        a0, a1 = max(c - 0.95, -5.25), min(c + 0.95, 5.4)
        p.append(P(box(a0, a1, -10.0, -9.4), 8.9, 9.6))
    p += [
        P(box(-5.25, 5.4, -10.0, -9.4), 9.6, 9.9),
        P(ring([(5.4, -10.0), (6.3, -6.45), (5.7, -6.45), (4.8, -10.0)]), 9.3, 9.9),
        P(box(-5.25, -4.65, -10.0, -6.45), 9.3, 9.9),
    ]
    for c in (3.4, 0.1, -3.2):
        p.append(P(s.circle(c + A, -8.05 + O, 1.6, 20), 10.8, 12.3, 1.5, 'dome'))
    o = [ring([(-6.3, 6.45), (-6.3, -6.45), (-5.25, -6.45), (-5.25, -10.05), (5.4, -10.05), (6.3, -6.45), (6.3, 6.45)])]
    # The porch front: the dome on its drum over the three arches and the row of shops.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '..#.###.#..',
            '..#######..',
            '###########',
            '#..##..##.#',
            '#...#...#.#',
            '#...#...#.#',
            '###########',
            '#.##.##.###']
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
