"""Orlando Museum of Art, Florida: a round entrance hall under a projecting concrete ring, galleries behind it, a long bowed wall on Mills Avenue.

Measured: plan and heights come from the open USGS laser survey of 2018 (FL_Peninsular_FDEM_Orange_2018), read in this frame:
entrance ring 12.4 m, hall behind it 9.7 m, inner gallery 8.8 m, east galleries 7.0 m, ring over the bowed wall 9.8 m, glass roof
between them 7.2 m, the rooms on the north 5.9 m and on the south 8.6 m and 6.2 m. Photographs show the same roofs today. The plan
was not compared with OpenStreetMap or an aerial picture, so it may sit about a metre off the map.
Estimated from photographs: how far the two concrete rings stand out from the walls and how thick they are. The fins that carry
them are left out; a plain set-back wall stands in their place.

`along` runs east, `out` runs south; the zero is 28.5729, -81.3655. Heights are above the paving at the entrance on the west; the
ground on the avenue side lies 1 to 1.5 m lower.
"""
import math


def draw(h):
    s = h.site(90, 28.5729, -81.3655)
    p = []
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))
    box = lambda a0, a1, o0, o1, base, top: p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the entrance hall: a hall with a round end, and the ring round it
    ca, co = 7.8, 2
    turn = lambda r, d0, d1, n=30: [(ca + r * math.cos(math.radians(d0 + (d1 - d0) * k / n)), co + r * math.sin(math.radians(d0 + (d1 - d0) * k / n))) for k in range(n + 1)]
    add([(-6, -21.8), (12.6, -21.8), (12.6, -25.9), (14.4, -27.6), (25, -27.6), (25, -20.7), (20.4, -20.7), (20.4, 2)] + turn(12.6, 0, 180), 0, 9.6)
    p.append(h.part(s.arc(ca, co, 12.6, 14.3, -12, 206, 40), 0, 10.6))
    p.append(h.part(s.arc(ca, co, 12.6, 13.6, -12, 206, 40), 10.6, 11.5))
    p.append(h.part(s.arc(ca, co, 12.6, 15.6, -12, 206, 40), 11.5, 12.4))

    # north rooms, the sloping roof beside them, the inner gallery
    add([(-4.2, -48.8), (15.6, -48.8), (15.6, -21.8), (-5.9, -21.8)], 0, 5.9)
    q = h.part(s.box(15.6, 35.8, -37.3, -24.2), 0, 4.8, 1.9, 'skillion')
    q[5] = 180.0
    p.append(q)
    box(25, 35.8, -24.2, -20.7, 0, 5.9)
    box(20.4, 39.3, -20.7, -2, 0, 8.8)
    box(23, 35.8, -2, 10.8, 0, 6.4)

    # the east galleries and the bowed wall with its ring
    xa, xo = -6.4, 6
    bow = lambda r, o: (xa + math.sqrt(r * r - (o - xo) ** 2), o)
    run = lambda r, o0, o1, n=20: [bow(r, o0 + (o1 - o0) * k / n) for k in range(n + 1)]
    add([(35.8, -38), (41, -38), (45, -35.6), (47.6, -32), (48.6, -28.6), (64.6, -27.8), (64.6, -20.6)] + run(76.4, -20.6, 35.4) +
        [(62, 35.4), (62, 22.6), (49.5, 22.6), (49.5, 19.9), (38.3, 19.9), (38, 15), (35.8, 11), (35.8, -2), (39.3, -2), (39.3, -20.7), (35.8, -20.7)], 0, 7)
    for r0, r1, base, top in ((76.2, 77.8, 0, 8.1), (76.2, 77.2, 8.1, 9), (76.2, 79, 9, 9.8)):
        add(run(r1, -20.6, 35.8) + run(r0, -20.6, 35.8)[::-1], base, top)
    add([(49.5, 22.6), (62, 22.6), (62, 35), (54.5, 35), (54.5, 48.4), (41, 48.4), (41, 39.5), (32.7, 39.5), (32.7, 31), (38.3, 28.5), (38.3, 19.9), (49.5, 19.9)], 0, 6.1)
    box(54.5, 62, 35, 47, 0, 7)
    add([(32.4, 39.5), (41, 39.5), (41, 48.4), (43.4, 49), (42, 53), (39, 55.4), (32.4, 55.4)], 0, 6.9)

    # the low roofs behind the entrance, and the glass roof with sloping sides that crosses them
    add([(3.3, 14), (22.6, 5), (24, 7.5), (11, 20.5), (11, 25.5), (3.3, 25.5)], 0, 4.9)
    add([(3.3, 25.5), (11, 25.5), (11, 20.5), (24, 7.5), (31, 10.8), (35.8, 10.8), (38.3, 19.9), (38.3, 28.5), (32.7, 31), (25, 37.5), (20.5, 37.5), (14.5, 31), (3.3, 31)], 0, 3.2)
    c, d = math.cos(math.radians(-39)), math.sin(math.radians(-39))
    sky = lambda u, v: (26.2 + u * c - v * d, 22.2 + u * d + v * c)
    out, top = [sky(-11.5, -5.7), sky(11.5, -5.7), sky(11.5, 5.7), sky(-11.5, 5.7)], [sky(-8.7, -2.9), sky(8.7, -2.9), sky(8.7, 2.9), sky(-8.7, 2.9)]
    add(top, 3.2, 7.2)
    for k, way in enumerate((-90, 0, 90, 180)):
        j = (k + 1) % 4
        q = h.part(s.ring([top[k], top[j], out[j], out[k]]), 3.2, 7.2, 2.3, 'skillion')
        q[5] = float((90 - 39 + way) % 360)
        p.append(q)

    # the south rooms
    box(2.2, 3.3, 17.6, 50, 0, 5.9)
    box(3.3, 9.3, 31, 50, 0, 4.2)
    add([(9.3, 31), (14.5, 31), (20.5, 37.5), (25, 37.5), (32.7, 31), (32.7, 51.8), (19.5, 51.8), (19.5, 50), (9.3, 50)], 0, 5.3)
    box(1.6, 16.8, 50, 70.8, 0, 8.6)
    add([(16.8, 50), (19.5, 50), (19.5, 51.8), (32.4, 51.8), (32.4, 70.8), (16.8, 70.8)], 0, 6.2)

    o = s.ring([(-4.2, -48.8), (15.6, -48.8), (15.6, -37.3), (35.8, -38), (41, -38), (45, -35.6), (48.6, -28.6), (64.6, -27.8), (64.6, -20.6)] +
               run(77.8, -20.6, 35.8, 10) + [(62, 47), (54.5, 47), (54.5, 48.4), (43.4, 49), (39, 55.4), (32.4, 55.4), (32.4, 70.8), (1.6, 70.8), (1.6, 50),
               (2.2, 50), (2.2, 16)] + turn(14.3, 100, 206, 12) + [(-5.9, -21.8)])
    return {'o': [o], 'p': p, 'v': 40, 'g': [
        '.#########.',
        '###########',
        '.#########.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#..#.#..#.',
        '.#..#.#..#.',
        '.#..#.#..#.']}
