"""Museo Carlo Bilotti, the Aranciera (orangery) of Villa Borghese, Viale Fiorello La Guardia, Rome: enlarged for Marcantonio IV Borghese in the late 18th
century, wrecked by shelling in 1849, rebuilt as an orangery, a museum since 2006. A two-storey hall with its end to the road and a columned porch on the
lawn, a wing with a great arched window in its gable, a raised terrace behind a tall wall, and lower rooms at the back, where the ground is higher.

Measured: the outlines and the heights of eaves and walls, the City of Rome's building volumes (2020), above the road (42.64 m above sea): hall 12.78,
terrace wall 7.45, back rooms 11.1, north-west room 14.3; roof forms, the Lazio region's aerials of 2017 and 2020.
Worked out from photographs with those as the scale: porch 5.4 m wide and 5.2 high.
Estimated: roof slopes; the place of the pedimented entrance on the park side (known from one photograph, about 6.7 m wide), set where the aerial shows a break in
the roof line. The ground behind stands about 6.5 m above the road; zero here is the road.

Frame: h.site(44, 41.91336389, 12.48338889): `along` runs north-east, away from the road; `out` runs south-east, to the lawn.
"""
from math import atan2, degrees


def draw(h):
    B = 44
    s = h.site(B, 41.91336389, 12.48338889)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = h.part(s.ring([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + degrees(atan2(ny, nx))) % 360
        return q

    E, R = 12.78, 14.5
    # hall: brick foot, plastered floor above, cornice
    p = [b(-17.6, 8.8, -.4, 9.2, 0, 5.8), b(-17, 8.8, .2, 8.7, 5.8, 12), b(-17.7, 9.4, -.5, 9.4, 12, E)]
    # wing
    p += [r([(4.1, 8.7), (6.2, 24.9), (12.4, 24), (9, -.2), (4.1, -.2)], 0, 12.3), r([(3.5, 9.1), (5.7, 25), (12.9, 24.1), (9.4, -.4), (3.5, -.4)], 12.3, E)]
    # the roof of both: hipped to the road, gabled to the lawn
    p += [face((-17.7, -.5, E), (-17.7, 9.4, E), (-12.8, 4.5, R)), face((-17.7, -.5, E), (9.4, -.4, E), (6.3, 4.5, R), (-12.8, 4.5, R)),
          face((-17.7, 9.4, E), (3.5, 9.4, E), (6.3, 4.5, R), (-12.8, 4.5, R)),
          face((3.5, 9.1, E), (5.7, 25, E), (9.3, 24.6, R), (6.3, 4.5, R)), face((9.4, -.4, E), (12.9, 24.1, E), (9.3, 24.6, R), (6.3, 4.5, R))]
    # porch: four columns, terrace on top
    p += [b(-7.2, -1.8, 9.2, 12, 0, .4), b(-7.2, -1.8, 9.2, 12, 4.4, 5.2)]
    p += [h.part(s.circle(a, 11.5, .3, 10), .4, 4.4) for a in (-6.8, -5.9, -3.1, -2.2)]
    # raised terrace and its wall
    p += [r([(-17, -.4), (0, -.4), (-1.7, -15.4), (-2.2, -19.7), (-11.6, -19.9), (-11.7, -23.7), (-17.4, -21.2)], 0, 6.8),
          r([(-17, -.4), (-17.4, -21.2), (-16.8, -21.4), (-16.4, -.4)], 6.8, 7.45), r([(-17.4, -21.2), (-11.7, -23.7), (-11.7, -23), (-16.8, -20.8)], 6.8, 7.45)]
    # north-west room, flat roof
    p += [r([(2.7, -16.5), (-1.7, -15.4), (-2.2, -19.7), (-11.6, -19.9), (-11.7, -23.7), (.5, -29.1)], 0, 14.3)]
    # back rooms under a tiled roof, and the pedimented park entrance
    p += [r([(9.4, -.4), (.1, -.4), (-1.7, -15.4), (2.7, -16.5), (7, -17.3)], 0, 11.1),
          face((.1, -.4, 11.1), (-1.7, -15.4, 11.1), (2.6, -16.4, 12.4), (4.7, -.4, 12.4)), face((9.4, -.4, 11.1), (7, -17.3, 11.1), (2.6, -16.4, 12.4), (4.7, -.4, 12.4)),
          b(5, 10.6, -8.2, -1.5, 0, 11.7), face((5, -8.6, 11.7), (10.8, -8.6, 11.7), (10.8, -4.85, 13), (5, -4.85, 13)),
          face((5, -1.1, 11.7), (10.8, -1.1, 11.7), (10.8, -4.85, 13), (5, -4.85, 13))]
    return {
        'o': [s.ring([(-17.6, -.4), (-17.6, 9.2), (-7.2, 9.2), (-7.2, 12), (-1.8, 12), (-1.8, 9.2), (4.1, 9.2), (6.2, 24.9), (12.4, 24), (9.2, -1.5), (10.6, -1.5), (10.6, -8.2),
                      (8.3, -8.2), (7, -17.3), (2.7, -16.5), (.5, -29.1), (-11.7, -23.7), (-17.4, -21.2), (-17, -.4)])],
        'p': p,
        'v': 5,
        'g': ['####.......',
              '######....#',
              '#.#.#.#.###',
              '#.#.#.#.#.#',
              '#######.###',
              '#######.#.#',
              '#.#.###.###',
              '###.#.#.#.#',
              '###.#.#.###'],
    }
