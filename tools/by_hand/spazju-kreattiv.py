"""Spazju Kreattiv, in Saint James Cavalier, Valletta: a five-sided gun platform of the Knights with leaning stone walls.

The outline is OpenStreetMap's. The roof, with the round tops of the two old water cisterns (now the theatre and the
atrium), its parapet and the few low blocks on it, is traced from the Esri satellite view (0.24 m to the pixel) and moved
6 m east, by which the picture leans. The walls, with a moulding half-way up and another under the parapet, are from
photographs from Castille Square, Triq Girolamo Cassar and the Royal Opera House ruin (Wikimedia Commons). Theatre Projects,
who built the theatre, give the cavalier a height of over 18 m; that is not what stands above the square, where people and
a car beside the wall give 13 to 14 m, the height drawn. Estimated: the heights of the things on the roof, and how much
the walls lean in. The low house against the east wall is not part of the fort and is left out.
Points are (east, north) in metres from the pin.
"""


def draw(h):
    s = h.site(0)
    p = []

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def add(pts, base, top, roof=0, shape=''):
        p.append(h.part(ring(pts), base, top, roof, shape))

    # Clockwise from the northern corner.
    outline = [(-17.7, 38.6), (36.4, 5.7), (28.6, -13.1), (19.6, -30.3), (-19.4, -33.5), (-37.2, 0.5)]

    def inset(pts, m):
        """The outline moved in by m metres, each wall parallel to itself."""
        r, k = [], len(pts)
        for i in range(k):
            a, b, c = pts[i - 1], pts[i], pts[(i + 1) % k]
            n = []
            for u, w in ((a, b), (b, c)):
                dx, dy = w[0] - u[0], w[1] - u[1]
                d = (dx * dx + dy * dy) ** 0.5
                n.append((dy / d, -dx / d))
            f = m / (1 + n[0][0] * n[1][0] + n[0][1] * n[1][1])
            r.append((b[0] + (n[0][0] + n[1][0]) * f, b[1] + (n[0][1] + n[1][1]) * f))
        return r

    # The walls lean in: four courses, with the two mouldings between them.
    add(outline, 0, 3.2)
    add(inset(outline, 0.45), 3.2, 6.4)
    add(inset(outline, 0.6), 6.4, 6.9)
    add(inset(outline, 0.95), 6.9, 11.6)
    add(inset(outline, 0.75), 11.6, 12.0)
    add(inset(outline, 1.2), 12.0, 12.6)
    # The parapet round the platform.
    a, b = inset(outline, 1.2), inset(outline, 2.6)
    for i in range(6):
        j = (i + 1) % 6
        add([a[i], a[j], b[j], b[i]], 12.6, 13.8)
    # The two cisterns' round tops.
    for e, n in ((-17.0, -6.5), (0.5, -15.5)):
        p.append(h.part(s.circle(n, e, 8.4), 12.6, 13.2))
        p.append(h.part(s.circle(n, e, 7.6), 13.2, 13.5))
    # The raised walk along the north-eastern side and the vaulted head of the ramp behind it.
    add([(-10.5, 27.0), (23.5, 7.5), (21.5, 4.0), (-12.5, 23.5)], 12.6, 13.6)
    add([(-7.5, 10.5), (3.5, 4.5), (1.5, 0.8), (-9.5, 6.8)], 12.6, 15.2, 1.2, 'gabled')
    # The stair head and the plant along the western side.
    add([(-24.5, 17.0), (-18.5, 14.0), (-21.5, 7.5), (-27.5, 10.5)], 12.6, 15.0)
    add([(-20.0, 33.0), (-14.0, 30.5), (-16.5, 25.5), (-22.5, 28.0)], 12.6, 14.4)
    # Its mark: the blank five-sided wall with its door.
    mark = ['...........',
            '..######...',
            '.#########.',
            '###########',
            '...........',
            '###########',
            '###########',
            '######..###',
            '######..###']
    # From Castille Square, at the corner in the photographs.
    return {'o': [ring(outline)], 'p': p, 'v': 315, 'g': mark}
