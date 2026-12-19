"""Museu de Arte do Rio (MAR), Praça Mauá, Rio de Janeiro: the Palacete Dom João VI (eclectic, 1916) and the modernist
block beside it, once used by the Mariano Procópio bus terminal, joined on top by a wave-shaped concrete canopy
(Bernardes + Jacobsen Arquitetura, opened 1 March 2013).

The Museu do Amanhã on the pier nearby is a separate building with its own drawing (museu-do-amanha.py); it is not
part of this one.

Sources: OpenStreetMap's outlines of both buildings (way 49657400 "Museu de Arte do Rio", the palacete, and way
49657406 "Escola do Olhar", the modernist block); Esri World Imagery, near vertical, which shows the palacete's
tiled hip roofs at the north end of its outline and the canopy's white slab over the block and the south third of the
palacete; Wikimedia Commons photographs "MauaSquare2.jpg" (the east fronts across the square), "Museu de Arte do Rio
1.jpg" (palacete and canopy from the south-east), "Museu de Arte do Rio 2.jpg" (the block's louvred east front on
pilotis), "Museu de Arte do Rio - MAR (8728606585).jpg" (the block's south-east corner from below) and "Palacete Dom
João VI 01.jpg" (the palacete's east front before the conversion, its dome over the central bay). Published: the
site of 2,300 m2, the canopy of about 800 tonnes of concrete. Footprints from OpenStreetMap, checked against the
imagery: the palacete 53 by 20 m, the block 49 by 15 m, 9 m apart; the canopy's plan, 67 by 25 m, measured on the
imagery. Every height is estimated from the photographs: the palacete's four storeys to a cornice at 21 m, its tiled
roof to 24.5 m and the dome over the central bay of the east front to 30 m; the block's open ground floor of pilotis
to 6 m, four louvred floors to 22 m and a glazed top floor to 26 m; the canopy a slab about 1 m thick on thin columns,
its edge low (28.5 m) at the south tip, rising and dipping along the length to its crest (33 m) over the palacete
beside the dome; the suspended walkway between the two at 21 to 23 m. The long low strip OpenStreetMap maps along the
west side of both buildings is left out.
`along` runs north-north-east (bearing 20.5) along both buildings' fronts, from the block to the palacete; `out` runs
east-south-east, towards Praça Mauá. The pin is on the palacete.
"""


def draw(h):
    s = h.site(20.5)
    part = h.part
    p = []

    # Palacete Dom João VI: the mapped outline, four storeys and a tiled hip roof; the dome over the east front's
    # central bay, about 22 m from the south end.
    pal = s.box(-20.5, 32.4, -10.0, 9.9)
    p.append(part(pal, 0, 21.0))
    p.append(part(s.box(-20.5, 32.4, -10.0, 9.9), 21.0, 24.5, 3.5, 'hipped'))
    p.append(part(s.box(-2.0, 5.0, 6.0, 10.6), 0, 23.0))                 # central bay, slightly forward
    p.append(part(s.box(-1.0, 4.0, 5.8, 9.8), 23.0, 25.0))               # drum
    p.append(part(s.circle(1.5, 7.8, 2.6, 24), 25.0, 30.0, 4.0, 'dome'))

    # The modernist block: open ground floor on pilotis (a glazed core set back), four louvred floors, a glazed top
    # floor under the canopy.
    p.append(part(s.box(-76.0, -31.5, -8.5, 3.0), 0, 6.0))
    p.append(part(s.box(-78.4, -29.3, -10.0, 5.0), 6.0, 22.0))
    p.append(part(s.box(-76.5, -31.0, -8.5, 3.5), 22.0, 26.0))
    # The suspended walkway from the block's top to the palacete.
    p.append(part(s.box(-29.3, -20.5, -3.0, 1.0), 21.0, 23.0))

    # The canopy: a slab about 1 m thick, its height waving along the length, in strips of about 3 m.
    wave = [(-70.0, 28.5), (-52.0, 31.0), (-36.0, 29.5), (-10.0, 33.0), (-3.0, 32.3)]

    def top(a):
        for (a0, y0), (a1, y1) in zip(wave, wave[1:]):
            if a0 <= a <= a1:
                return y0 + (y1 - y0) * (a - a0) / (a1 - a0)
        return wave[-1][1]
    n = 22
    for i in range(n):
        a0 = -70.0 + 67.0 * i / n
        a1 = -70.0 + 67.0 * (i + 1) / n
        t = round(top((a0 + a1) / 2), 2)
        p.append(part(s.box(a0, a1, -11.0, 13.7), round(t - 1.0, 2), t))

    mark = [
        '###...###..',
        '...###...##',
        '.#..#..#...',
        '#####..##..',
        '#####.#####',
        '#.#.#.#.#.#',
        '#####.#####',
        '#.#.#.#.#.#',
        '.#.#..#####',
    ]
    # The ground the two buildings cover (the canopy overhangs the gap between them and the block's east front).
    return {'o': [pal, s.box(-78.4, -29.3, -10.0, 5.0)], 'p': p, 'v': 290, 'g': mark}
