"""Schloss Ambras, Innsbruck (rebuilt for Archduke Ferdinand II from 1564; the Spanish Hall 1569 to 1572).

Three buildings the museum shows: the Hochschloss on its rock, the Spanish Hall at its foot, and the Unterschloss with
the armouries and the Chamber of Art. Plan: OpenStreetMap's outlines. Heights: measured, from Austria's 1 m laser surface
model (BEV, ALS DSM 2023), all counted from the forecourt between the buildings at 641 m. The castle's own ground is 11 m
higher, and as the atlas's map is flat, that rock is part of the drawn walls; the garden under the Spanish Hall lies 3 to
5 m lower and is not drawn. Hochschloss: eaves 27.5, roof walk 31, the tower's cap 41 in the laser model with a finial
above it (estimate, 43). Spanish Hall 11 to 12.5, Unterschloss ridges 13 to 18. The tower's stages, the pleated roof of
nine small gables (counted on photographs, so near rather than exact) and the gatehouse's steep roof are from
photographs at austria-forum.org and satellite imagery. Farm sheds and the later stores in the park are left out.
`along` runs east-southeast, `out` south-southwest toward the Unterschloss.
"""


def draw(h):
    s = h.site(105, 47.2567, 11.4350)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    # The Hochschloss: a ring of ranges round a long court, its roof rising from the eave to a flat walk.
    outer = [(21.3, 20.5), (24.2, 19.2), (22.8, 14.8), (21.9, 11.9), (20.8, -1), (16.6, -1.8), (-7.5, -9.9), (-19.1, -10.7), (-24.9, -8.7),
             (-29.1, -4.4), (-28.8, 18.3), (-20.3, 23.6), (-10, 28.2)]
    court = [(-12.2, 2.4), (-13.7, 11.7), (8.7, 15.1), (10.2, 5.6)]
    ca, co = -3, 8.5
    for f, z0, z1 in ((1, 0, 27.5), (.93, 27.5, 29.2), (.86, 29.2, 31)):
        ring = s.ring([(ca + (a - ca) * f, co + (o - co) * f) for a, o in outer])
        p.append([[ring, s.ring(court)], z0, z1, 0, '', None, 0])
    add(court, 0, 12)
    # The north-east tower and the clock tower over the court's west end.
    add([(19, -4), (23.8, -4.7), (26.4, -2), (26, 2.4), (21, 6), (19, 5)], 0, 31.6, 3.2, 'pyramidal')
    p.append(h.part(s.circle(-18, 14.4, 2.6, 8), 27, 35))
    p.append(h.part(s.circle(-18, 14.4, 3.1, 8), 35, 37.5, 2.5, 'dome'))
    p.append(h.part(s.circle(-18, 14.4, 1.5, 8), 37, 39.3))
    p.append(h.part(s.circle(-18, 14.4, 1.8, 8), 39.3, 41.3, 2, 'onion'))
    p.append(h.part(s.circle(-18, 14.4, .3, 6), 41.2, 43))
    # The gatehouse with its steep roof and the long range beside the ramp.
    add([(-49.9, 12.9), (-53.4, 22.7), (-45.9, 25.4), (-42.3, 15.6)], 0, 23.5, 6.5, 'hipped')
    add([(-34.7, -3.9), (-42.7, -6.9), (-49.9, 12.9), (-42.3, 15.6)], 0, 17.3, 4.5, 'gabled')
    # The Spanish Hall: the long body, its porch, and nine small gables across it.
    add([(-12.8, 35.6), (-28.2, 43), (-22.4, 54.2), (24, 31.9), (22.8, 29.5), (25.4, 28.2), (21.3, 20.5), (18.7, 21.2), (-10, 28.2), (-11.6, 27.7)], 0, 10.8)
    add([(-31.3, 45.5), (-27.8, 43.8), (-22.4, 54.2), (-26, 55.7)], 0, 3)
    u, v, n = (.901, -.433), (.433, .901), 9
    w = 51.4 / n
    at = lambda x, y: (-22.4 + x * u[0] - y * v[0], 54.2 + x * u[1] - y * v[1])
    for i in range(n):
        q = h.part(s.ring([at(i * w, 0), at(i * w + w, 0), at(i * w + w, 11.8), at(i * w, 11.8)]), 10.8, 12.6, 1.8, 'gabled')
        p.append(q)
    # The Unterschloss: the high north range, the west and south ranges, the gate block, the great barn-roofed east range.
    add([(-81, 89.7), (-46.5, 75.5), (-42.1, 96.9), (-78.5, 100)], 0, 9)
    add([(-81.5, 91), (-71.8, 86.5), (-46.5, 76.5), (-42.8, 93.5), (-67, 102.5), (-79.3, 105)], 0, 17.8, 8, 'hipped')
    add([(-82, 97.7), (-67.5, 101), (-61.7, 127.2), (-63, 134), (-71.5, 137.5)], 0, 13.2, 4, 'gabled')
    add([(-73, 129), (-61.7, 127.2), (-34, 131.5), (-39, 142.2), (-71.5, 137.5)], 0, 13.2, 4, 'gabled')
    add([(-47, 143), (-42, 137), (-31, 141), (-38.3, 151.4), (-47.9, 146.5)], 0, 13.2, 3.5, 'hipped')
    add([(-12.5, 98.5), (-0.4, 109.4), (-15, 126.8), (-28.1, 116.1)], 0, 17.5, 8, 'gabled')
    add([(-28.1, 116.1), (-13.5, 123.8), (-25.9, 148.3), (-38, 139)], 0, 17.8, 8, 'gabled')
    o = [s.ring([(21.3, 20.5), (24.2, 19.2), (21, 6), (26, 2.4), (26.4, -2), (23.8, -4.7), (20.7, -4.9), (16.6, -1.8), (-7.5, -9.9), (-19.1, -10.7),
                 (-24.9, -8.7), (-29.1, -4.4), (-28.8, 18.3), (-20.3, 23.6), (-11.6, 27.7), (-12.8, 35.6), (-28.2, 43), (-22.4, 54.2),
                 (24, 31.9), (22.8, 29.5), (25.4, 28.2)])]
    # Its mark: the castle on top with its tower, the long Spanish Hall below it.
    mark = ['..#........',
            '..#........',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden, looking north at the Spanish Hall with the castle above it.
    return {'o': o, 'p': p, 'v': 352, 'g': mark}
