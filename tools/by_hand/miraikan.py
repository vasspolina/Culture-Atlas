"""Miraikan, the National Museum of Emerging Science and Innovation, 2-3-6 Aomi, Tokyo (Nikken Sekkei and Kume Sekkei, 2001).

A long glass building with a curved front to the north-west, round at its east end, with the dome theatre's silver ball
held in its west end. The plan is OpenStreetMap's outline (way 435082657); the roofs, the opening in them and the roof
terrace are read off Esri World Imagery, moved about 10 m along and 8 m out to undo the lean of the building in that
picture. The top, 36.4 m, is the measured height in the city's open 3D model (PLATEAU, Koto-ku, 2025). Four photographs
on Flickr show the front, the round end and the west end. Estimated from them: the height of every floor band, the
canopy, the roof terrace, the fall of the roofs, the lower west wing and the ball (17 m across, its middle at 24 m).

`along` runs east-north-east with the front (bearing 62), `out` runs away from the front, to the south-south-east; both
from the record's pin.
"""
import math


def draw(h):
    s = h.site(62, 35.61916667, 139.77666667)
    p = []

    def add(pts, z0, z1, roof=0, shape='', fall=None):
        q = h.part(s.ring(pts), z0, z1, roof, shape)
        q[5] = fall
        p.append(q)

    front = [(-52.5, -39.3), (-42.4, -40.7), (-27.5, -42.2), (-10, -43.2), (12.6, -43.3), (27.4, -42.5), (35.9, -41.4), (43.6, -40)]
    east = [(52, -35.6), (58.6, -30.6), (63.6, -25.4), (67.1, -20), (70.2, -15.6), (72, -10.9), (72.5, -5.6), (71.5, -.1), (69.3, 4.7),
            (65.8, 9.7), (61.1, 14.7), (54.5, 18)]
    def body(d, a0=-41, back=0):
        """The glass body drawn in by d from the eaves, its west end at a0 behind the ball."""
        c = [(a + (1 if a < -50 else 0) * d, o + d) for a, o in front]
        c += [(a - d * (a - 36) / math.hypot(a - 36, o + 6), o - d * (o + 6) / math.hypot(a - 36, o + 6)) for a, o in east]
        return c + [(39.3, 17.2 + back), (a0, 23.6 + back), (a0, -17), (-43, -36.4)]

    # Ground floor, set back, under the entrance canopy, which runs to a point at the east end.
    add(body(5), 0, 4.6)
    add(front + [(51.6, -37.8), (60.8, -34), (71.4, -27.4), (60, -26.5), (40, -30), (-43, -30)], 4.6, 5.4)
    # The fins and low rooms along the back.
    add([(-30, 18), (39.3, 17.2), (52, 18), (46, 24), (33.6, 26.9), (-30, 27)], 0, 9)
    # Six bands of glass, each with the ledge that runs round at its floor.
    z = 5.4
    for top in (10, 14.6, 19.2, 23.8, 28.4):
        add(body(2.6), z, top - .5)
        add(body(1.4), top - .5, top)
        z = top
    # The top floor and the roofs over it: one falls to the front, one to the back, with an opening before the east end.
    add([(-50, -36.6)] + [(a, o + 3.4) for a, o in front[1:]] + [(51, -31), (48, -26), (27, -20), (-41, -20), (-43, -33)], 28.4, 31.5)
    add([(-41, -20), (26, -20), (26, 18), (-41, 23)], 28.4, 32)
    add([(-53.5, -40)] + front[1:] + [(55, -33.6), (51, -26), (26, -21), (-46, -19.5)], 31.5, 35.2, 3.7, 'skillion', 332)
    add([(-46, -19), (25, -21), (25, 18.5), (-44, 24)], 32, 36.4, 3.2, 'skillion', 152)
    # The sun screen that carries the roof's edge on round the open terrace at the east end.
    arc = [(34, -41.6), (43.6, -40)] + east
    inner = [(a - 4.6 * (a - 36) / math.hypot(a - 36, o + 6), o - 4.6 * (o + 6) / math.hypot(a - 36, o + 6)) for a, o in arc]
    add(arc + inner[::-1], 32.2, 32.9)
    # The west end: the lower wing, and the ball.
    add([(-54, -12.9), (-41, -13.8), (-41, 18.2), (-53.3, 19.1)], 0, 26)
    r, a, o, zc, n = 8.6, -41.4, -27, 24, 8
    for i in range(n):
        t0, t1 = -math.pi / 2 + math.pi * i / n, -math.pi / 2 + math.pi * (i + 1) / n
        p.append(h.part(s.circle(a, o, r * math.cos((t0 + t1) / 2), 24), round(zc + r * math.sin(t0), 2), round(zc + r * math.sin(t1), 2)))
    outline = [s.ring(front + [(51.6, -37.8), (60.8, -34), (71.4, -27.4), (63.6, -25.4)] + east[3:] +
                      [(46, 24), (33.6, 26.9), (39.3, 17.2), (-42, 23.7), (-42.1, 18.2), (-53.3, 19.1), (-54.1, -12.9), (-42.9, -13.8),
                       (-43.2, -17.8), (-48.1, -21.6), (-49.6, -28.7), (-45.1, -36)])]
    # The front: the roof's long curve over bands of glass, round at the left, the point at the right.
    mark = ['..#######..',
            '.##########',
            '...........',
            '##########.',
            '#.#.#.#.#..',
            '##########.',
            '#.#.#.#.#..',
            '##########.',
            '...........',
            '.#########.']
    return {'o': outline, 'p': p, 'v': 165, 'g': mark}
