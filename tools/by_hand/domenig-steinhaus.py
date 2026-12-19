"""Domenig Steinhaus, Uferweg 31, Steindorf am Ossiacher See (Guenther Domenig, built 1982-2008).

From OpenStreetMap's footprint (way 151692618, traced from basemap.at, about 500 m2: a western body and a narrow
eastern strip running from the road at the north down to a point at the south), an aerial view that matches it, the
German Wikipedia article (five storeys, two of them below ground; about 3500 m3; an east half and a west half split by
a steel-and-glass "cube" and the "ravine") and ten photographs on Wikimedia Commons (category "Steinhaus Domenig": the
east front from the lawn, "Domenig Steinhaus.jpg", "Steindorf Steinhaus1.jpg", "Steindorf Steinhaus3.jpg", "...Uferweg
31 Steinhaus 20042016 1680.jpg"; the south side, "Domenig Steinhaus süd.jpg"; the shattered steel crown from the west,
"...1670.jpg"; the north court with the cantilevered concrete block, "Domenig guenther steindorf ossiacher see 8.jpg",
"Steinhaus - domenig - c.cossa.jpg", "Steinhaus Steindorf.jpg"; the north-east corner over the garage, "Steinhaus
(Steindorf am Ossiacher See).JPG"). No height is published: all heights are estimates scaled from the east
photographs, taking the flat-topped concrete block south of the steel wedge as about 9 m. The tall steel-clad wedge
reaches about 13 m, the steel crown over the western body 12.5 m, the cantilevered block over the north court runs
from about 6.5 m to 10.5 m, the bridge-ramp along the east side climbs from the ground at the southern point to about
6 m. The pieces of the crown are tilted and turned in reality; here they are boxes turned at angles and stacked, their
extent read from the aerial view. The glass box at the south of the western body is the square glass roof in the
aerial view (about 9 by 10 m); its height (7 m) is estimated from the south and west photographs. The sail canopy and
the "black hill" south of the house are left out. `along` runs north, `out` runs east, both in metres from the pin,
which stands on the house.
"""
import math


def draw(h):
    s = h.site(0, 46.695819, 14.005571)
    part = h.part

    def ring(pts):                      # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def turned(ce, cn, w, d, deg):      # a w (east) by d (north) box about (ce, cn), turned deg clockwise
        a = math.radians(deg)
        c, si = math.cos(a), math.sin(a)
        pts = []
        for x, y in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)):
            pts.append((ce + x * c + y * si, cn - x * si + y * c))
        return ring(pts)

    p = []
    # The western body: a concrete ground storey under the crown, on OpenStreetMap's western outline.
    west = [(1.8, 10.6), (-6.2, 12.4), (-7.9, 4.6), (-6.7, -3.2), (-4.2, -6.0), (-1.3, -7.0), (2.5, -6.5), (2.5, 10.4)]
    p.append(part(ring(west), 0, 4.2))
    # The low concrete planter walls stepping out on the west side.
    p.append(part(ring([(-7.6, 4.0), (-6.6, -2.8), (-4.4, -5.2), (-3.6, -1.0), (-5.2, 4.0)]), 0, 5.5))
    # The steel crown: faceted boxes turned against each other, flaring outward as they rise.
    p.append(part(turned(-2.6, 3.2, 8.6, 9.0, 12), 4.2, 7.0))
    p.append(part(turned(-3.4, 1.2, 7.4, 6.0, -18), 6.0, 8.6, 1.2, 'skillion'))
    p.append(part(turned(-1.8, 5.6, 7.0, 6.2, 28), 7.0, 9.8))
    p.append(part(turned(-4.6, 7.4, 4.6, 4.0, -8), 7.4, 10.2, 1.4, 'skillion'))
    p.append(part(turned(-2.2, 2.4, 5.6, 4.4, -35), 8.6, 10.8))
    p.append(part(turned(-1.0, 4.6, 4.4, 3.6, 20), 9.8, 12.5, 1.6, 'skillion'))
    p.append(part(turned(-5.0, -0.6, 3.6, 3.0, 40), 8.6, 10.6, 1.0, 'skillion'))
    # The glass box at the south end of the western body.
    p.append(part(ring([(-1.3, -7.0), (7.4, -8.6), (4.7, -18.5), (-3.7, -14.8)]), 0, 7.0))
    # The middle: the flat-topped concrete block, with a small glass lantern on its roof.
    p.append(part(box(0.5, 10.0, -7.5, 1.0), 0, 9.0))
    p.append(part(box(1.2, 4.0, -4.0, -1.0), 9.0, 10.8))
    # The lower steel shield and the tall steel wedge in front of the glazed stair.
    p.append(part(ring([(4.2, -1.5), (9.6, -1.0), (9.0, 3.4), (4.6, 3.6)]), 0, 9.6, 1.4, 'skillion'))
    p.append(part(ring([(1.0, 0.0), (7.6, 0.6), (7.0, 7.8), (0.6, 7.2)]), 0, 13.0, 2.2, 'skillion'))
    # Lower concrete pieces with tilted glass to the north of the wedge.
    p.append(part(ring([(5.4, 3.3), (8.2, 4.4), (8.9, 10.0), (4.6, 10.4)]), 0, 6.2))
    # The cantilevered concrete block, on a lower support, reaching north over the court and the garage.
    p.append(part(box(3.2, 8.4, 6.0, 11.0), 0, 6.5))
    p.append(part(turned(5.8, 12.2, 6.4, 12.0, 8), 6.5, 10.5))
    # The garage band at the north tip of the eastern strip.
    p.append(part(ring([(7.6, 21.7), (12.9, 20.8), (8.9, 10.0), (4.6, 10.4), (3.4, 12.0)]), 0, 3.6))
    # The ramp and bridge down the east side, from the roof terrace to the ground at the southern point.
    tip, mid, top = (12.5, -25.4), (10.5, -14.0), (10.0, -7.5)
    n = 8
    for i in range(n):
        f0, f1 = i / n, (i + 1) / n
        def edge(f):
            if f < 0.6:
                g = f / 0.6
                return tip[0] + (mid[0] - tip[0]) * g, tip[1] + (mid[1] - tip[1]) * g
            g = (f - 0.6) / 0.4
            return mid[0] + (top[0] - mid[0]) * g, mid[1] + (top[1] - mid[1]) * g
        (ea, na), (eb, nb) = edge(f0), edge(f1)
        wa, wb = 0.4 + 3.4 * f0, 0.4 + 3.4 * f1
        z = 6.0 * (i + 1) / n
        p.append(part(ring([(ea, na), (eb, nb), (eb - wb, nb), (ea - wa, na)]), 0, round(z, 2)))
    # The railing posts of the bridge where it leaves the roof terrace.
    p.append(part(box(9.4, 9.8, -8.5, -7.5), 6.0, 7.1))

    o = [[14.0056699, 46.6960135], [14.0057397, 46.6960062], [14.005688, 46.6959091], [14.0056778, 46.6958584],
         [14.0056417, 46.6958489], [14.0057014, 46.6957758], [14.0057088, 46.695693], [14.0057343, 46.6955904],
         [14.0056324, 46.6956529], [14.0055224, 46.6956861], [14.0055546, 46.695756], [14.0055157, 46.6957648],
         [14.0054828, 46.6957902], [14.0054681, 46.6958602], [14.0054902, 46.6959307], [14.0055948, 46.6959142],
         [14.0056699, 46.6960135]]
    # Its mark: the east front, the ramp rising from the left, the concrete block, the tall steel wedge, the
    # cantilevered block on the right.
    mark = ['.....##....',
            '....###....',
            '....###.###',
            '..#####.###',
            '..######.#.',
            '.#########.',
            '###########']
    # Seen from the lawn to the east-north-east, as most photographs show it: the steel wedge and the block.
    return {'o': [o], 'p': p, 'v': 250, 'g': mark}
