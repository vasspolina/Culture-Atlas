"""Museo de Arte Moderno de Bogotá (MAMBO), Calle 24 No. 6-00, beside Calle 26 and the Parque Bicentenario
(Rogelio Salmona, designed and built 1978-1985; his larger second stage was never built).

Sources: OpenStreetMap's outline of the museum (way 680417633, "MAMBO"), which Esri World Imagery shows to be right;
the drone views on Wikimedia Commons ("Vista aérea Bogotá - 25 - MAMBO.jpg", straight down, and "- 26 -", from the
west over the parking lot), "MAMBO Norte.jpg" and the entrance photograph in the English Wikipedia article.
Published: four floors joined by a central stair, about 5,000 m2, exposed brick, overhead skylights.
Estimated from the photographs: a closed brick block about 15.5 m to the parapet, a lower roof band of about 12 m on
the east and south edges, a recessed, dark-glazed top storey to about 18.5 m in the middle of the roof, and on it a
glazed gabled skylight about 16 by 6 m set askew to the block, to about 20.5 m; brick stair towers on the west front and at the south end,
two stacked bay windows on the north side and a small bay on the east side.
The plan is a trapezoid, about 33 m along its long sides and 22 to 26 m across.
`along` runs up the west front (facing the parking lot) from the south corner to the north corner, bearing 29;
`out` runs east, across the block, toward the Calle 26 side and the Transmilenio station.
"""
import math


def draw(h):
    lat0, lon0 = 4.610333, -74.069316          # middle of the mapped outline
    s = h.site(29, lat0, lon0)
    part = h.part
    # The mapped corners, in metres east and north of the middle: north, south-west, south, east.
    corners = [(-1.9, 16.2), (-18.0, -12.7), (1.1, -23.3), (20.8, 3.6)]
    ll = [[round(lon0 + e / s.k, 6), round(lat0 + n / 111320, 6)] for e, n in corners]
    o = ll + [ll[0]]
    # The frame from the south-west corner: along/out of each corner.
    B = s.of(ll[1])
    def at(a, b):
        return (B[0] + a, B[1] + b)
    def box(a0, a1, o0, o1):
        return s.box(B[0] + a0, B[0] + a1, B[1] + o0, B[1] + o1)
    p = []
    # The whole block to the lower roof band.
    p.append(part(o, 0, 12.0))
    # The main brick block, to the parapet, leaving the lower band on the south and east edges.
    p.append(part(box(4.0, 33.0, 0.0, 20.5), 12.0, 15.5))
    # A brick stair tower on the west front, rising past the parapet.
    p.append(part(box(20.0, 25.0, 0.0, 4.0), 0, 17.0))
    # A second, lower tower at the north corner (the entrance side's stepped piers).
    p.append(part(box(28.5, 33.0, 0.0, 4.5), 0, 16.5))
    # The south end, where the entrance is reached up steps: brick piers rising in steps past the lower band.
    p.append(part(box(0.0, 4.0, 6.0, 11.0), 0, 16.5))
    p.append(part(box(0.0, 3.5, 14.0, 18.0), 0, 15.0))
    # Two bay windows stacked on the north side, toward the park promenade (the drone view from the west).
    p.append(part(box(33.0, 34.4, 8.0, 11.5), 3.5, 6.5))
    p.append(part(box(33.0, 34.4, 8.0, 11.5), 8.0, 11.0))
    # The small projecting bay on the east side (seen in the view from straight down).
    p.append(part(box(14.0, 20.0, 22.5, 26.0), 0, 11.0))
    # The recessed top storey, dark glass behind the parapet.
    p.append(part(box(7.0, 30.0, 4.0, 18.5), 15.5, 18.5))
    # The glazed skylight on it, askew to the block, as a gabled glass ridge.
    ca, co = at(18.5, 11.0)
    t = math.radians(71)                          # its long axis, 71 degrees from `along` (bearing about 100)
    ux, uy = math.cos(t), math.sin(t)
    vx, vy = -uy, ux
    L, W = 8.0, 3.0
    sky = s.ring([(ca + dx * L * ux + dy * W * vx, co + dx * L * uy + dy * W * vy)
                  for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    p.append(part(sky, 18.5, 20.5, 2.0, 'gabled'))
    # Its mark: the brick block, its towers and the glass ridge on the recessed top storey.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '#####.#####',
            '###########',
            '#.###.##.##',
            '###########',
            '##.#.##.#.#',
            '###########',
            '###########']
    # Seen from the parking lot to the west-north-west, as in the drone view: the long west front and the north side.
    return {'o': [o], 'p': p, 'v': 130, 'g': mark}
