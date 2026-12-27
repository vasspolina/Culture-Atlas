"""Pereslavl-Zalessky Museum-Reserve in the Goritsky Monastery, 4 Muzeiny Lane, Pereslavl-Zalessky.

The museum has had the whole walled monastery on the hill since 1919, so the ensemble is drawn: the seven-domed Dormition
Cathedral with its two octagonal chapels and round apse, All Saints' Church with its refectory, the four-tier bell tower
over the Epiphany church in the east wall, the Holy Gates with St Nicholas's church on top in the south-east corner, the
former church school, the walls, three round corner towers and the little belfry on the north wall.

Sources: OpenStreetMap (relation 10165708 and the buildings inside it: outlines); photographs of every main building
(Russia Beyond, W. Brumfield and S. Prokudin-Gorsky; rusmania.com); Esri World Imagery. Dates: the bell tower 1768-1777
(OpenStreetMap), the ensemble 17th and 18th centuries (Wikipedia).
Measured: the outlines (OSM). Read off the photographs with the mapped fronts as the scale, so good to a metre or two:
cathedral aisles 8.4 m, main walls 19.7 m, middle dome 37 m; All Saints 18.5 m to the eaves; gate church 11.5 m. The bell
tower (20 m to the eaves, about 31 m with its cupola) is the least certain: two photographs give 17 and 23 m. Walls:
OpenStreetMap gives 8 m; the north one looks lower from inside and is drawn at 6 m. Estimated: the places of the smaller
domes, the corner towers' heights, the two sheds. Two small wooden chapels brought to the yard are left out.

`along` runs with the churches' cross axis, a little east of north (bearing 11.4); `out` eastwards, to their altars.
Rings given in OpenStreetMap's own positions are metres east and north of the pin's place.
"""


def draw(h):
    g = h.site(0, 56.72083, 38.82389)
    s = h.site(11.4, 56.72083, 38.82389)
    P = h.part

    def E(pts):
        return g.ring([(n, e) for e, n in pts])

    p = []

    def cupola(f, a, o, r, z0, z1, z2, k=1.18, n=8):
        """A drum from z0 to z1 and an onion on it up to z2."""
        p.append(P(f.circle(a, o, r, n), z0, z1))
        p.append(P(f.circle(a, o, r * k, 20), z1, z2, z2 - z1, 'onion'))

    # --- the Dormition Cathedral
    p.append(P(s.ring([(66.8, 23.8), (66.8, 48), (97.0, 48), (97.2, 25.8), (71, 25.8), (71, 23.8)]), 0, 8.4))
    p.append(P(s.box(66.6, 97.2, 25.4, 48.5), 8.4, 10.6, 2.2, 'hipped'))
    p.append(P(s.box(71.6, 92.4, 26.6, 47.6), 0, 19.7))
    p.append(P(s.box(71.2, 92.8, 26.2, 48.0), 19.7, 24.2, 4.4, 'hipped'))
    cupola(s, 82.0, 37.1, 3.0, 20.5, 29.8, 37.0, 1.16)
    p.append(P(s.circle(82.0, 37.1, 0.15, 6), 36.5, 40.0))
    for a in (74.6, 89.4):
        for o in (29.8, 44.4):
            cupola(s, a, o, 1.75, 19.7, 24.6, 29.6)
    # the round apse on its arcaded gallery
    p.append(P(s.arc(82.0, 47.6, 0.1, 12.2, 22, 158, 16), 0, 3.4))
    p.append(P(s.arc(82.0, 47.6, 0.1, 10.0, 0, 180, 16), 3.4, 11.4))
    p.append(P(s.circle(82.0, 47.8, 8.6, 24), 11.4, 15.4, 4.0, 'dome'))
    # the two octagonal chapels beside it
    for a in (70.0, 93.8):
        p += [P(s.circle(a, 50.6, 5.5, 8), 0, 3.4), P(s.circle(a, 50.6, 4.7, 8), 3.4, 9.6), P(s.circle(a, 50.6, 4.4, 8), 9.6, 11.4),
              P(s.circle(a, 50.6, 4.5, 8), 11.4, 15.4, 4.0, 'dome')]
        cupola(s, a, 50.6, 1.45, 14.8, 18.8, 23.0)
    p.append(P(s.box(62.7, 66.8, 34.3, 41.5), 0, 1.6))          # steps to the south door

    # --- All Saints' Church and the refectory
    saints = s.ring([(91.4, -50.8), (80.9, -50.8), (80.9, -47.1), (83.7, -47.1), (83.7, -44), (69, -44), (69, -16.9), (73.3, -16.9),
                     (73.3, -6.6), (66.4, -6.6), (66.4, 2), (97.4, 1.6), (97.2, -18), (103.9, -18), (103.8, -32.7), (96.5, -32.7),
                     (96.4, -42.1), (90.2, -42.1), (90.2, -46.3)])
    p.append(P(saints, 0, 9.2))
    p.append(P(s.box(68.7, 96.8, -44.2, -20.0), 9.2, 13.0, 3.8, 'hipped'))
    p.append(P(s.box(66.1, 97.6, -7.0, 2.2), 9.2, 11.4, 2.2, 'hipped'))
    p.append(P(s.box(75.0, 89.0, -21.0, -7.6), 0, 18.5))
    p.append(P(s.box(74.6, 89.4, -21.4, -7.2), 18.5, 20.6, 2.1, 'hipped'))
    cupola(s, 82.0, -14.3, 1.35, 19.0, 23.6, 28.2, 1.2)
    for a in (77.0, 87.0):
        for o in (-19.0, -9.6):
            cupola(s, a, o, 1.05, 18.5, 22.4, 26.2, 1.25)
    for a, r in ((77.4, 2.5), (82.0, 2.9), (86.6, 2.5)):         # its three altars
        p.append(P(s.circle(a, 1.4, r, 16), 0, 9.4))
        p.append(P(s.circle(a, 0.6, r, 16), 9.4, 11.4, 2.0, 'dome'))

    # --- the Epiphany church and the bell tower over it
    gate = E([(94.6, 1.7), (73.7, 8.0), (73.2, 6.2), (69.4, 7.4), (67.6, 1.3), (71.4, 0.2), (70.8, -1.8), (91.6, -8.1)])
    p.append(P(gate, 0, 8.0))
    c = g.at(0.8, 79.8)
    t = h.site(107, c[1], c[0])
    for r, z0, z1 in ((5.0, 0, 9.6), (4.7, 9.6, 14.8), (4.4, 14.8, 20.0)):
        p.append(P(t.box(-r, r, -r, r), z0, z1))
        p.append(P(t.box(-r - 0.3, r + 0.3, -r - 0.3, r + 0.3), z1 - 0.4, z1))
    p.append(P(t.box(-4.4, 4.4, -4.4, 4.4), 20.0, 24.4, 4.4, 'dome'))
    cupola(t, 0, 0, 1.35, 23.8, 27.4, 31.0)

    # --- the Holy Gates with St Nicholas's church above
    p.append(P(E([(46.4, -87.7), (46.4, -76.1), (56.5, -76.1), (56.5, -73.7), (63.1, -73.7), (63.1, -87.6)]), 0, 8.0))
    p.append(P(g.box(-86.8, -77.2, 49.2, 56.6), 8.0, 11.5))
    p.append(P(g.box(-87.1, -76.9, 48.9, 56.9), 11.5, 12.6, 1.1, 'hipped'))
    p.append(P(g.circle(-82, 52.9, 1.1, 8), 12.0, 13.8))
    cupola(g, -82, 52.9, 0.65, 13.8, 14.8, 16.6, 1.2)

    # --- the former church school, the bath house and the shed by the west wall
    p.append(P(E([(-53.6, 79.9), (-51.0, 93.3), (-49.9, 99.2), (-39.8, 97.2), (-38.2, 105.6), (-30.8, 104.1), (-33.1, 92.5),
                  (-36.7, 93.2), (-39.9, 77.2)]), 0, 7.0))
    p.append(P(s.box(83.2, 97.6, -55.5, -41.2), 7.0, 9.6, 2.6, 'hipped'))
    p.append(P(E([(-94.6, 14.3), (-91.7, 23.2), (-80.9, 19.7), (-82.6, 14.5), (-85.7, 15.5), (-86.9, 11.8)]), 0, 3.5))
    p.append(P(E([(-86.1, 63.0), (-74.9, 86.0), (-65.7, 81.4), (-72.4, 67.7), (-77.5, 70.2), (-78.5, 68.2), (-73.3, 65.6), (-76.8, 58.5)]), 0, 3.5))

    # --- the walls, clockwise from the gates
    W = [([(46.4, -87.7), (20.0, -92.5), (-39.2, -103.3), (-48.6, -103.4), (-125.9, -76.8), (-125.6, -74.8), (-48.2, -101.4), (-39.4, -101.4), (46.4, -85.6)], 8.0),
         ([(-130.4, -70.2), (-107.8, 23.2), (-72.7, 95.2), (-71.0, 94.1), (-105.8, 22.6), (-128.4, -70.6)], 8.0),
         ([(-65.2, 103.6), (-24.4, 115.3), (4.4, 115.2), (40.1, 106.7), (39.6, 104.8), (4.2, 113.2), (-23.9, 113.4), (-63.9, 101.9)], 6.0),
         ([(44.8, 105.5), (112.8, 86.8), (112.7, 84.7), (44.3, 103.5)], 6.0),
         ([(117.5, 80.8), (92.0, 2.5), (90.0, 3.1), (115.6, 81.2)], 7.0),
         ([(89.1, -7.4), (84.1, -20.6), (63.1, -75.8), (61.7, -75.8), (61.7, -73.6), (87.2, -6.8)], 8.0)]
    for pts, z in W:
        p.append(P(E(pts), 0, z))
    # round corner towers
    for e, n, r in ((-130.4, -75.0, 4.7), (-68.9, 99.4, 5.7), (117.6, 85.7, 4.9)):
        p += [P(g.circle(n, e, r, 20), 0, 8.4), P(g.circle(n, e, r + 0.3, 20), 8.4, 13.0, 4.6, 'dome'), P(g.circle(n, e, 0.5, 8), 12.8, 15.4, 2.0, 'cone')]
    # the belfry on the north wall
    p.append(P(E([(40.1, 106.7), (38.9, 102.2), (43.7, 101.0), (44.8, 105.5)]), 0, 9.4))
    p.append(P(E([(40.3, 106.9), (39.0, 102.0), (43.5, 100.8), (44.8, 105.7)]), 9.4, 12.2, 2.8, 'dome'))
    cupola(g, 103.9, 41.9, 0.5, 11.8, 13.2, 14.8, 1.2)

    grounds = E([(112.8, 88), (4.4, 115.2), (-24.4, 115.3), (-65.2, 103.8), (-74.6, 99.3), (-107.8, 23.2), (-130.4, -70.2), (-135, -75),
                 (-130.4, -79.7), (-48.6, -103.4), (-39.2, -103.3), (20.0, -92.5), (46.4, -87.7), (63.1, -87.6), (63.1, -75.8),
                 (84.1, -20.6), (94.6, 1.7), (117.5, 80.8), (122.4, 85.5)])
    return {
        'o': [grounds],
        'p': p,
        'v': 322,
        'g': ['.....#.....',
              '..#.###.#..',
              '.##.###.##.',
              '.##..#..##.',
              '.#########.',
              '.#.#.#.#.#.',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########'],
    }
