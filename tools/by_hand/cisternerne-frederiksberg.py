"""Cisternerne, Frederiksberg: the exhibition halls in the old water reservoir under the lawn of Soendermarken. Above the ground stand
only the two glass pyramids over its stairs, built when it opened as a museum of glass art in 2001 (frederiksbergmuseerne.dk), so they
are what is drawn. The reservoir (1856-59, three halls, 4320 m2, ceilings 4.2 m, same source) is below the grass.

Seen in photographs (audiala.com's copies): the door side of one pyramid, one from the side, both from the fountain to the north.
Each is a leaning four-cornered glass body: two corners on the ground, the peak leaning out over the door between them, and a tail
that rises clear of the ground at the other end, on a concrete base. Steel door case under the peak.
Measured: the plan of the western pyramid, from OpenStreetMap. The eastern one is mapped as a copy of it; the view from the fountain
shows the two mirrored about the lawn's axis, so it is drawn mirrored, at its mapped place. Estimated: the heights (peak 6.3 m, tail 2.6),
scaled from the side view by the length of the plan and the door; the door case.
Left out: the round fountain basin to the north, glazing bars.

`along` runs south down the lawn (bearing 189.5), from the fountain; `out` runs west; zero is midway between the pyramids.
"""
import math


def draw(h):
    s0 = h.site(90, 55.6695, 12.5245)          # east, south of the point the plan was read from
    mid = s0.at(3.4, -3.35)
    B = 189.5
    s = h.site(B, mid[1], mid[0])
    PEAK, TAIL = 6.3, 2.6
    west = {k: s.of(s0.at(*q)) for k, q in {'e': (-16.2, -5.1), 'p': (-19.7, -3.0), 'w': (-22.6, -6.4), 't': (-17.9, -13.8)}.items()}
    z = {'e': 0, 'w': 0, 'p': PEAK, 't': TAIL}
    p, o = [], []

    def between(a, b, f):
        return tuple(x + (y - x) * f for x, y in zip(a, b))

    def pane(pts, base):
        """A piece of a glass plane through points (along, out, height), solid down to `base`."""
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = pts[:3]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / d
        gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / d
        lo, hi = min(q[2] for q in pts), max(q[2] for q in pts)
        q = h.part(s.ring([(a, b) for a, b, _ in pts]), round(min(base, lo), 2), round(hi, 2), round(hi - max(lo, 0), 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)

    for m in (1, -1):
        c = {k: (a, m * b, z[k]) for k, (a, b) in west.items()}
        # Where the ridge from peak to tail crosses the line between the two corners on the ground.
        (a1, b1, _), (a2, b2, _), (a3, b3, _), (a4, b4, _) = c['e'], c['w'], c['t'], c['p']
        n = lambda a, b: (a - a1) * (b2 - b1) - (b - b1) * (a2 - a1)
        r = between(c['p'], c['t'], n(a4, b4) / (n(a4, b4) - n(a3, b3)))
        for side in ('e', 'w'):
            g = c[side]
            cut = .72
            pane([g, r, between(r, c['t'], cut), between(g, c['t'], cut)], 0)                 # over the stair, on its base
            pane([between(g, c['t'], cut), between(r, c['t'], cut), c['t']], TAIL * cut)      # the tail, clear of the ground
            for f0, f1 in ((0, .34), (.34, .67), (.67, 1)):                                   # the peak, leaning out over the door
                q = [between(g, c['p'], f0), between(r, c['p'], f0), between(r, c['p'], f1), between(g, c['p'], f1)]
                pane(q if f1 < 1 else q[:3], PEAK * f0)
        # The door case, square to the lawn.
        w0, w1 = sorted((c['e'][1], c['w'][1]))
        k = (w0 + w1) / 2 + m * .6
        front = max(c['e'][0], c['w'][0])
        p.append(h.part(s.box(front - 1.2, front + 1.7, k - 1.3, k + 1.3), 0, 2.4))
        o.append(s.ring([c[i][:2] for i in ('e', 'p', 'w', 't')]))
    mark = ['..#.....#..',
            '..#.....#..',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '#####.#####',
            '##.##.##.##',
            '##.##.##.##']
    # From the south-west, the door sides.
    return {'o': o, 'p': p, 'v': 40, 'g': mark}
