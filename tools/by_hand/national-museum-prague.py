"""National Museum, Prague: the Historical Building at the head of Wenceslas Square (Josef Schulz, 1885 to 1891;
reconstructed 2011 to 2018, when both courtyards were roofed in glass).

OpenStreetMap outlines the building well: four wings round two courtyards with a cross wing between them, corner
risalits, a central risalit on Wenceslas Square and one behind, and two small light wells. Its parts are close too, but
the whole outline stands under one gabled roof and the two courts as hipped blocks taller than the wings. Here the
outline is kept (taken from OpenStreetMap, in metres below) and the heights are redrawn. Published (City of Prague,
virtualni.praha.eu): front 104 m long, building 74 m wide, 69 m from the fountain to the top of the cupola; five domes,
four at the corners and one in the centre over the Pantheon. From photographs (pragitecture.eu, the front from Wenceslas
Square and from the north-west corner): a balustraded cornice over a rusticated ground floor and a two-storey order;
square corner pavilions with an attic and a ribbed dome and finial; the central risalit with a pediment, an attic with
sculpture, a square tower with three arched windows a side, a balustrade with four pinnacles, an oval dome and a tall
lantern. Estimated from the photographs against the 69 m: the cornice 28 m, the balustrade 30 m, the corner pavilions'
attic 34 m and dome tops 41 m, the tower 47.5 m, the dome 58 m, the lantern 69 m. The court roofs (glass, just above the
cornice) and the raised roof of the cross wing are as OpenStreetMap places them; their heights are estimates and were
not seen. `along` runs north-east along the front (bearing 48) from the pin at the middle of the building; `out` runs
south-east, so the front on Wenceslas Square is at out = -36 (the portico to -42) and the back on Mezibranska at 34.
"""


def draw(h):
    s = h.site(48, 50.078919, 14.4309678)
    part = h.part
    # The ground the building covers, from OpenStreetMap, with its two light wells.
    rim = [(-54.6, -38.7), (-54.6, -25.6), (-52.5, -25.6), (-52.6, -9.2), (-54.1, -9.1), (-54.1, 7.0), (-52.4, 7.1),
           (-52.4, 23.7), (-54.5, 23.7), (-54.6, 36.1), (-41.7, 36.1), (-41.8, 34.0), (-15.3, 34.0), (-15.2, 39.9),
           (9.8, 40.0), (9.8, 34.0), (36.7, 34.0), (36.6, 36.4), (49.2, 36.4), (49.3, 23.7), (47.2, 23.6), (47.2, 6.9),
           (48.7, 6.9), (48.8, -9.2), (47.4, -9.3), (47.5, -25.7), (49.9, -25.7), (50.0, -38.7), (36.6, -38.8),
           (36.6, -36.3), (10.1, -36.3), (10.1, -40.6), (5.8, -40.6), (5.9, -42.4), (2.3, -42.4), (-10.8, -42.4),
           (-10.8, -40.6), (-15.3, -40.6), (-15.3, -36.4), (-41.7, -36.5), (-41.7, -38.6)]
    wells = [[(-9.4, 20.6), (-13.5, 20.5), (-13.6, 27.9), (-9.4, 27.9)],
             [(8.1, 20.6), (3.8, 20.7), (3.8, 28.0), (8.0, 28.0)]]
    o = [s.ring(rim)] + [s.ring(w) for w in wells]
    p = [[o, 0, 28.0, 0, '', None, 0]]
    # The balustrade round the wings, and low roofs behind it.
    for a0, a1, o0, o1 in ((-41.7, 36.6, -36.4, -21), (-41.7, 36.6, 20, 34), (-54, -39, -25.6, 23.7),
                           (33, 48.5, -25.7, 23.6)):
        p.append(part(s.box(a0, a1, o0, o1), 28.0, 31.0, 1.5, 'hipped'))
    # The two courts under their glass roofs, and the cross wing between them with its raised roof.
    p.append(part(s.box(-39, -18, -21, 20), 28.0, 30.5, 2.5, 'hipped'))
    p.append(part(s.box(14, 33, -21, 20), 28.0, 30.5, 2.5, 'hipped'))
    p.append(part(s.box(-18, 14, -21, 20), 28.0, 31.0, 0, 'flat'))
    p.append(part(s.box(-10, 7, -12, 14), 31.0, 35.0, 3.0, 'hipped'))
    # The middle risalits on the two short sides, a little taller.
    p.append(part(s.box(46, 48.8, -9.2, 6.9), 0, 30.0))
    p.append(part(s.box(-54.1, -51, -9.1, 7.0), 0, 30.0))
    # The four corner pavilions: an attic, a ribbed dome on a short drum, a finial.
    for a0, a1, o0, o1 in ((-54.6, -41.7, -38.7, -25.6), (36.6, 50.0, -38.8, -25.7),
                           (-54.6, -41.7, 23.7, 36.1), (36.6, 49.3, 23.7, 36.4)):
        ac, oc = (a0 + a1) / 2, (o0 + o1) / 2
        p.append(part(s.box(a0, a1, o0, o1), 0, 31.0))
        p.append(part(s.box(ac - 5.5, ac + 5.5, oc - 5.5, oc + 5.5), 31.0, 34.0))
        p.append(part(s.circle(ac, oc, 5.0, 16), 34.0, 41.0, 6.0, 'dome'))
        p.append(part(s.circle(ac, oc, 0.8, 8), 41.0, 44.0, 3.0, 'cone'))
    # The central risalit on Wenceslas Square: the portico to the cornice, the pediment, the attic with its sculpture.
    p.append(part(s.box(-15.3, 10.1, -40.6, -20), 0, 30.0))
    p.append(part(s.box(-10.8, 5.9, -42.4, -21), 0, 35.0, 5.0, 'gabled'))
    p.append(part(s.box(-12.5, 7.5, -38, -20), 30.0, 37.0))
    # The tower: square, three arched windows a side, a balustrade with four pinnacles.
    p.append(part(s.box(-9.8, 5.2, -36.8, -21.2), 37.0, 47.5))
    for a, oo in ((-9.8, -36.8), (5.2, -36.8), (-9.8, -21.2), (5.2, -21.2)):
        p.append(part(s.box(a - 0.8, a + 0.8, oo - 0.8, oo + 0.8), 47.5, 53.0, 3.0, 'pyramidal'))
    # The dome over the Pantheon, and its lantern.
    p.append(part(s.circle(-2.3, -29, 7.0, 24), 47.5, 58.0, 9.5, 'dome'))
    p.append(part(s.circle(-2.3, -29, 1.8, 12), 57.0, 64.0))
    p.append(part(s.circle(-2.3, -29, 1.8, 12), 64.0, 67.0, 3.0, 'dome'))
    p.append(part(s.circle(-2.3, -29, 0.4, 8), 67.0, 69.0, 2.0, 'cone'))
    # Its mark: the front, the central dome and tower between the two corner domes.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '.#..###..#.',
            '###.###.###',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Wenceslas Square, looking south-east up the square to the front.
    return {'o': o, 'p': p, 'v': 138, 'g': mark}
