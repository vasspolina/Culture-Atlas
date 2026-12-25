"""Brooklyn Museum, 200 Eastern Parkway (McKim, Mead & White, 1893-1927; entrance pavilion Polshek Partnership, 2004).

Measured: New York City's 3D building model (NYC 3D Buildings, Brooklyn scene layer, building 235130) gives the plan and
every roof of the old building: wings 33.6 m at the wall with a glazed ridge at 35.5, stepped end pavilions to 38.8,
the block behind the portico 38 to 39, the drum and its rings to 44.7, the dome to 50.2, the pediment's ridge 32.4, the
rear building 37.1, its court roof 27.6 with a glass pyramid to 32.5, the low east annexe 6.6. The city's footprint file
says the same of the top: 164.13 ft (50.0 m) above ground at 151 ft. Heights here are above that ground.
Photographs (Wikimedia Commons: the straight view across Eastern Parkway, file 52302523214, and three oblique ones from the
north-east and north-west) and the city's 2024 aerial photograph show the six Ionic columns under a pediment set against the
taller square block, the drum and stepped dome, the end pavilions' stepped tops, and the glass entrance: a flat canopy
rim, glass steps rising to a walk in front of the portico, a small canopy over the doors, and terraced seats on the east.
The entrance's radii (40.5, 37, 28 m, centred under the dome) are read off OpenStreetMap's outline (way 1432069915) and
the aerial view.
Estimated from the straight view: the heights of the entrance pavilion (rim 6 m, inner walk 9.5 m), of its door canopy
and of the seats, the underside of the pediment (23 m) and its slope, the columns' feet (hidden behind the glass).
`along` runs with the Eastern Parkway facade, west to east (bearing 105.4); `out` runs away from the parkway, to the
south; the wings' front stands at out = -21.5, the portico's at -35, the glass pavilion's arc reaches -56.
"""


def draw(h):
    s = h.site(105.4)
    part = h.part
    box = s.box
    p = []

    def gable(ring, base, top, roof, across=0):
        q = part(ring, base, top, roof, 'gabled')
        q[6] = across
        p.append(q)

    # The two wings on the parkway, 14 m deep, under long glazed roofs.
    gable(box(-102.6, -59.0, -21.5, -8.0), 0, 35.5, 1.9)
    gable(box(-28.7, 15.5, -21.5, -9.0), 0, 35.5, 1.9)
    # The end pavilions, their tops stepping in to a small glass pyramid.
    for a0, a1 in ((-118.4, -102.6), (15.5, 31.5)):
        p.append(part(box(a0, a1, -22.8, -7.2), 0, 33.6))
        low = 33.6
        for inset, top in ((0.9, 35.5), (1.8, 36.3), (3.4, 37.4)):
            p.append(part(box(a0 + inset, a1 - inset, -22.8 + inset, -7.2 - inset), low, top))
            low = top
        p.append(part(box(a0 + 4.2, a1 - 4.2, -18.6, -11.4), low, 38.8, 1.4, 'pyramidal'))
    # Behind the west pavilion, and between the west wing and the central block.
    p.append(part(box(-117.5, -97.7, -7.2, -1.8), 0, 34.5))
    p.append(part(box(-67.0, -59.0, -8.0, -0.3), 0, 33.6))
    # The square central block, the low drum and the stepped dome.
    p.append(part(s.ring([(-57.8, -30.0), (-30.0, -30.0), (-30.0, -22.0), (-28.7, -22.0), (-28.7, -0.6), (-59.0, -0.6),
                          (-59.0, -22.0), (-57.8, -22.0)]), 0, 38.0))
    p.append(part(s.circle(-43.8, -15.0, 10.9), 38.0, 43.2))
    p.append(part(s.circle(-43.8, -15.0, 10.1), 43.2, 44.0))
    p.append(part(s.circle(-43.8, -15.0, 9.4), 44.0, 50.2, 5.5, 'dome'))
    p.append(part(box(-46.9, -39.6, -0.6, 7.3), 0, 41.0))
    p.append(part(box(-39.6, -32.0, -0.6, 2.3), 0, 37.1))
    # The portico: six columns on a porch, the pediment facing the parkway.
    p.append(part(box(-57.8, -30.0, -35.0, -30.0), 0, 9.5))
    for i in range(6):
        p.append(part(s.circle(-43.9 + 4.88 * (i - 2.5), -33.9, 0.9, 12), 9.5, 23.0))
    gable(box(-57.8, -30.0, -35.1, -30.0), 23.0, 32.4, 6.0, 1)
    # The rear building round its court, and the glazed gallery along its east side.
    a0, a1, b0, b1, c = -20.9, 7.8, 0.5, 29.2, 3.6
    p.append(part(box(-28.7, 17.5, -9.0, b0), 0, 37.1))
    p.append(part(box(-32.0, a0, b0, 31.0), 0, 37.1))
    p.append(part(box(a1, 17.5, b0, 31.0), 0, 37.1))
    p.append(part(box(a0, a1, b0, b1), 0, 27.6))
    for x, y, u, v in ((a0, b0, c, c), (a1, b0, -c, c), (a0, b1, c, -c), (a1, b1, -c, -c)):
        p.append(part(s.ring([(x, y), (x + u, y), (x, y + v)]), 27.6, 37.1))
    p.append(part(box(a0, a1, b1, 31.0), 0, 37.1))
    p.append(part(box(-16.9, 3.9, 4.6, 25.1), 27.6, 32.5, 3.4, 'pyramidal'))
    p.append(part(box(-29.0, 17.5, 31.0, 38.0), 0, 37.1))
    gable(box(17.5, 30.4, -7.2, 38.0), 0, 35.5, 1.9)
    p.append(part(box(-32.1, 33.0, 38.0, 57.5), 0, 37.1))
    # The low annexe on the east.
    p.append(part(box(30.4, 47.8, -2.3, 39.0), 0, 6.6))
    # The glass entrance of 2004: the lobby under its flat rim, then glass steps up to the walk before the portico.
    ca, co = -43.9, -15.9
    p.append(part(s.arc(ca, co, 12, 35.0, 209, 331), 0, 4.8))
    p.append(part(s.arc(ca, co, 12, 40.5, 209, 331, 36), 4.8, 6.0))
    low = 6.0
    for radius, top in ((37.0, 6.9), (34.0, 7.8), (31.0, 8.7), (28.0, 9.5)):
        p.append(part(s.arc(ca, co, 12, radius, 209, 331, 36), low, top))
        low = top
    p.append(part(s.arc(ca, co, 40.5, 44.5, 236, 254, 6), 4.8, 5.4))
    # The terraced seats that climb to the rim from the east.
    for radius, top in ((45.0, 4.8), (49.5, 3.6), (54.0, 2.4), (58.5, 1.2)):
        p.append(part(s.arc(ca, co, radius - 4.5, radius, 303, 327, 10), 0, top))
    # The ground the building covers, as OpenStreetMap outlines it (along, out).
    outline = [(-118.1, -21.9), (-117.9, -6.2), (-117.2, -6.2), (-117.3, 3.5), (-88.0, 2.5), (-87.9, 1.2), (-78.7, 1.2),
               (-78.8, -0.1), (-66.6, -0.2), (-66.5, 7.2), (-31.9, 6.6), (-31.4, 32.3), (-28.7, 32.2), (-28.6, 39.0),
               (-31.8, 39.0), (-31.7, 58.5), (33.4, 58.2), (33.4, 45.5), (31.4, 45.5), (31.3, 39.8), (48.4, 40.1),
               (47.7, -1.5), (33.4, -1.3), (33.5, -6.4), (32.0, -6.5), (31.9, -21.9), (15.8, -21.8), (15.8, -21.0),
               (10.8, -20.8), (-10.1, -20.7), (-9.6, -23.6), (-11.3, -27.2), (-13.0, -31.3), (-7.9, -34.4),
               (-10.4, -38.7), (-14.2, -43.8), (-19.4, -48.4), (-24.3, -51.3), (-33.0, -54.9), (-40.9, -56.2),
               (-48.9, -56.3), (-58.0, -54.3), (-62.6, -51.9), (-67.3, -49.4), (-73.4, -44.4), (-78.5, -37.9),
               (-68.1, -31.0), (-70.1, -28.2), (-70.7, -26.3), (-65.7, -24.8), (-63.5, -21.1), (-63.5, -20.7),
               (-96.9, -20.6), (-96.9, -21.1), (-102.1, -21.0), (-102.1, -22.0)]
    o = s.ring(outline)
    # Its mark: the saucer dome over the pediment and the long colonnaded front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Eastern Parkway: the camera looks south-southwest at the north front.
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
