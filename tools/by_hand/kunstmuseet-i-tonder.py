"""Kunstmuseet i Tønder: the art museum with its two long top-lit halls and round pavilion, joined to the white museum wing, the
old gatehouse range round its court, the water tower of 1902 and the pump house. One museum on one ticket, so all are drawn.

The new halls are by Niels Frithiof Truelsen, 1999 (lex.dk); the tower opened to visitors in 1995; the museum's own folder names the
walkway to tower and pump house. It closed for rebuilding in September 2026 and is drawn as it stood. Measured: the plan,
OpenStreetMap's outlines, and the tower's total of about 40 m (its height tag). Read off photographs against mapped widths, within
about a metre: halls 12 and 10.6 m at the ridge, eaves 6.2 m, the low ends 4.4 and 6.2 m, round pavilion 8 and 10.7 m, white wing
7 and 11.4 m, gatehouse 5.5 and 10.4 m with a gable of 11.1 m, the stages of the tower. Ridge lines agree with Esri's leaning aerial.
Estimated: the ranges round the court, the zinc-roofed gallery beside the wing, the walkways and the pump house.
`along` runs east by north (bearing 79.2), `out` south to the park.
"""
import math


def draw(h):
    B = 79.2
    s = h.site(B, 54.9326, 8.8663)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def plane(pts, base, top, drop, a, o):
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def flat_plane(a0, a1, o0, o1, base, top, drop, a, o):
        plane([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], base, top, drop, a, o)
    # The two halls, side by side with a valley between them.
    flat_plane(-21.3, 33.2, -18.2, -11.9, 0, 12, 5.8, 0, -1)
    flat_plane(-21.3, 33.2, -11.9, -4.3, 0, 12, 7, 0, 1)
    flat_plane(-18.4, 30.2, -4.3, 2.1, 0, 10.6, 5.6, 0, -1)
    flat_plane(-18.4, 30.2, 2.1, 7, 0, 10.6, 4.3, 0, 1)
    # The low ends: flat roofs behind a sloping edge.
    w = 1.9
    for a0, a1, e, o1 in ((-28.3, -21.3, -1, 4.7), (33.2, 39.7, 1, 2.2)):
        o0 = -15.4
        x, y = (a0, a0 + w) if e < 0 else (a1, a1 - w)
        z = a1 if e < 0 else a0
        plane([(x, o0), (y, o0 + w), (y, o1 - w), (x, o1)], 0, 6.2, 1.8, e, 0)
        plane([(x, o0), (z, o0), (z, o0 + w), (y, o0 + w)], 0, 6.2, 1.8, 0, -1)
        plane([(x, o1), (z, o1), (z, o1 - w), (y, o1 - w)], 0, 6.2, 1.8, 0, 1)
        box(min(y, z), max(y, z), o0 + w, o1 - w, 0, 6.2)
    # Bays in the middle of each long side, and the roof that bridges the valley.
    flat_plane(-.4, 12, -21.3, -18.2, 0, 6.2, 1.8, 0, -1)
    box(-.5, 12, 7, 8.2, 0, 5.3)
    box(2.2, 8.6, -7.5, -.5, 5, 8.4)
    # The round pavilion and its passage to the white wing.
    box(42, 46, 5.4, 7.9, 0, 3.2)
    p.append(h.part(s.circle(38.2, 7.3, 5.2, 20), 0, 8))
    p.append(h.part(s.circle(38.2, 7.3, 5.6, 20), 8, 10.7, 2.5, 'dome'))
    # The white wing.
    box(45.6, 54.6, -17.4, 30.6, 0, 11.4, 4.4, 'gabled')
    # Ranges round the small court, with the round stair in its corner; the gallery between them and the wing.
    add([(66.5, -8), (72.1, -4.9), (70.6, -.5), (67, 11), (62.3, 11), (62.4, 4)], 0, 4.5)
    plane([(66.5, -8), (62.4, 4), (62.3, 11), (64.5, 11), (68.3, -2.5)], 4.5, 7.7, 3.2, -.96, -.27)
    plane([(72.1, -4.9), (70.6, -.5), (67, 11), (64.5, 11), (68.3, -2.5)], 4.5, 7.7, 3.2, .96, .27)
    plane([(66.5, -8), (72.1, -4.9), (68.3, -2.5)], 4.5, 7.7, 3.2, .48, -.87)
    box(69.5, 76, -.5, 4.7, 0, 7.5, 3, 'gabled')
    box(54.6, 78, 11, 18.4, 0, 9.2, 4, 'gabled')
    p.append(h.part(s.circle(67.6, 10.2, 2.1, 14), 0, 7.6))
    p.append(h.part(s.circle(67.6, 10.2, 2.3, 14), 7.6, 9.2, 1.6, 'cone'))
    box(56.1, 62.3, .1, 12.5, 0, 7.4, 1.4, 'round')
    p.append(h.part(s.circle(59.2, .1, 3.1, 18), 0, 6.8))
    # The gatehouse with its gable towards the square.
    box(75.7, 85.2, -4.8, 18.1, 0, 10.4, 4.9, 'half-hipped')
    for c, z0, z1 in ((2.15, 5.5, 8), (1.6, 8, 9.2), (1, 9.2, 10.3), (.6, 10.3, 11.1)):
        box(84.8, 85.4, 6.6 - c, 6.6 + c, z0, z1)
    flat_plane(80.5, 84.8, 4.5, 6.6, 5.5, 9, 1.2, 0, -1)
    flat_plane(80.5, 84.8, 6.6, 8.7, 5.5, 9, 1.2, 0, 1)
    # Glazed walkways, the water tower, the pump house.
    add([(71.6, 18.2), (74.8, 18.2), (74.8, 20.6), (80.6, 23.6), (80.6, 34.5), (77.2, 34.5), (77.2, 25.2), (71.6, 22.2)], 0, 3.2)
    box(77.1, 80.5, 43, 52.8, 0, 3.2)
    for r, z0, z1 in ((5.1, 0, 5), (4.8, 5, 15), (4.5, 15, 25), (4.8, 25, 26), (5.3, 26, 27.8), (5.5, 27.8, 34)):
        p.append(h.part(s.circle(79.3, 38.6, r, 28), z0, z1))
    p.append(h.part(s.circle(79.3, 38.6, 6.3, 28), 34, 37.2, 2.9, 'cone'))
    p.append(h.part(s.circle(79.3, 38.6, 1.7, 14), 34.5, 38.6))
    p.append(h.part(s.circle(79.3, 38.6, 2, 14), 38.6, 39.5, .7, 'cone'))
    add([(65.7, 78), (66.3, 48), (77.2, 48.2), (76.7, 78.2)], 0, 7.4, 2.6, 'gabled')
    o = [(-21.3, -15.4), (-21.3, -18.2), (-.4, -18.2), (-.4, -21.3), (12, -21.3), (12, -18.2), (33.2, -18.2), (33.2, -15.4), (39.7, -15.4), (39.7, 2.3), (42.4, 4.2), (45.6, 5.4), (45.6, -17.4),
         (54.6, -17.4), (54.6, 11), (56.1, 11), (56.1, 0), (57.4, -2.4), (59.2, -3), (61, -2.4), (62.3, 0), (62.4, 4), (66.5, -8), (72.1, -4.9), (70.6, -.5), (75.7, -.5), (75.7, -4.8), (85.2, -4.8),
         (85.2, 18.1), (78, 18.4), (74.8, 18.4), (74.8, 20.6), (80.6, 23.6), (80.6, 33.7), (83.3, 35.5), (84.4, 38.6), (83.3, 41.7), (80.5, 43.5), (80.5, 52.8), (77.1, 52.8), (76.7, 78.2), (65.7, 78),
         (66.3, 48), (77.1, 48.2), (77.1, 43.2), (75, 41.3), (74.2, 38.6), (75, 35.9), (77.2, 34), (77.2, 25.2), (71.6, 22.2), (71.6, 18.4), (54.6, 18.4), (54.6, 30.6), (45.6, 30.6), (45.6, 7.9),
         (43.4, 8), (42, 11), (38.2, 12.5), (34.8, 11.2), (33, 7.3), (33.7, 4.8), (30.2, 4.8), (30.2, 7), (12, 7), (12, 8.2), (-.5, 8.2), (-.5, 7), (-18.4, 7), (-18.4, 4.7), (-28.3, 4.7),
         (-28.3, -15.4)]
    mark = ['........#..',
            '.......###.',
            '.......#.#.',
            '.......###.',
            '..#.....#..',
            '.###.#..#..',
            '#######.#..',
            '#########..',
            '##.###.##.#',
            '##.###.####',
            '##.###.####']
    # From the park in the west-south-west: hall gables, round pavilion, white wing and tower.
    return {'o': [s.ring(o)], 'p': p, 'v': 60, 'g': mark}
