"""Museum für Kunst und Kulturgeschichte, Dortmund, Hansastraße 3: the former savings bank by Hugo Steinbach (1922-24), the museum
since 1983 (dortmund.de): a rusticated block round a glass-roofed rotunda, with a curved recess and a round stone porch at the corner.

Measured: North Rhine-Westphalia's open surface model (0.5 m), 20 cm aerial and LoD2 building model (outline). Heights are above
Hansastraße: wall top 24.3 m, roof ridges 31.6 m, inner eaves 27.4 m, porch 11.4 m, court roof 19.1 m, glass roof 16.6 to 19.8 m.
Photographs seen: the porch corner, the long street side, the other corner by day and by night, the glass roof from inside.
Estimated: how the inner roof slopes meet round the rotunda. Left out: porch piers, roof windows, roof plant. The office building
that continues the block behind is another building.

Frame: h.site(73) at the record's pin, which stands on the building: `along` runs east-north-east, `out` runs south-south-east.
"""
import math


def draw(h):
    A = 73
    s = h.site(A)
    b, r = s.box, s.ring

    def slope(ring, base, p, q, t):        # a part whose roof is the plane through three points (along, out, height)
        ux, uy, uz, vx, vy, vz = q[0] - p[0], q[1] - p[1], q[2] - p[2], t[0] - p[0], t[1] - p[1], t[2] - p[2]
        d = ux * vy - uy * vx
        gx, gy = (uz * vy - uy * vz) / d, (ux * vz - uz * vx) / d
        z = [p[2] + gx * (a - p[0]) + gy * (o - p[1]) for a, o in ring]
        m = h.part(r(ring), base, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
        m[5] = round((A + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        return m

    def ray(c, rad, deg):
        return (round(c[0] + rad * math.cos(math.radians(deg)), 2), round(c[1] + rad * math.sin(math.radians(deg)), 2))
    C = (.5, -5.2)                                                               # middle of the rotunda
    recess = [ray((21.5, 20), 11.6, d) for d in range(192, 268, 8)]              # curved recess, from the long front to Hansastraße
    left = [(-17.5, -24.9), (-18.2, -15), (-19.6, -8), (-19.5, 0), (-19.8, 4.7), (-17, 7.5), (-16.2, 10.3)]
    right = [(20.9, 8.6), (20.6, 0), (21, -7), (19, -14), (18.6, -26.3)]
    court = [(8.9, -27.9), (8.9, -5.2)] + [ray(C, 8.4, d) for d in range(20, 180, 20)] + [(-7.8, -5.2), (-7.8, -24.9)]
    L0, L1, F, R1, R0 = (-12, -19), (-12, 3), (8.5, 9.3), (13, 4.5), (13, -26.3)  # ridge
    T, W = 31.6, 24.3
    P = [h.part(r(left + recess + right + court), 0, W),
         slope([(-17.6, -19), (-18.9, -8), (-19, 4.5), (-16.6, 8), L1, L0], 23, (-18.6, 0, W), (-18.6, 5, W), (*L1, T)),
         slope([(-16.6, 8), (-15.8, 10.1), (9.6, 17), F, L1], 23, (-16, 10.1, W), (9.6, 17.2, W), (*L1, T)),
         slope([F, (9.8, 16.2), (11.7, 13.6), (14.1, 11), (17.4, 9), R1], 23, (*F, T), (*R1, T), (13.2, 12, 24.7)),
         slope([R1, (17.4, 9), (20, 7.5), (20.2, -7), (18.4, -15), (18.2, -26.3), R0], 23, (19.7, 0, W), (19.7, 5, W), (*R1, T)),
         slope([L0, L1, (-12, -5.2), (-7.8, -5.2), (-7.8, -19)], 16, (-12, 0, T), (-12, 5, T), (-7.8, 0, 27.6)),
         slope([R0, (13, -5.2), (8.9, -5.2), (8.9, -26.3)], 16, (13, 0, T), (13, 5, T), (8.9, 0, 27.6)),
         h.part(r([(-12, -5.2), L1, F, R1, (13, -5.2)] + [ray(C, 12.5, d) for d in range(0, 181, 20)]), 24, 31.4)]    # flat crescent
    for d in range(0, 180, 20):                                                  # roof round the rotunda
        i0, i1, e0, e1 = ray(C, 8.3, d), ray(C, 8.3, d + 20), ray(C, 12.5, d), ray(C, 12.5, d + 20)
        P.append(slope([i0, i1, e1, e0], 16, (*i0, 27.4), (*i1, 27.4), (*e0, 31.4)))
    P += [h.part(b(-15, -6.9, -24.9, -19), 24, 27.2),                            # flat ends at the back
          h.part(b(8.9, 14.9, -26.6, -20.3), 16, 30.2),
          h.part(r([(-7.8, -24.9), (-6.8, -29.5), (8.9, -28.2), (8.9, -14.5), (.5, -8), (-7.8, -16)]), 0, 19.1),     # court roof
          h.part(s.circle(*C, 8.6), 0, 19.8, 3.2, 'cone'),                       # glass roof
          h.part(s.circle(15.7, 13.4, 5.6), 0, 11.4),                           # porch
          h.part(r(recess + [(21, 10.8), (15.7, 13.4), (11.8, 17.4)]), 0, 11.4)]
    porch = [ray((15.7, 13.4), 5.6, d) for d in range(140, -50, -15)]
    return {
        'o': [r(left + porch + right + [(13, -26.8), (13, -27.9), (-6.8, -29.5), (-6.8, -24.9)])],
        'p': P,
        'v': 300,
        'g': ['...#####...',
              '.#########.',
              '##.......##',
              '###.#.#.###',
              '###.#.#.###',
              '##.......##',
              '#.#######.#',
              '#.#.#.#.#.#',
              '#.#######.#',
              '#.#.#.#.#.#',
              '###.#.#.###'],
    }
