"""Philharmonie Luxembourg, Place de l'Europe, Kirchberg (Christian de Portzamparc, 2005): a leaf-shaped hall behind 823 white
columns, with two curled shells leaning on it.

Position and plan: OpenStreetMap way 37847301 for the outline, with the roof's edge and both shells completed from the
satellite view (Esri World Imagery), which fits it. Photographs seen (Wikimedia Commons): "Aerial views of European Union
Capitals - Luxembourg, Luxembourg 14.jpg" (from the air, the south-east shell and the terrace), "Philharmonie Luxembourg
01.jpg" (the entrance side with the north-west shell), "Q976457 Philarmonie du Luxembourg.jpg" (the columns and the brim).

Published: 25 m from the square to the roof (philharmonie.lu); 126 m long at most. Measured on the map and satellite view:
the roof, the oval of glass in it, the shells. Estimated from the photographs: the shells' heights (17 m south-east, 12 m
north-west), the terrace slab at 4 m, the brim 2.2 m thick. One column is drawn for about twenty-two.

`along` is metres east of the pin and `out` metres south of it.
"""
import math

ROOF = [(33.7, 61.9), (37.2, 47), (39.2, 34.8), (40.4, 20.3), (39.5, 7.3), (36, -3.3), (32.4, -11.3), (28.3, -18.4), (24.4, -23.9),
        (19.2, -33), (11.5, -40), (2.5, -44.8), (-7, -47.6), (-14, -48.7), (-20, -48.3), (-30.1, -34), (-33.5, -28), (-36.3, -19.5), (-37.2, -13),
        (-37.6, -4.6), (-36.7, 3.3), (-35.4, 10.1), (-32.5, 18.5), (-26.8, 29.5), (-19.5, 39), (-10.5, 46.8), (0, 52.5), (10, 56.3), (22.6, 59.7)]


def inset(ring, d):
    """The ring drawn in by about d metres, towards its long axis."""
    out = []
    for x, y in ring:
        t = max(0.0, min(1.0, ((x + 14) * 33 + (y + 34) * 74) / (33 ** 2 + 74 ** 2)))
        cx, cy = -14 + 33 * t, -34 + 74 * t
        r = math.hypot(x - cx, y - cy)
        k = max(0.1, (r - d) / r)
        out.append((cx + (x - cx) * k, cy + (y - cy) * k))
    return out


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])
    p = []
    # The hall inside its glass, the columns round it, the roof's brim, and the long oval of glass and terrace on top.
    p.append(part(ring(inset(ROOF, 6.5)), 0, 21.3))
    edge = inset(ROOF, 3.6)
    edge = edge + edge[:1]
    lens = [math.dist(edge[i], edge[i + 1]) for i in range(len(edge) - 1)]
    total, n = sum(lens), 37
    for j in range(n):
        d = total * (j + 0.5) / n
        i = 0
        while d > lens[i]:
            d -= lens[i]
            i += 1
        t = d / lens[i]
        x, y = edge[i][0] + (edge[i + 1][0] - edge[i][0]) * t, edge[i][1] + (edge[i + 1][1] - edge[i][1]) * t
        p.append(part(ring([(x - .45, y - .45), (x + .45, y - .45), (x + .45, y + .45), (x - .45, y + .45)]), 0, 21.3))
    p.append(part(ring(inset(ROOF, 1.2)), 21.3, 22.0))
    p.append(part(ring(ROOF), 22.0, 23.5))

    def oval(w, top):
        c0, c1, pts = (-9.5, -20), (9, 24), []
        b = math.atan2(c1[1] - c0[1], c1[0] - c0[0])
        for k in range(13):
            t = b - math.pi / 2 + math.pi * k / 12
            pts.append((c1[0] + w * math.cos(t), c1[1] + w * math.sin(t)))
        for k in range(13):
            t = b + math.pi / 2 + math.pi * k / 12
            pts.append((c0[0] + w * math.cos(t), c0[1] + w * math.sin(t)))
        return ring(pts)
    p.append(part(oval(17.5, 0), 23.5, 24.3))
    p.append(part(oval(14.0, 0), 24.3, 25.0))
    # The terrace on the south side, a thin slab over the café.
    p.append(part(ring([(-28.8, -46), (-3.7, -50), (24, -52), (35, -51.5), (36, -44), (20, -30), (-20, -40)]), 0, 3.2))
    p.append(part(ring([(-30.1, -46.8), (-29.6, -48.8), (-3.7, -53.4), (24.3, -55.3), (38.2, -55.1), (38.8, -46.3), (20, -30), (-20, -40)]), 3.2, 4.2))

    def shell(ends, peak, top, base, n):
        """A shell in level slices, each drawn in towards the peak beside the hall."""
        for i in range(n):
            f = (i / n) ** 1.25
            p.append(part(ring([(x + (peak[0] - x) * f, y + (peak[1] - y) * f) for x, y in ends]),
                          round(base + (top - base) * i / n, 2), round(base + (top - base) * (i + 1) / n, 2)))
    # The south-east shell, with the chamber music hall, and the smaller one by the entrance.
    shell([(46.6, 4.4), (50.6, -3.8), (52.9, -11.5), (53.6, -17.3), (52.6, -27.8), (50.2, -34.5), (45.2, -41.8), (38.8, -46.3), (27, -48.5), (14, -47.5),
           (19, -36), (27.6, -25.5), (39.1, -8.9)], (28.5, -24), 17.0, 0, 9)
    shell([(-36, 14.6), (-40, 18.9), (-41.9, 22.2), (-42.6, 26.3), (-42, 31.7), (-39.5, 36.7), (-35.9, 39.8), (-30.2, 42.9), (-24.5, 45.4), (-18.8, 47.5),
           (-6, 51.5), (3, 54), (-10.5, 45.5), (-21, 36), (-28.5, 25)], (-28.5, 27), 12.0, 0, 7)
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.###.#',
            '#.#.#.####.',
            '#.#.#######',
            '#.#.#######',
            '###########']
    o = [ring([(-42.6, 26.3), (-41.9, 22.2), (-36, 14.6), (-36.7, 3.3), (-37.6, -4.6), (-37.2, -15.6), (-33.5, -31.7), (-29.6, -48.8), (-3.7, -53.4),
               (24.3, -55.3), (38.2, -55.1), (38.8, -46.3), (45.2, -41.8), (50.2, -34.5), (52.6, -27.8), (53.6, -17.3), (50.6, -3.8), (46.4, 4.5),
               (39.1, -8.9), (36, -3.3), (39.5, 7.3), (40.4, 20.3), (39.2, 34.8), (33.7, 61.9), (22.6, 59.7), (0, 54), (-24.5, 45.4), (-35.9, 39.8), (-42, 31.7)])]
    # Seen from the south, over the terrace, with the larger shell on the right.
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
