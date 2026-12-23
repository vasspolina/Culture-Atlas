"""Cooper Hewitt, Smithsonian Design Museum: the Andrew Carnegie Mansion, 2 East 91st Street (Babb, Cook & Willard,
1899-1902; museum since 1976, Hardy Holzman Pfeiffer; renovated 2014).

From two Wikimedia Commons photographs ("Cooper-Hewitt 5th 90 jeh.jpg", the west and south fronts from Fifth Avenue
and 90th Street; "Cooper Hewitt (48059131921).jpg", the south front from the garden) and the building's Wikipedia
article: a 3 1/2-storey brick and limestone block, eleven bays on 91st Street and on the garden, five on Fifth Avenue
(published), a rusticated ground floor, a modillioned cornice with a balustrade and urns, a low roof behind it with
arched copper dormers and tall brick chimneys (seen), a service wing on the north part of the east side and a
metal-and-glass conservatory south of it (published), and the two-storey passage of the 1990s to 9 East 90th Street
(published). The garden fills the rest of the lot to the south and west; it is ground, not drawn. The footprint is
OpenStreetMap's (way 266926168), which fits the photographs. Heights are estimates: OpenStreetMap gives 23 m; the cornice
at about 17 m, the balustrade 18.3 m, the roof ridge 22 m, the chimneys 24.5 m; the service wing 13 m, the conservatory
about 8.5 m to its glass roof, the passage 8 m. The townhouses on 90th Street (9 and 11 East 90th) are not drawn.
`along` runs east along 91st Street from the pin (bearing 119); `out` runs south, towards the garden and 90th Street.
The main block stands from along -34 (Fifth Avenue side) to 6.5, out -11.5 (91st Street) to 9.8 (the garden).
"""

OUTLINE = [
    (-73.9576082, 40.7840908), (-73.9575298, 40.7841986), (-73.9575607, 40.7842116), (-73.9575568, 40.7841973),
    (-73.9575925, 40.7841486), (-73.9575972, 40.7841462), (-73.9576028, 40.784146), (-73.9576442, 40.7841633),
    (-73.957648, 40.7841675), (-73.9576487, 40.7841701), (-73.9576473, 40.7841751), (-73.9576437, 40.7841801),
    (-73.9576768, 40.784194), (-73.9576823, 40.7841864), (-73.957751, 40.7842153), (-73.9577568, 40.7842074),
    (-73.9580402, 40.7843265), (-73.9580346, 40.7843343), (-73.9581021, 40.7843627), (-73.9579897, 40.7845172),
    (-73.9579171, 40.7844866), (-73.9579133, 40.7844919), (-73.9576322, 40.7843738), (-73.957636, 40.7843686),
    (-73.95757, 40.7843408), (-73.9575894, 40.7843141), (-73.9575569, 40.7843005), (-73.9575428, 40.7843198),
    (-73.9574197, 40.7842681), (-73.9574713, 40.7841971), (-73.9574847, 40.7842027), (-73.9575017, 40.7841793),
    (-73.9574845, 40.7841721), (-73.9574938, 40.7841593), (-73.9574699, 40.7841493), (-73.9575349, 40.78406),
]


def draw(h):
    s = h.site(119, 40.784284, -73.957699)
    part = h.part
    p = []
    a0, a1, o0, o1 = -34.0, 6.5, -10.8, 8.8
    cornice, rail = 17.0, 18.3
    # The main block to the cornice, with the slight projections of the nine middle bays on both long fronts,
    # and the middle of the east side, where the wing and the conservatory join.
    p.append(part(s.box(a0, a1, o0, o1), 0, cornice))
    p.append(part(s.box(-27.2, 0.0, -11.5, o0), 0, cornice))
    p.append(part(s.box(-27.4, 0.0, o1, 9.8), 0, cornice))
    p.append(part(s.box(a1, 9.6, -7.4, 7.9), 0, cornice))
    # The balustrade round the roof.
    t = 0.45
    for box in ((a0, a1, o0, o0 + t), (a0, a1, o1 - t, o1), (a0, a0 + t, o0, o1), (a1 - t, a1, o0, o1)):
        p.append(part(s.box(*box), cornice, rail))
    # The low roof behind it.
    p.append(part(s.box(a0 + 1.6, a1 - 1.6, o0 + 1.6, o1 - 1.6), cornice, 22.0, 4.6, 'hipped'))
    # Arched copper dormers on the two long fronts, and two on Fifth Avenue.
    for a in (-30.0, -23.5, -17.0, -10.5, -4.0, 2.5):
        p.append(part(s.box(a - 0.9, a + 0.9, o0 + 1.7, o0 + 3.3), cornice, 20.0, 1.0, 'round'))
        p.append(part(s.box(a - 0.9, a + 0.9, o1 - 3.3, o1 - 1.7), cornice, 20.0, 1.0, 'round'))
    for o in (-3.5, 1.5):
        p.append(part(s.box(a0 + 1.7, a0 + 3.3, o - 0.9, o + 0.9), cornice, 20.0, 1.0, 'round'))
    # Tall brick chimneys.
    for a in (-31.0, -18.5, -2.5):
        for o in (-6.5, 4.5):
            p.append(part(s.box(a - 1.0, a + 1.0, o - 0.7, o + 0.7), cornice, 24.5))
    # The service wing, east of the north half.
    p.append(part(s.ring([(9.6, -9.9), (21.4, -9.9), (21.5, -0.8), (9.6, -0.8)]), 0, 13.0))
    p.append(part(s.box(6.4, 9.6, -10.8, -7.4), 0, 13.0))
    # The conservatory: a stone base, glass walls and a curved glass roof.
    p.append(part(s.box(9.7, 15.2, -0.8, 9.5), 0, 8.5, 2.2, 'round'))
    # The passage south-east to the townhouses on 90th Street.
    p.append(part(s.ring([(14.1, 1.4), (17.1, 1.4), (17.1, 3.8), (24.2, 3.8), (24.2, 15.1), (17.1, 15.1), (15.2, 8.8),
                          (15.2, 2.6)]), 0, 8.0))
    p.append(part(s.ring([(20.2, -0.8), (21.5, -0.8), (21.9, 2.1), (21.9, 3.8), (17.1, 3.8), (17.1, 1.4), (20.2, 1.4)]),
                  0, 8.0))
    mark = [
        '...........',
        '.#...#...#.',
        '.#.#.#.#.#.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    o = [[round(x, 7), round(y, 7)] for x, y in OUTLINE]
    return {'o': [o + [o[0]]], 'p': p, 'v': 55, 'g': mark}
