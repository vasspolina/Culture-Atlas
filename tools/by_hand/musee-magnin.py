"""Musee Magnin, 4 rue des Bons-Enfants, Dijon: the Hotel Lantin, a 17th-century town house round a paved court.

A tall front range on the narrow street and two tall wings with steep slate roofs enclose the court; the far side is a lower
range of two storeys, four bays wide, with arches and round windows; the lower part of the north-west side carries a glazed gallery.

Sources: a photograph of the court (lebonbon.fr, looking from the front range), the ministry's 1944 record, OpenStreetMap, IGN aerial and
LiDAR HD. Measured: outline and court; front range 16 m at the ridge, 12.7 at the eaves; wings 16.5 and 15.6; the court range
8.4 at the eaves, 11.2 at its back wall. Estimated: the glazed gallery. No photograph of the street front was found, so it is a plain wall.
The map joins the house to the zinc-roofed building north-west of it; that one is left out, as the aerial shows it apart,
and so are the small roofs behind the wings.

Frame: h.site(310.5) at 47.32086, 5.04214: `along` runs north-west with the street, `out` north-east to the street, in metres.
"""


def draw(h):
    b = 310.5
    s = h.site(b, 47.32086, 5.04214)
    P, x, r = h.part, s.box, s.ring

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q
    p = [
        P(x(-11, 13.7, 4.9, 12.5), 0, 16.1, 3.4, 'hipped'),
        P(x(-11, -4.9, -5.6, 8.7), 0, 15.6, 3.4, 'gabled'),
        P(x(5.3, 13.7, -5.3, 8.7), 0, 16.5, 4.4, 'gabled'),
        lean(r([(-9.8, -16.9), (5.7, -17.3), (5.7, -11.5), (-9.8, -11.5)]), 0, 11.2, 2.8, 90),
        lean(x(-9.8, -4.9, -11.5, -5.6), 0, 10.9, 1.8, 0),
        lean(x(5.3, 10.6, -11.5, -5.3), 0, 9.9, 1.2, 0),
        P(x(4.2, 5.3, -11.5, -5.3), 4.6, 7.8),
    ]
    return {'o': [r([(-11, 12.5), (-11, -5.6), (-9.8, -5.6), (-9.8, -16.9), (5.7, -17.3), (5.7, -11.5), (10.6, -11.5), (10.6, -5.3), (13.7, -5.3), (13.7, 12.5)])],
            'p': p, 'v': 220, 'g': [
        '###########',
        '###########',
        '#.##.##.###',
        '#.##.##.###',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '#..#...#..#',
        '#..#...#..#',
        '#..#...#..#']}
