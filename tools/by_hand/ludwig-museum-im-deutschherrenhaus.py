"""Ludwig Museum in the Deutschherrenhaus, Koblenz: the house left from the Teutonic Order's commandery, founded in 1216 where the
Rhine and the Moselle meet, turned into the museum in 1990-92 (ludwigmuseum.org).

One tall plastered block under a very steep slate roof, closed at both ends by gable walls that stand above the slates and carry a small
block at the tip. An eight-sided stair tower with a pointed roof stands against the south end of the west front. A row of
small dormers runs along the foot of each roof slope, and a stair climbs along the north end to the door.

Measured: walls, eaves 13.8 m and ridge 25.8 (Germany's open building model; the outline agrees with OpenStreetMap); the
tower's place (OpenStreetMap) and the dormers' places (aerial). Seen in photographs: the west and north sides from above, the west side
from the garden, the south end. Estimated, scaled on those photographs: tower eaves 17.6 and tip 22.2, dormers standing 2 m out of the slates, gable walls .7 over
the slates and their tips 27.9, the entrance stair 2.4. The west dormer half hidden behind the tower is left out, as are
the chimney, the crosses, the tower's knob and the terrace wall to the north.

`along` runs north (bearing 6.7), `out` runs east, towards the Rhine.
"""
from math import cos, pi, sin


def draw(h):
    B = 6.7
    s = h.site(B, 50.3628, 7.605)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, base, low, top, fall):
        """A slope from `low` up to `top`; fall 0 = along, 90 = out."""
        q = part(r(pts), base, top, round(top - low, 2), 'skillion')
        q[5] = round((B + fall) % 360, 1)
        return q

    A0, A1, O0, O1, M = -21.7, 14.8, -8.5, 7.1, -.7
    tower = [(-17.3 + 2.15 * cos(pi / 8 + k * pi / 4), -10.3 + 2.15 * sin(pi / 8 + k * pi / 4)) for k in range(8)]
    p = [part(b(A0, A1, O0, O1), 0, 13.8),
         lean([(A0, O0), (A1, O0), (A1, M), (A0, M)], 13.8, 13.8, 25.8, 270),
         lean([(A0, M), (A1, M), (A1, O1), (A0, O1)], 13.8, 13.8, 25.8, 90)]
    for a0, a1 in ((A0, A0 + .9), (A1 - .9, A1)):                                         # the gable walls
        p += [lean([(a0, O0), (a1, O0), (a1, M), (a0, M)], 13.8, 14.5, 26.5, 270),
              lean([(a0, M), (a1, M), (a1, O1), (a0, O1)], 13.8, 14.5, 26.5, 90),
              part(b(a0, a1, M - .7, M + .7), 25, 27.9)]
    p += [part(r(tower), 0, 17.6), part(r(tower), 17.6, 22.2, 4.6, 'pyramidal')]           # the stair tower
    p += [part(b(a - .7, a + .7, -7.6, -5.4), 14.2, 17.2, .9, 'gabled') for a in (-11.5, -7.2, -2.9, 1.4, 5.7)]
    p += [part(b(a - .7, a + .7, 4.0, 6.2), 14.2, 17.2, .9, 'gabled') for a in (-16.2, -11.7, -7.2, -2.8, 2.0, 6.5, 11.0)]
    p += [lean([(14.8, -7.6), (16.8, -7.6), (16.8, -3.0), (14.8, -3.0)], 0, .1, 2.4, 270), part(b(14.8, 16.8, -3.0, -.6), 0, 2.4)]
    o = [r([(A0, O0), (-19.5, O0), (-19.3, -11.1), (-18.1, -12.3), (-16.5, -12.3), (-15.3, -11.1), (-15.1, O0), (A1, O0), (A1, -7.6),
            (16.8, -7.6), (16.8, -.6), (A1, -.6), (A1, O1), (A0, O1)])]
    # Its mark: the steep roof between its gable tips, the row of dormers, the pointed tower on the right.
    mark = ['#........#.',
            '##########.',
            '#########.#',
            '########.##',
            '########.##',
            '#.#.#.##.##',
            '########.##',
            '########.##',
            '#.#.#.##.##',
            '########.##',
            '#.#.#.##.##']
    # From above the court on the north-west: entrance end, west front and tower.
    return {'o': o, 'p': p, 'v': 138, 'g': mark}
