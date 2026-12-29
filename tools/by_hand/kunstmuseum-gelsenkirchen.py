"""Kunstmuseum Gelsenkirchen, Horster Straße 5-7, Gelsenkirchen-Buer: the listed old villa that held the city's collection from
1957, and the dark metal-clad extension by Christos Stremmenos opened in June 1984 (stadt-bauten-ruhr.tu-dortmund.de, revierpassagen.de),
joined by a glazed passage round a stepped round forecourt; a glass and stone stair tower stands at the street.

Measured: North Rhine-Westphalia's open surface model (0.5 m), 20 cm aerial and LoD2 building model. Heights are above the street:
villa eaves 11.4 m, ridge 14.6 m; galleries 10.6 m, their raised part 12.3 m, lift block 13.9 m, foyer 8.8 m, tower 9.1 m; the west
end is 5.6 m; the forecourt lies up to 1.8 m above the street. The green roof falls from 12.3 m to 9.2 m along the street end.
Photographs seen: street front, forecourt, tower, two oblique aerials. Estimated: the underside of the box that overhangs its ground
floor at the street (3 m), and the tower's open foot is not drawn. Left out: sculptures, fountain, roof plant.

Frame: h.site(0) at the record's pin, which stands on the building: `along` runs north to the street, `out` runs east.
"""
import math


def draw(h):
    s = h.site(0)
    r = s.ring

    def slope(ring, base, p, q, t):        # a part whose roof is the plane through three points (along, out, height)
        ux, uy, uz, vx, vy, vz = q[0] - p[0], q[1] - p[1], q[2] - p[2], t[0] - p[0], t[1] - p[1], t[2] - p[2]
        d = ux * vy - uy * vx
        gx, gy = (uz * vy - uy * vz) / d, (ux * vz - uz * vx) / d
        z = [p[2] + gx * (a - p[0]) + gy * (o - p[1]) for a, o in ring]
        m = h.part(r(ring), base, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
        m[5] = round(math.degrees(math.atan2(-gy, -gx)) % 360, 1)
        return m
    low = [(-37, -1.5), (-34.8, -1.9), (-33.6, -3.5), (-34, -5.4), (-35.8, -6.5), (-37.1, -12.8), (-34.1, -17.8), (-28.2, -19), (-26.1, -17.8),
           (-22.9, -1.6), (-24.5, -1.8), (-28.5, 1.8), (-35.8, 3)]
    west = [(-35.8, 3), (-28.5, 1.8), (-24.5, -1.8), (-21.6, -1.8), (-19, -.3), (-16.1, 13.2), (-17.1, 13.4), (-16.7, 15.2), (-21.9, 16.2),
            (-22.2, 14.4), (-23.5, 14.7), (-24.9, 8.2), (-33.4, 10), (-34.9, 9)]
    mid = [(-19, -.3), (-13.8, -1.4), (-11.2, -5.5), (-9.5, -6), (-6.9, -10.2), (-5.7, -10.7), (-3.2, -14.6), (.6, -14.9), (4.5, -12.1), (7, -.6),
           (8.6, 6), (-7, 10.6), (-16.3, 12.3)]
    P = [h.part(r(low), 0, 5.6),
         h.part(r(west), 0, 10.6),
         h.part(r(mid), 0, 10.6),
         h.part(r([(-16.3, 12.3), (-7, 10.6), (-2, 13.2), (-11.5, 16)]), 0, 3.9),                                   # terrace on the garden side
         h.part(r([(-13, 5.6), (-5, 5.6), (-3.8, 3.4), (-.5, 2.2), (5.4, 0), (7.7, 8.3), (22.4, 4.4), (9.6, 11.4), (-2, 13.6), (-6.6, 10.6),
                   (-7, 8.2), (-12.6, 8)]), 0, 12.3),                                                              # raised gallery
         h.part(r([(-17.6, 3), (-13.3, 2.2), (-12.6, 7.8), (-16.7, 8.7)]), 10.6, 13.9),                             # lift block and its lean-to
         slope([(-20.8, 3.5), (-17.6, 3), (-16.7, 8.7), (-20, 9.3)], 10.6, (-17.6, 3, 13.9), (-16.7, 8.7, 13.9), (-20.8, 3.5, 10.9)),
         h.part(r([(6.2, -8.4), (11.8, -7.9), (13, -2.1), (15, -.8), (7.3, .9)]), 0, 8.8),                          # foyer
         h.part(r([(9.3, -8.8), (11.8, -7.9), (14.5, -12.2), (13.1, -15.8)]), 0, 8.8),                              # passage to the villa
         h.part(r([(7.3, .9), (15, -.8), (22.1, 3.9), (22.4, 4.4), (7.7, 8.3)]), 0, 10.6)]
    P += [h.part(r([(a0, o0), (a0 + 1.6, o0 - .3), (a1 + 1.6, o1 - .3), (a1, o1)]), 10.6, 11.9)                     # strips of roof light
          for a0, o0, a1, o1 in ((-12.6, -1, -11.6, 3.8), (-9.2, -8, -6.6, 3.8), (-5.2, -11.2, -2.2, 2.2), (-.6, -13.2, 2.4, .2))]
    face1 = [(9.6, 11.4), (22.4, 4.4), (26.2, 4), (28.8, 12.9), (17.6, 16.9), (14.7, 15.1)]                         # green roof over the box
    face2 = [(26.2, 4), (33.6, 3.2), (34, 4.8), (30.6, 9.7), (28.8, 12.9)]
    P += [slope(face1, 3, (9.6, 11.4, 12.3), (22.4, 4.4, 12.3), (17.6, 16.9, 9.8)),
          slope(face2, 3, (26.2, 4, 11.7), (28.8, 12.9, 9.5), (34, 4.4, 9.4)),
          h.part(r([(11.5, 11), (22.4, 5), (32, 4.6), (28, 11.4), (17.6, 15.2), (15.2, 13.6)]), 0, 3),              # recessed ground floor
          h.part(r([(33.4, -1.9), (37.8, .8), (35.1, 5.4), (30.9, 2.4)]), 0, 9.1),                                  # street tower
          h.part(r([(10, -24.6), (22, -29), (26.7, -16.6), (14.6, -11.9)]), 0, 14.6, 3.2, 'hipped'),                # villa
          h.part(r([(9.7, -21.2), (11.5, -16.2), (13, -16.7), (11.2, -21.7)]), 0, 11.4),
          h.part(r([(12, -29.4), (17.6, -31.5), (18.9, -27.9), (13.3, -25.8)]), 0, 5.7),
          h.part(r([(11.8, -7.9), (14.5, -12.2), (19.5, -13.8), (20.3, -8), (18.6, -1), (15, -.8), (13, -2.1)]), 0, 1.8),   # forecourt, two levels
          h.part(r([(19.5, -13.8), (26, -16.3), (27.6, -8), (24.5, 0), (21.8, 3.7), (15, -.8), (18.6, -1), (20.3, -8)]), 0, .9)]
    return {
        'o': [r(low[:10] + [(-21.6, -1.8), (-19, -.3)] + mid[1:9] + [(6.2, -4), (5.3, -8.5), (9.3, -8.8), (13.1, -15.8), (11.5, -16.2), (9.7, -21.2),
                (11.1, -21.7), (10, -24.6), (13.3, -25.8), (12, -29.4), (17.6, -31.5), (18.9, -27.9), (22, -29), (26.7, -16.6), (27.6, -8),
                (24.5, 0), (22.1, 3.6), (30.9, 2.4), (33.4, -1.9), (37.8, .8), (35.1, 5.4), (34, 4.8), (28.8, 12.9), (17.6, 16.9), (9.6, 11.4),
                (-2, 13.6), (-11.5, 16), (-16.3, 12.8)] + west[6:] + [(-35.8, 3)])],
        'p': P,
        'v': 195,
        'g': ['...........',
              '.......###.',
              '......#####',
              '###...#####',
              '#.####.#.#.',
              '#.####.###.',
              '#.####.#.#.',
              '#.####.###.',
              '#.#..#.#.#.',
              '###########'],
    }
