"""Rochdale Pioneers Museum, 31 Toad Lane: the brick shop where the Rochdale Equitable Pioneers opened their store, three
storeys under a stone roof, with the oval glass and timber stair tower added when the museum was refitted in 2012.

Measured: the plan is OpenStreetMap's (relation 12160748, ways 613983403 and 256625041); eaves, ridge, the slope over the front
and the flat roof of the tower and its link come from the Environment Agency's open 1 m laser survey (first return), laid on the
map by moving it about 1.5 m west and 1 m north. Heights are above the paving before the shop front (131.4 m above sea level);
the ground falls about 0.7 m to the tower.
Seen in photographs: the front, the side with the tea sign, the tower from three sides, and the whole from above.
Estimated: the height of the open timber ring round the tower's roof (its top at 10.6 m, scaled on the measured roof), and the
oval of the tower, drawn a metre
shorter than its mapped corners because the survey, the aerial and the photographs all show it so.
Left out: the painted sign, shop windows, roof lights, the yard wall and railings, and the Baum public house next door.

`along` runs down Toad Lane towards the south (bearing 167.5), `out` runs west, away from the street, metres from h.site's point.
"""
import math


def draw(h):
    s = h.site(167.5, 53.6187, -2.1594)
    part, ring = h.part, s.ring

    def plane(pts, base):
        """A part whose top is the plane through its three corners (along, out, height)."""
        (a0, o0, z0), (a1, o1, z1), (a2, o2, z2) = pts
        d = (a1 - a0) * (o2 - o0) - (a2 - a0) * (o1 - o0)
        ga = ((z1 - z0) * (o2 - o0) - (z2 - z0) * (o1 - o0)) / d
        go = ((a1 - a0) * (z2 - z0) - (a2 - a0) * (z1 - z0)) / d
        zs = [p[2] for p in pts]
        q = part(ring([p[:2] for p in pts]), base, max(zs), round(max(zs) - min(zs), 2), 'skillion')
        q[5] = round(math.degrees(math.atan2(-(ga * s.u[0] + go * s.v[0]), -(ga * s.u[1] + go * s.v[1]))) % 360, 1)
        return q

    def smooth(pts, n=4):
        """A closed curve through the points (Catmull-Rom)."""
        r, m = [], len(pts)
        for i in range(m):
            p = [pts[(i + k) % m] for k in (-1, 0, 1, 2)]
            for j in range(n):
                t = j / n
                r.append(tuple(.5 * (2 * p[1][c] + (p[2][c] - p[0][c]) * t + (2 * p[0][c] - 5 * p[1][c] + 4 * p[2][c] - p[3][c]) * t * t
                                     + (3 * p[1][c] - p[0][c] - 3 * p[2][c] + p[3][c]) * t ** 3) for c in (0, 1)))
        return r

    e, r, a0, a1, m, f, k, b = 9.0, 11.9, .7, 8.4, 4.5, -6.3, -1.6, 9.2      # eaves, ridge, walls, ridge line, front, hip, back
    oval = smooth([(11.2, 6), (13, 5.4), (14.7, 3.8), (15.6, 1.2), (15.4, -.9), (14.4, -2.1), (13, -2.3), (11.4, -1.3), (10.2, .4), (9.7, 2.6), (10, 4.9)])
    cx, cy = 12.7, 1.8
    inner = [(cx + (a - cx) * .93, cy + (o - cy) * .94) for a, o in oval]
    crown = part(ring(oval), 8.9, 10.6)
    crown[0].append(ring(inner))
    main = part(s.box(a0, a1, k, b), e, r, round(r - e, 2), 'gabled')
    main[5] = 167.5
    p = [
        part(s.box(a0, a1, f, b), 0, e),                                             # the shop
        main,
        plane([(a0, f, e), (a1, f, e), (m, k, r)], e),                               # the roof slopes back over the front
        plane([(a0, f, e), (m, k, r), (a0, k, e)], e),
        plane([(a1, f, e), (a1, k, e), (m, k, r)], e),
        part(ring([(a1, -1.5), (9.6, -.3), (10.2, .6), (10.6, 3), (11, 6), (a1, 6.6)]), 0, 8.8),   # glazed link
        part(ring(oval), 0, 8.9),                                                    # stair tower
        crown,
        part(ring([(10.4, 1.2), (13, 1.2), (12.6, 4), (10.4, 4.8)]), 8.9, 10.2),     # lift head
    ]
    outline = ring([(a0, f), (a1, f), (a1, -1.5), (9.6, -.3), (10.2, .4), (11.4, -1.3), (13, -2.3), (14.4, -2.1), (15.4, -.9), (15.6, 1.2), (14.7, 3.8), (13, 5.4),
                    (11.2, 6), (a1, 6.6), (a1, b), (a0, b)])
    # From the south-east: the round tower with its open ring, then the brick shop with its door between two windows.
    mark = ['#.#.#......',
            '#####..##..',
            '#.#.#.#####',
            '#####.#.#.#',
            '#.#.#######',
            '#######.#.#',
            '#.#.#######',
            '#######.#.#',
            '#.#.#######',
            '#######.#.#']
    return {'o': [outline], 'p': p, 'v': 310, 'g': mark}
