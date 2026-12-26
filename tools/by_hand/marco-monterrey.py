"""Museo de Arte Contemporaneo de Monterrey (MARCO), Juan Zuazua and Padre Raymundo Jardon (Legorreta).

Plan: OpenStreetMap's outline (way 158243505); inside it, the walls, courts, sunken roofs and the two towers are placed
from an aerial photograph (Esri World Imagery) with the lean of the tall parts taken off, and from the cut-away drawing
and the street photograph on the architects' own page (legorreta.mx, "MARCO Contemporary Art Museum").

No published height was found. The heights are estimated from that street photograph, scaled by a person at the corner,
and from a view over the roofs (flickr 3683963049), measured from its horizon: the wing with the pointed corner 13 m,
the wing over the entrance and the middle 15.3 m, the tower at the north-east about 23 m, the one on the east 19 m.
The walls of the sculpture patio on the south-east, 11 m, are a guess. The dove (Juan Soriano) is about 6 m.

`along` runs with the south side, bearing 100 (a little south of east); `out` runs away from the cathedral, southward.
"""


def draw(h):
    s = h.site(100, 25.66454, -100.30979)
    part = h.part

    def holed(outer, holes, base, top):
        return [[s.ring(outer)] + [s.ring(q) for q in holes], base, top, 0, '', None, 0]

    def rect(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    west, mid = 13.0, 15.3
    p = []
    # The wing on Zuazua, with the pointed corner; behind the corner a small court open to the sky.
    court = [(-45.8, -48.2), (-36.0, -44.0), (-36.0, -36.5), (-45.6, -36.5)]
    p.append(holed([(-46.8, -50.0), (-26.6, -41.4), (-19.5, -41.4), (-19.5, 21.8), (-48.0, 22.2)], [court], 0, west))
    p += [part(s.box(-43.0, -28.0, -4.0, 7.0), west, west + 1.3),
          part(s.box(-39.0, -22.0, -22.0, -17.0), west, west + 0.8)]
    # The middle: the covered court and two long galleries, each roof sunk between its walls and barred with beams.
    pits = [rect(-13.2, 5.2, -38.3, -15.5), rect(-17.0, -12.4, -6.0, 18.5), rect(-1.5, 5.0, -4.0, 18.5)]
    p.append(holed([(-19.5, -50.0), (15.0, -50.0), (15.0, 13.5), (6.0, 13.5), (6.0, 21.5), (-19.5, 21.8)], pits, 0, mid))
    for q in pits:
        p.append(part(s.ring(q), 0, mid - 1.8))
        a0, a1, o0, o1 = q[0][0], q[1][0], q[0][1], q[2][1]
        n = 7
        for i in range(n):
            o = o0 + (i + 1) * (o1 - o0) / (n + 1)
            p.append(part(s.box(a0, a1, o - 0.45, o + 0.45), mid - 1.8, mid - 0.4))
    # The wing over the entrance: a porch on three columns, a row of openings above it, a blank wall over all.
    a0, a1, b0, b1 = -26.4, -22.4, -61.4, -41.4
    p += [part(s.ring([(a1, -61.3), (15.9, -60.5), (15.7, -50.0), (-19.5, -50.0), (-19.5, b1), (a1, b1)]), 0, mid),
          part(s.box(a0, a1, b0, -57.6), 0, 5.4),
          part(s.box(a0, a1, b0, b1), 5.4, 8.8),
          part(s.box(a0 + 1.2, a1, b0, b1), 8.8, 11.4),
          part(s.box(a0, a1, b0, b1), 11.4, mid),
          part(s.box(a0, a0 + 1.2, b0, -57.2), 8.8, 11.4)]
    for i in range(7):
        o = -55.4 + i * 1.9
        p.append(part(s.box(a0, a0 + 1.2, o - 0.35, o + 0.35), 8.8, 11.4))
    for o in (-54.0, -50.2, -46.4):
        p.append(part(s.circle(a0 + 0.9, o, 0.6, 12), 1.2, 5.4))
    # The little plaza in the corner, up its steps, and the dove.
    for k, z in ((0.0, 0.4), (1.2, 0.8), (2.4, 1.2)):
        p.append(part(s.ring([(-44.0 + k * 1.6, -48.8 + k * 0.7), (-26.6, -41.4), (-26.4, -61.0 + k), (-36.0 + k, -61.0 + k)]), 0, z))
    d = (-34.0, -50.6)
    p += [part(s.circle(d[0], d[1], 0.9, 12), 1.2, 2.8),
          part(s.circle(d[0], d[1], 1.6, 14), 2.8, 4.8),
          part(s.box(d[0] - 0.7, d[0] + 0.7, d[1] + 1.0, d[1] + 3.0), 3.2, 4.2),
          part(s.circle(d[0], d[1] - 0.5, 0.7, 12), 4.8, 7.2, 1.0, 'dome')]
    # The east side: a lower wing with a sunken plant yard, and the turned tower at the north-east corner.
    p += [holed([(15.0, -36.7), (36.7, -36.7), (38.3, -10.0), (15.0, -10.0)], [rect(16.5, 26.0, -29.5, -14.0)], 0, 12.0),
          part(s.box(16.5, 26.0, -29.5, -14.0), 0, 9.5),
          part(s.ring([(15.7, -50.0), (15.7, -52.0), (27.1, -41.1), (27.1, -36.7), (15.0, -36.7), (15.0, -50.0)]), 0, 12.0),
          part(s.ring([(15.7, -52.0), (24.7, -60.8), (35.7, -49.5), (27.1, -41.1)]), 0, 23.0),
          part(s.box(32.0, 38.6, -12.7, -3.5), 0, 19.0),
          part(s.box(15.0, 25.0, -10.0, 13.5), 0, 14.0)]
    # The sculpture patio and the narrow yard south of it, inside high walls.
    p += [part(s.ring([(38.4, -3.5), (39.2, -3.5), (40.2, 21.0), (39.4, 21.0)]), 0, 11.0),
          part(s.box(25.0, 39.4, 12.7, 13.5), 0, 11.0),
          part(s.ring([(6.0, 20.7), (40.2, 20.2), (40.2, 21.0), (6.0, 21.5)]), 0, 11.0)]
    outline = [(-46.8, -50.0), (-26.6, -41.4), (-26.4, -61.4), (15.9, -60.5), (15.7, -52.0), (24.7, -60.8), (35.7, -49.5), (27.1, -41.1),
               (27.1, -36.7), (36.7, -36.7), (40.2, 21.0), (-48.0, 22.2)]
    # Its mark: the dove between the two blank walls, the row of openings and the porch on the left.
    mark = ['###.......#',
            '####.....##',
            '####..#..##',
            '#.#.#.#.###',
            '#####.#.###',
            '######.####',
            '######.####',
            '#.#.#.#.###',
            '#.#.#.#.###']
    # From the corner of the square, north-west of the museum, across the little plaza.
    return {'o': [s.ring(outline)], 'p': p, 'v': 140, 'g': mark}
