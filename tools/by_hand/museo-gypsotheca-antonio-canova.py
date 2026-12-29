"""Museo Gypsotheca Antonio Canova, Possagno: the long plaster-cast hall with its apse, the concrete wing by Carlo Scarpa along its west side (a tall
cube and a low tapering gallery stepping down), the open loggia, and round a garden court the three-storey birth house on the street with its square
tower and the low stable wing.

Plan measured: Regione Veneto's building outlines, moved 3 m south to agree with the region's own map sheet and its 2021 aerial; same layout as
OpenStreetMap. No surveyed height exists here. Heights scaled: the camera of the museum's own photograph over the court was found from nine corners of the
plan, and it gives a visitor in the court 1.65 m. They count from the court: hall eaves 9.4, ridge 12.1; birth house 8.2 and 11; tower 13.3 and
15.3; loggia 3.4; Scarpa's cube 9.
Estimated: the height of the apse, the steps of the low gallery (from photographs at eye level), the far end of the stable wing; the street is taken
as level with the court. The ground falls away behind the stable wing, whose outer walls are taller than drawn.
Left out: the town hall next door, the pond, stairs and garden walls.

`along` runs across the hall toward the east (70 degrees), `out` down its length to the south, away from the street.
"""
import math


def draw(h):
    B = 70
    s = h.site(B, 45.8542, 11.8815)
    r, b = s.ring, s.box
    p = []

    def lean(quad, eave, top):
        """A single slope: the first side is the eaves, the third the ridge."""
        (a0, o0), (a1, o1), (a2, o2), (a3, o3) = quad
        ux, uy = a1 - a0, o1 - o0
        na, no = uy, -ux
        if na * (a0 - a3) + no * (o0 - o3) < 0:
            na, no = -na, -no
        q = h.part(r(quad), 0, top, round(top - eave, 1), 'skillion')
        q[5] = (B + math.degrees(math.atan2(no, na))) % 360
        p.append(q)

    # cast hall and apse
    hall = [(-11, -13.7), (2, -13.7), (2, 19.7), (-11, 19.7)]
    p.append(h.part(r(hall), 0, 12.1, 2.7, 'gabled'))
    apse = s.arc(-4.5, 19.7, 0, 4.2, 0, 180, 14)
    p.append(h.part(apse, 0, 8.4))
    # Scarpa's wing: cube, with the glass corner cut in above, and the gallery in three steps
    p += [h.part(r(b_), z0, z1) for b_, z0, z1 in (
        ([(-22.4, -17.5), (-16, -17.5), (-16, -10), (-22.4, -10)], 0, 5.2),
        ([(-20.8, -17.5), (-16, -17.5), (-16, -10), (-22.4, -10), (-22.4, -15.9), (-20.8, -15.9)], 5.2, 9),
        ([(-16, -17.5), (-11, -17.5), (-11, -5), (-15.6, -5), (-16, -10)], 0, 4.9),
        ([(-15.6, -5), (-11, -5), (-11, 4.6), (-14.9, 4.6)], 0, 4.2),
        ([(-14.9, 4.6), (-11, 4.6), (-11, 7.4), (-14.6, 7.4)], 0, 3.6))]
    # rooms north of it, the loggia and the higher room beside the hall
    p.append(h.part(b(-23, -16.3, -26.5, -17.5), 0, 7.6, 2.1, 'gabled'))
    p.append(h.part(b(-16.3, -5.2, -21.4, -17.5), 0, 3.6))
    for o0, o1 in ((-27.2, -26.8), (-23.6, -23.2), (-31.6, -31.2)):
        p.append(h.part(b(1.2, 1.7, o0, o1), 0, 3.1))
    p.append(h.part(b(-5.2, -4.6, -31.7, -20.9), 0, 3.1))
    p.append(h.part(b(-5.2, 1.9, -31.7, -20.9), 3.1, 4.7, 1.3, 'gabled'))
    p.append(h.part(b(-5.2, 1.9, -20.9, -13.7), 0, 3.4))
    p.append(h.part(b(-5.2, 1, -20.9, -13.7), 3.4, 7.5, 2.3, 'hipped'))
    # birth house: two slopes, bent a little with the street
    st, ri, co = [(-12.6, -43.4), (3, -42.2), (24.2, -42.4)], [(-12.6, -37.6), (3, -37), (24.2, -37.7)], [(-12.6, -31.7), (3, -31.7), (24.2, -33.1)]
    for i in (0, 1):
        lean([st[i], st[i + 1], ri[i + 1], ri[i]], 8.2, 11)
        lean([co[i], co[i + 1], ri[i + 1], ri[i]], 8.2, 11)
    tower = b(24.2, 32.4, -42.6, -33.4)
    p.append(h.part(tower, 0, 15.3, 2, 'pyramidal'))
    # stable wing
    lean([(32.6, -33.4), (35.2, -21), (28.4, -20), (25.9, -33.4)], 1.3, 3.2)
    mid = [(28.4, -20), (35.2, -21), (37.4, -13), (30, -10.4)]
    p.append(h.part(r(mid), 0, 4.8, 1.6, 'hipped'))
    end = [(30, -10.4), (42.4, -14.5), (45.5, -7.2), (33.2, -2.6)]
    p.append(h.part(r(end), 0, 7.2, 2.4, 'gabled'))
    return {'o': [r(hall), apse, r(st + co[::-1]), tower, b(-23, -16, -26.5, -10), b(-5.2, 1.9, -31.7, -13.7),
                  r([(-16, -17.5), (-11, -17.5), (-11, 7.4), (-14.6, 7.4)]), r([(25.9, -33.4), (32.6, -33.4), (37.4, -13), (42.4, -14.5), (45.5, -7.2), (33.2, -2.6), (30, -10.4)])],
            'p': p, 'v': 235,
            'g': ['.......##..',
                  '########...',
                  '########...',
                  '##.#...##..',
                  '##.#...##..',
                  '#####...###',
                  '.####....##',
                  '..###......',
                  '..###......',
                  '..###......',
                  '...#.......']}
