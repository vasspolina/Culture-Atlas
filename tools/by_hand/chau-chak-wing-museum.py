"""Chau Chak Wing Museum, University Place, University of Sydney (Johnson Pilton Walker; opened November 2020).

From the university's drone photograph from the south-west and its view across the forecourt (sydney.edu.au/museum), the
architects' photographs from the Quadrangle, from the east and of the overhang (jpw.com.au), and Esri's aerial image:
one windowless concrete box, 52 by 35 m, that stands over a smaller sandstone and glass storey and reaches far out over
the lawn at its east end; a long strip window in the west face and one in the south face; on the flat roof a glazed
skylight, a sunken plant court and fields of solar panels.

Measured: the box's outline, from OpenStreetMap, and the roof's layout, from the aerial image. Estimated from the
photographs, scaled on the box's 35 m end: the box 10 m high, its underside 4 m above the forecourt. The ground falls
to the east, where the gap under the box is nearer 6 m; the drawing keeps the forecourt's level all round. How far the
lower storey stands back (about 3.5 m west and south, 13 m east) is estimated too.
`along` runs east with the long south side, `out` runs south; both from OpenStreetMap's point for the museum.
"""


def draw(h):
    s = h.site(82.2, -33.8852882, 151.190496)
    part = h.part
    A0, A1, N, S = -26.0, 25.8, -19.0, 15.8      # the box
    LOW, TOP = 4.0, 14.0
    p = []
    # The storey under the box: glass set back from the forecourt and the south side, deeper at the east end.
    p.append(part(s.ring([(-22.5, N + .3), (20, N + .3), (20, -6), (13, -6), (13, 12), (-22.5, 12)]), 0, LOW))
    # The sandstone block at its north-west corner, which comes out past the box, and the low one on the north side.
    p.append(part(s.ring([(-29.7, -17.3), (-22.5, -17.3), (-22.5, -6.7), (-29.7, -6.7)]), 0, 3.7))
    p.append(part(s.ring([(4.7, N + .3), (4.7, -20.6), (19.2, -22), (19.2, N + .3)]), 0, 3.7))
    # The terrace under the overhang.
    p.append(part(s.box(13, 27.5, -15, 9), 0, .6))
    p.append(part(s.box(16.5, 22.5, 4, 8), .6, 1.7))
    # The box: below the strip windows, the band with the two windows set in, and above them.
    p.append(part(s.box(A0, A1, N, S), LOW, 6.0))
    p.append(part(s.ring([(A0, N), (A1, N), (A1, S), (2, S), (2, S - .6), (-24.3, S - .6), (-24.3, S), (A0, S),
                          (A0, 5.3), (A0 + .6, 5.3), (A0 + .6, -9.3), (A0, -9.3)]), 6.0, 7.3))
    p.append(part(s.box(A0, A1, N, S), 7.3, 12.4))
    # The top of the box, open over the plant court at the north-west corner.
    roof = part(s.box(A0, A1, N, S), 12.4, TOP)
    roof[0].append(s.box(A0 + 1.2, A0 + 8, N + 2, N + 11.5))
    p.append(roof)
    # The skylight: a low glazed wedge, highest at its east end.
    p.append([[s.box(A0 + 13, A0 + 34, N + 14.3, N + 22.5)], TOP, 15.5, 1.1, 'skillion', 262.2, 0])
    # The solar panels, in six fields.
    for a0, a1, d0, d1 in ((36.5, 49, 3, 28), (12.6, 21, 5, 12), (24.5, 34, 5, 12), (12.5, 22, 24.5, 31), (24, 34, 24.5, 31),
                           (2.5, 9, 17, 30)):
        p.append(part(s.box(A0 + a0, A0 + a1, N + d0, N + d1), TOP, TOP + .35))
    o = s.ring([(A0, N), (4.7, N), (4.7, -20.6), (19.2, -22), (19.2, N), (A1, N), (A1, S), (A0, S), (A0, -6.7),
                (-29.7, -6.7), (-29.7, -17.3), (A0, -17.3)])
    mark = ['###########',
            '###########',
            '###########',
            '##....#####',
            '###########',
            '.######....',
            '.######....']
    # From the south-west, across the forecourt, as in the drone photograph and the view from the Quadrangle.
    return {'o': [o], 'p': p, 'v': 52, 'g': mark}
