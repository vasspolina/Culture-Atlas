"""Komunitas Salihara, Jalan Salihara 16, Jakarta: the gallery drum, the office slab, the theatre and Anjung Salihara.

The office is by Andra Matin, 2008 (the firm's own page, which calls it five storeys); Anjung Salihara, the studios and guest
rooms, opened in 2013 (Whiteboard Journal). From the firm's elevation of the west side and photographs, a view over the
roofs from the top of Anjung (Whiteboard Journal), Flickr, and Esri World Imagery from above.
Heights are scaled from the firm's elevation, set by the drum's 18.4 m width on the aerial view: drum 11.3 m on a
recessed ground floor of 3.3 m, with four sloping roof strips inside its rim; office slab 15.9 m to its planted roof, two
patterned bands standing out from its west end. The theatre's walls (8.8 m, its lawn at 7.8 m) and Anjung (15.5 m) are
worked out from the horizon in the roof view, so they are estimates. No photograph of Anjung's outside was found:
it is OpenStreetMap's outline, raised as one plain block.
Plan: OpenStreetMap's drum and row of four pieces, which stand for the one office slab; the aerial view lies 3.4 m north
of them. The theatre's plan is from the aerial view, moved to suit. Left out: stairs, planting, air-conditioning.
`along` runs east and `out` south, in metres from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    # The gallery: a ribbed drum over a recessed ground floor.
    ca, co, r = 6.8, 10.6, 9.2
    p += [part(s.circle(ca, co, r - 0.9), 0, 3.3), part(s.circle(ca, co, r), 3.3, 9.6)]
    p += [part(s.arc(ca, co, r - 0.35, r, a, a + 90, 10), 9.6, 11.3) for a in (0, 90, 180, 270)]
    q = r - 0.4
    for i in range(4):                                             # roof strips, each rising to the south
        y0, y1 = -q + i * q / 2, -q + (i + 1) * q / 2
        ys = [y0 + (y1 - y0) * k / 5 for k in range(6)]
        x = [math.sqrt(max(0.0, q * q - y * y)) for y in ys]
        pts = [(ca + a, co + y) for a, y in zip(x, ys)] + [(ca - a, co + y) for a, y in reversed(list(zip(x, ys)))]
        pts = [t for k, t in enumerate(pts) if k == 0 or math.dist(t, pts[k - 1]) > 0.01]
        if math.dist(pts[0], pts[-1]) < 0.01:
            pts.pop()
        p.append([[s.ring(pts)], 9.6, 11.2, 1.4, 'skillion', 0, 0])
    # The office slab, east to west.
    w, e, n, so = -10.2, 40.1, 22.4, 29.4
    p += [part(s.box(w + 6.0, e - 3.0, n + 0.6, so - 0.6), 0, 3.3),
          part(s.box(w + 0.6, w + 1.2, n + 0.6, so - 0.6), 0, 3.3),
          part(s.box(w + 0.6, e, n + 0.3, so - 0.6), 3.3, 10.6),
          part(s.box(w, e - 8.0, n, so), 4.4, 6.9),                # the two bands of tilted blocks
          part(s.box(w, e - 8.0, n, so), 8.0, 10.6),
          part(s.box(w + 0.2, e, n, so - 0.2), 10.6, 15.0)]
    for b in ((w + 0.2, e, n, n + 0.3), (w + 0.2, e, so - 0.5, so - 0.2), (w + 0.2, w + 0.5, n, so - 0.2), (e - 0.3, e, n, so - 0.2)):
        p.append(part(s.box(*b), 15.0, 15.9))
    p.append(part(s.box(e - 9.0, e - 4.5, n + 1.2, n + 4.2), 15.0, 18.0))     # the stair head
    # The theatre, a lawn on its roof inside the parapet.
    a0, a1, t0, t1 = 22.6, 37.0, 4.6, n
    p.append(part(s.box(a0, a1, t0, t1), 0, 7.8))
    for b in ((a0, a1, t0, t0 + 0.3), (a0, a0 + 0.3, t0, t1), (a1 - 0.3, a1, t0, t1)):
        p.append(part(s.box(*b), 7.8, 8.8))
    # Anjung Salihara.
    anj = [(48.9, -19.4), (63.4, -5.8), (53.1, 8.9), (51.0, 8.4), (49.7, 7.0), (49.1, 5.1), (49.2, 3.3), (49.9, 1.3),
           (46.8, 1.0), (46.8, -1.4), (43.7, -1.5), (44.8, -16.9), (45.7, -19.0), (47.1, -19.5)]
    p.append(part(s.ring(anj), 0, 15.5))
    o = [s.circle(ca, co, r), s.box(w, e, n, so), s.box(a0, a1, t0, t1), s.ring(anj)]
    # Its mark: the ribbed drum on its low base beside the tall slab with its two bands.
    mark = ['........###',
            '........###',
            '#######.###',
            '#######....',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#....',
            '#######.###',
            '.#...#..#.#',
            '.#####..#.#']
    # Seen from the entrance on Jalan Salihara: the camera looks east.
    return {'o': o, 'p': p, 'v': 80, 'g': mark}
