"""Onufri Iconographic Museum, Berat: the cathedral of the Dormition of St Mary in the castle quarter (1797), a broad low church under one tiled
roof with two eight-sided drums, an arcaded porch along the south side with a waved hood over the door, and a small bell tower at its east end.

Solved from three photographs taken together (three cameras, 5 pixels of error; Albania has no open height survey), with the scale from the aerial
(the drums stand 7.2 m apart) and checked on people beside the porch: parapet 1 m, porch eaves 3.75 m, hood 4.95 m, small south gable 6.4 m, drums
8.05 m, their roofs 9.05 m, bell tower 8.15 m at the eaves and 8.95 at the top; about 0.4 m either way. Measured from the courtyard at the door.
The aerial lies about 8 m south of OpenStreetMap here, for every house alike; the drawing follows the map.
Estimated: everything on the north side, which no photograph shows (its eaves are drawn as on the south), the hips at both ends (from the aerial),
the ridge (6.9 m, from where the drums leave the roof). Left out: the house that closes the courtyard on the west, courtyard walls.

`along` runs east with the arcade (bearing 87), `out` south, into the courtyard; (0, 0) is the column on the left of the hood.
"""
import math

B = 87


def draw(h):
    q = h.site(94, 40.70912, 19.94528)
    lon, lat = q.at(3.1, 6.5)
    s = h.site(B, lat, lon)
    p = []

    def wall(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        r = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        r[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(r)

    # the church, solid behind the porch and to the west of it
    p.append(h.part(s.ring([(-13.7, -16), (16.2, -16), (16.2, -3.5), (-3.3, -3.5), (-3.3, .1), (-13.7, .1)]), 0, 3.75))
    # the porch: parapet, columns, the springing of the arches, the wall over them
    wall(-3.3, .9, -.3, .3, 1)
    wall(2.4, 15.8, -.3, .3, 1)
    for a in (0, 3, 6, 9, 12):
        wall(a - .2, a + .2, -.2, .2, 2.45, 1)
        wall(a - .55, a + .55, -.2, .2, 3, 2.45)
    wall(15, 15.8, -3.5, .2, 3)
    wall(-3.3, 15.8, -.2, .2, 3.6, 3)
    wall(-3.3, 16.2, -3.5, .2, 3.75, 3.6)
    # the roof
    c = [(-14.1, -16.5), (16.7, -16.5), (16.7, .5), (-14.1, .5)]
    u, v = (-6.5, -10), (9.4, -10)
    plane([c[3], c[2], v, u], 3.75, 6.9, 0, 1)
    plane([c[0], c[1], v, u], 3.75, 6.9, 0, -1)
    plane([c[1], c[2], v], 3.75, 6.9, 1, 0)
    plane([c[0], c[3], u], 3.75, 6.9, -1, 0)
    # the small gable on the south slope and the hood over the door
    g = h.part(s.box(6.1, 10.5, -8.5, -4.2), 4.8, 6.4, 1.2, 'gabled')
    g[5] = B
    p.append(g)
    wall(-.55, 3.55, -.5, 1.1, 3.9, 3.6)
    p.append(h.part(s.box(-.2, 3.2, -3.4, 1.1), 3.75, 4.95, 1.05, 'round'))
    # the two drums
    for a in (1.05, 8.25):
        for r, base, top, roof in ((2.3, 5, 7.9, 0), (2.6, 7.9, 9.05, 1)):
            ring = s.ring([(a + r * math.cos(math.radians(22.5 + 45 * i)), -10 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
            p.append(h.part(ring, base, top, roof, 'pyramidal' if roof else ''))
    # the bell tower: shaft, four piers of the open belfry, roof
    a, o, w = 18.4, -2.6, 1.25
    wall(a - w, a + w, o - w, o + w, 5.4)
    for i in (-1, 1):
        for j in (-1, 1):
            x, y = sorted((a + i * w, a + i * (w - .65))), sorted((o + j * w, o + j * (w - .65)))
            wall(*x, *y, 8, 5.4)
    p.append(h.part(s.box(a - 1.7, a + 1.7, o - 1.7, o + 1.7), 8, 8.95, .8, 'pyramidal'))
    return {'o': [s.ring([(-13.7, -16), (16.2, -16), (16.2, -3.85), (19.65, -3.85), (19.65, -1.35), (16.2, -1.35), (16.2, .3), (-13.7, .3)])], 'p': p, 'v': 25,
            'g': ['...........',
                  '.........##',
                  '.#...#...##',
                  '###.###..#.',
                  '###########',
                  '###########',
                  '#...#...#.#',
                  '#.#.#.#.#.#',
                  '#.#########']}
