"""NMB Neues Museum Biel: two houses on either side of the river Schuess. Haus Neuhaus (Seevorstadt 52) is a long three-storey wing of the old
printed-cotton works, joined by a slate-roofed corner with a domed round tower to a two-storey wing (Gottlieb Huber, 1892-94); its former boiler house
stands behind a glass passage at the south end. Haus Schwab (Seevorstadt 50, opened 1873) is a wedge-shaped museum with a domed rotunda at its tip.

Measured: plan and every roof height, from swisstopo's lidar surface (2023) less its terrain model, above the ground at each house: long wing eaves
9.7 m, ridge 14.9; corner 9.7 to 12.1; two-storey wing eaves 8.2, ridge 11.4; tower dome 12.5; boiler house 4.5 to 8.7; Schwab eaves 10.5, roof 14.2,
dome 15.8. The museum's own map shows which houses are its: the antiques house at the corner of Rueschlistrasse is not.
Estimated from photographs: where the corner's mansard starts (7.2 m), where the domes start, the glass passage (3.2 m), the Schwab door and steps.
The small block at the back of Schwab has a measured height but no photograph. Left out: dormers, chimneys, ornament.

`along` runs south-south-west with the long wing (bearing 202.2), `out` west-north-west, towards the river.
"""
import math


def draw(h):
    s = h.site(202.2, 47.13896, 7.24205)
    e = h.site(234.6, 47.139264, 7.24239)      # the two-storey wing
    k = h.site(202.2, 47.13856, 7.24194)       # the boiler house
    w = h.site(90, 47.13862, 7.24147)          # Haus Schwab
    bearing = {id(s): 202.2, id(e): 234.6, id(k): 202.2, id(w): 90}
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def wall(ring, top, base=0, f=s):
        p.append(h.part(f.ring(ring), base, top))

    def plane(ring, low, high, a, o, f=s):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(f.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((bearing[id(f)] + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def gable(ring, low, high, f):
        q = h.part(f.ring(ring), low, high, round(high - low, 2), 'gabled')
        q[5] = bearing[id(f)]
        p.append(q)

    def slopes(b, t, low, high, f=s):
        b, t = box(*b), box(*t)
        for i, d in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            j = (i + 1) % 4
            r = [b[i], b[j], t[j]] + ([t[i]] if t[i] != t[j] else [])
            plane(r, low, high, *d, f=f)

    # the long wing, its tiled roof flatter at the eaves
    wall(box(-15.3, 24.8, -9.8, 2.5), 9.4)
    wall(box(-15.3, 25.2, -10.2, 2.9), 9.7, 9.4)
    m = (-14, 23.8, -8.4, 1.2)
    slopes((-15.3, 25.2, -10.2, 2.9), m, 9.7, 10.7)
    slopes(m, (-10.4, 20, -3.7, -3.7), 10.7, 14.9)
    wall(box(4.8, 9.2, 2, 2.9), 9.7)
    gable(box(4.6, 9.4, .9, 3.2), 9.7, 11.4, s)
    gable(box(.4, 5.2, -10.3, -8.2), 9.7, 11.2, s)
    # the stair block at its south end
    wall(box(24.8, 27, -8.6, -1), 9.2)
    plane(box(24.8, 27.3, -8.7, -.8), 9.2, 10.7, 1, 0)
    # the corner with the slate roof
    c = [(-15.3, 2.7), (-24.5, 2.7), (-31, 0), (-24.5, -10.3), (-15.3, -9.8)]
    wall(c, 7.2)
    wall([(-15.3, 2.4), (-24.6, 2.4), (-30.6, -.1), (-24.4, -9.9), (-15.3, -9.5)], 9.6, 7.2)
    r, r2 = (-24.4, -3.8), (-27.9, -5.1)
    plane([(-14, 2.1), (-26, 2.1), r, (-11, -3.8)], 9.7, 12.1, 0, 1)
    plane([(-14, -9.4), (-24.4, -9.7), r, (-11, -3.8)], 9.7, 12.1, 0, -1)
    plane([(-26, 2.1), (-30.6, -.1), r2, r], 9.7, 12.1, -math.sin(math.radians(32.4)), math.cos(math.radians(32.4)))
    plane([(-24.4, -9.7), r2, r], 9.7, 12.1, math.sin(math.radians(32.4)), -math.cos(math.radians(32.4)))
    # the round tower
    p.append(h.part(s.circle(-27.3, 1, 2.9, 24), 0, 8.1))
    p.append(h.part(s.circle(-27.3, 1, 3.2, 24), 8.1, 8.5))
    p.append(h.part(s.circle(-27.3, 1, 3, 24), 8.5, 12.5, 4, 'dome'))
    # the two-storey wing
    wall(box(-12.3, 14.4, -8.7, 3.6), 7.9, f=e)
    wall(box(-12.3, 14.4, -9.1, 4), 8.2, 7.9, e)
    plane(box(-12.3, 14.4, -2.6, 4), 8.2, 11.4, 0, 1, e)
    plane(box(-12.3, 14.4, -9.1, -2.6), 8.2, 11.4, 0, -1, e)
    gable(box(-2, 3.4, 1.4, 4.2), 8.2, 9.8, e)
    gable(box(-2, 3.4, -9.3, -6.6), 8.2, 9.8, e)
    # the glass passage and the boiler house
    wall(box(26.8, 29.6, -5.4, -2.4), 3.2)
    wall([(-14.6, -1.5), (2, -1.4), (2.3, 4.9), (-13.4, 10)], 4.3, f=k)
    c, a, b = [(-15.1, -1.9), (2.4, -1.8), (2.7, 5.2), (-13.8, 10.5)], (-12.6, 3.5), (1.2, 1.7)
    plane([c[0], c[1], b, a], 4.4, 8.4, 0, -1, k)
    plane([c[1], c[2], b], 4.5, 7.1, 1, 0, k)
    plane([c[2], c[3], a, b], 4.6, 8.4, .3, .95, k)
    plane([c[3], c[0], a], 4.6, 8.4, -1, .1, k)
    # Haus Schwab: walls, cornice, slate roof round a flat top
    v = [(-32.8, 3.4), (-19, -8.6), (-10.1, -3.2), (-12.8, 15.2), (-20.8, 13.9), (-27.6, 9.2)]
    wall([(-32.1, 3.4), (-18.9, -8.1), (-10.6, -3), (-13.2, 14.6), (-20.6, 13.4), (-27.5, 8.6)], 10.1, f=w)
    wall(v, 10.5, 10.1, w)
    n = [(-26, 4.4), (-19.3, -1.4), (-15.2, -.6), (-16.4, 9.6)]
    plane([v[0], v[1], n[1], n[0]], 10.5, 14.2, -.656, -.755, w)
    plane([v[1], v[2], n[2], n[1]], 10.5, 14.2, .52, -.85, w)
    plane([v[2], v[3], n[3], n[2]], 10.5, 14.2, .989, .145, w)
    plane([v[3], v[4], n[3]], 10.5, 14.2, -.16, .99, w)
    plane([v[4], v[5], n[0], n[3]], 10.5, 14.2, -.568, .823, w)
    plane([v[5], v[0], n[0]], 10.5, 14.2, -.74, .67, w)
    wall(n, 14.2, 10.5, w)
    # its rotunda, door and steps
    p.append(h.part(w.circle(-14.5, -5.3, 4.6), 0, 11.3))
    p.append(h.part(w.circle(-14.5, -5.3, 5), 11.3, 11.7))
    p.append(h.part(w.circle(-14.5, -5.3, 4.6), 11.7, 15.8, 4.1, 'dome'))
    d = (math.sin(math.radians(26)), -math.cos(math.radians(26)))

    def front(r0, r1, half):
        return [(-14.5 + d[0] * r - d[1] * t, -5.3 + d[1] * r + d[0] * t) for r, t in ((r0, -half), (r1, -half), (r1, half), (r0, half))]
    wall(front(3.5, 5.3, 1.9), 6, f=w)
    for i in range(3):
        wall(front(5.3 + i * .7, 6 + i * .7, 2.1), 1.2 - i * .4, f=w)
    # the small block at its back
    wall([(-34, 7.2), (-31.8, 5.3), (-26.8, 11.1), (-29.1, 13)], 9, f=w)
    wall([(-30.4, 6.9), (-28.9, 5.6), (-27.4, 7.4), (-28.9, 8.7)], 9, f=w)
    o1 = [s.at(*q) for q in [(-24.5, -10.3), (-15.3, -9.8), (24.8, -9.8), (24.8, -8.6), (27, -8.6), (27, -5.4), (29.4, -5.4)]] + \
         [k.at(*q) for q in [(-14.6, -1.5), (2, -1.4), (2.3, 4.9), (-13.4, 10)]] + \
         [s.at(*q) for q in [(29.6, -2.4), (27, -2.4), (27, -1), (24.8, -1), (24.8, 2.5), (-24.4, 2.7), (-25.4, 3.2), (-27.3, 3.9), (-29.4, 3)]] + \
         [e.at(*q) for q in [(14.4, 3.6), (-12.3, 3.6), (-12.3, -8.7), (14.4, -8.7)]]
    o2 = [(-32.1, 3.4), (-18.9, -8.1), (-17.3, -8.9), (-15.3, -9.8), (-12.6, -9.5), (-10.4, -7.4), (-10, -4.6), (-10.6, -3), (-13.2, 14.6), (-20.6, 13.4),
          (-27.4, 8.7), (-28.4, 9.2), (-26.8, 11.1), (-29.1, 13), (-34, 7.2), (-31.8, 5.3), (-30.4, 6.9)]
    return {'o': [o1 + [o1[0]], w.ring(o2)], 'p': p, 'v': 140,
            'g': ['.....#.....',
                  '....###....',
                  '...#####...',
                  '...#####.##',
                  '##.#.#.####',
                  '####.#.####',
                  '#.##.#.##.#',
                  '###########',
                  '#.##...##.#',
                  '####...####',
                  '####...####']}
