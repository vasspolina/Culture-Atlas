"""Schaulager, Ruchfeldstrasse 19, Münchenstein near Basel (Herzog & de Meuron, 1998-2003, for the Laurenz Foundation).

Sources: the Schaulager's own architecture page (length 74 m, width 55 m, height 22 m, five levels, a polygonal plan
that follows the site, the entrance in the smooth white east facade with a small "crystalline" gatehouse), and four
photographs of the east side and its corners (M. Sullivan, Bluffton University, homepages.bluffton.edu, 2200-2209).
They show a closed pebble-concrete block; on the east, facing the bend of Ruchfeldstrasse and the tram stop, the
facade is cut away for almost its whole width and height into a white trapezoidal forecourt under the overhanging roof
slab, whose soffit slopes down towards the back wall; in front of it stands the little gabled gatehouse.
Published: 22 m height, the overall plan size (matches OpenStreetMap's footprint, way 25333686, kept as the outline).
Estimated from the photographs: the recess (about 13 m deep, its back wall about 35 m wide, the slope of its soffit
from about 15 m at the back to 22 m at the front) and the gatehouse (7 by 9 m, eaves 5 m, ridge 8.5 m).
`along` runs down the east facade from its north corner to its south corner; `out` runs into the building.
"""


def draw(h):
    o = [[7.6099419, 47.5281823], [7.6101756, 47.5288303], [7.6107946, 47.5287268], [7.6109838, 47.5282875],
         [7.6106533, 47.5280615], [7.6099419, 47.5281823]]
    ne, se = o[2], o[3]
    s = h.site(163.7, ne[1], ne[0])
    part = h.part
    L = s.of(se)[0]                       # the east facade, about 50 m
    back = [s.of(c) for c in (o[4], o[0], o[1])]   # the other corners: south-west, west, north
    # The recess: wide at the street, narrower at its back wall.
    f0, f1, b0, b1, d = 1.0, L - 1.0, 9.0, L - 7.0, 13.0
    p = []
    # The block, with the forecourt cut out of its east side, up to the roof.
    body = [(0, 0), (f0, 0), (b0, d), (b1, d), (f1, 0), (L, 0)] + back
    p.append(part(s.ring(body), 0, 22.0))
    # The soffit over the forecourt, sloping down to the back wall: stepped slices, each reaching further out.
    def wedge(o0, o1):
        def a(x, y, o_):
            return x + (y - x) * o_ / d
        return s.ring([(a(f0, b0, o0), o0), (a(f1, b1, o0), o0), (a(f1, b1, o1), o1), (a(f0, b0, o1), o1)])
    for z, o0 in ((15.0, 10.0), (17.0, 7.0), (19.0, 4.0), (20.8, 0.0)):
        p.append(part(wedge(o0, d), z, 22.0))
    # The gatehouse in front of the south part of the forecourt, its gable to the street.
    p.append(part(s.box(36, 43, 0.5, 9.5), 0, 8.5, 3.5, 'gabled'))
    mark = ['###########',
            '###.......#',
            '####......#',
            '####......#',
            '####...#..#',
            '####..###.#',
            '####..###.#',
            '###########']
    # Seen from the bend of Ruchfeldstrasse: the camera looks west-south-west into the white forecourt.
    return {'o': [o], 'p': p, 'v': 254, 'g': mark}
