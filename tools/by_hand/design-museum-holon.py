"""Design Museum Holon, Pinhas Eilon Street, Holon (Ron Arad Architects with Bruno Asa, opened 2010).

From the photographs on Wikimedia Commons ("Design Museum in Holon.jpg": the bands stacked over the dark entrance;
"Design Museum Holon, April 2024 01.jpg": the bands beside the panel-clad box; "DMH by Asa Bruno.jpg"), Esri World
Imagery at zoom 19, and OpenStreetMap's footprint (way 861124596, named Design Museum Holon, Wikidata Q2297982).
Published: five Cor-ten steel bands, each about 1.2 to 2.4 m high, together over half a mile long; two main galleries,
the upper one at about 7 m. Estimated from the photographs and the aerial view: the bands' loop (about 36 by 50 m),
the top of the bands at about 13 m, the tall box at 14 m with a lower south end at 9 m, the low block to the west at 6 m.
The box and the west block are the rectangle and the slanting block of the mapped outline; the loop of the bands is
drawn from the aerial view. `along` runs north, `out` runs east; the pin is the frame's origin and sits on the building.
"""
import math


def draw(h):
    s = h.site(0)
    part = h.part

    def pt(e, n):
        return (n, e)     # along = north, out = east

    def ring(pts):
        return s.ring([pt(e, n) for e, n in pts])

    p = []
    # The tall box (the upper gallery block), panel-clad on a stone base; its south end lower.
    p.append(part(ring([(-11, -10), (11, -10), (11, 22), (-11, 22)]), 0, 14.0))
    p.append(part(ring([(-11, -27), (10, -27), (11, -10), (-11, -10)]), 0, 9.0))
    # The low block to the west, slanting, under a roof of panels.
    p.append(part(ring([(-44, -6), (-31, -14), (-14, 9), (-13, 12), (-24, 28), (-37, 18)]), 0, 6.0))

    # The five bands: ribbons round an oval loop, open to the south, each about 2 m high, rising and falling as they go;
    # over the entrance on the north-west the two lowest are lifted away, leaving the dark mouth seen from the plaza.
    ce, cn, ae, an = -4.0, 2.5, 17.5, 25.5
    t0, t1, n = -40.0, 250.0, 8
    for i in range(5):
        for k in range(n):
            a0 = t0 + (t1 - t0) * k / n
            a1 = t0 + (t1 - t0) * (k + 1) / n
            mid = math.radians((a0 + a1) / 2)
            if i < 2 and 100 <= (a0 + a1) / 2 <= 175:
                continue
            # The bands fan apart where they wind down to the south-west.
            fan = 1.4 * i * max(0.0, math.sin(math.radians((a0 + a1) / 2 - 160)))
            base = max(0.0, 0.6 + 2.45 * i + 0.8 * math.sin(mid))
            outer, inner = [], []
            for j in range(7):
                t = math.radians(a0 + (a1 - a0) * j / 6)
                for lst, d in ((outer, 0.0), (inner, -0.9)):
                    lst.append((ce + (ae + fan + d) * math.cos(t), cn + (an + fan + d) * math.sin(t)))
            p.append(part(ring(outer + inner[::-1]), round(base, 2), round(base + 2.0, 2)))

    # The ground covered: the hull of everything drawn.
    pts = [tuple(c) for q in p for c in q[0][0][:-1]]
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], q) <= 0:
            hi.pop()
        hi.append(q)
    hull = [list(q) for q in lo[:-1] + hi[:-1]]

    g = ['...........',
         '.#########.',
         '#.........#',
         '###########',
         '#.........#',
         '###########',
         '#.........#',
         '####...####',
         '##.......##',
         '##.......##',
         '...........']
    return {'o': [hull + [hull[0]]], 'p': p, 'v': 135, 'g': g}
