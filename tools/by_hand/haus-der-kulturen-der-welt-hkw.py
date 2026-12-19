"""Haus der Kulturen der Welt, the former Kongresshalle, John-Foster-Dulles-Allee 10, Tiergarten, Berlin (Hugh Stubbins
with Werner Duettmann and Franz Mocken, built 1956 to 1957 as the American contribution to the Interbau; the south
half of the outer roof fell on 21 May 1980; rebuilt to the old form and reopened in 1987; the HKW since 1989).

A square podium, two storeys of foyers and halls under a flat deck, carries the auditorium (1,250 seats), an egg-shaped
drum walled in wood, and over it the shell that gives the house its nickname, the "pregnant oyster": a saddle roof,
lens-shaped in plan, hung between two concrete arches that lean apart to the north and south and meet at two
abutments, east and west. From the reflecting pool on the south and from the Spree on the north the house is one
soaring arch over a low slab.

OpenStreetMap (as held in assets/buildings before this file) maps the podium, its low side wings and stairs well, and
the roof's lens outline correctly, but stands the roof as a flat disc at 20 m. The podium, wings, stairs and the outline
are kept here as mapped (converted to metres, nothing moved; the mapped column row under the south overhang is left
out); the drum, the abutments and the roof are new. Sources: the Landesdenkmalamt Berlin entry (two parts; roof shell between two leaning arches,
touching the ground at two points), hansaviertel.berlin (podium 92 by 96 m, 1,250 seats), the HKW's own architecture
pages, Commons photographs from the south-east (1960s), from the Spree (2008, 2022), and Esri aerial imagery, which
matches the mapped podium (about 92 by 95 m) and the mapped lens (about 83 by 62 m) to a metre or two.
Published: podium 92 by 96 m. Estimated from the photographs, scaled from the podium: deck 8.5 m (the mapped figure),
the arches rising from about 9 m at the abutments to about 25 m at their crowns, the shell sagging some 4 m between
them, the drum up to about 20.5 m under the ring beam. No height of the roof is published that I could find.
The Carillon tower east of the house is a separate monument and is not drawn.

along: metres east of the pin; out: metres south of it (the frame is the pin's own, bearing 90, so the mapped corners
keep their places exactly). The pin lies on the roof, near its middle.
"""


def draw(h):
    s = h.site(90)
    P = h.part
    parts = []

    # The podium and its wings, as mapped.
    base = [(-7.7, -38.9), (-7.7, -52.3), (17.4, -52.3), (17.4, -53.7), (45.1, -53.7), (45.0, -22.4), (24.3, -22.5),
            (24.3, -15.3), (45.0, -15.3), (45.0, 34.3), (-7.2, 34.2), (-7.2, 32.8), (-20.0, 32.7), (-20.0, 33.8),
            (-45.1, 33.7), (-45.0, -15.4), (-26.4, -15.4), (-26.3, -22.5), (-45.0, -22.6), (-45.0, -54.0),
            (-23.9, -54.0), (-24.0, -38.9)]
    parts.append(P(s.ring(base), 0, 8.0))
    deck = [(-20.0, 37.1), (-45.1, 37.0), (-44.9, -55.5), (45.2, -55.4), (45.0, 37.4), (-7.2, 37.3), (-7.2, 51.1),
            (-20.1, 51.1)]
    parts.append(P(s.ring(deck), 8.0, 8.5))
    parts.append(P(s.ring([(24.3, -22.5), (36.7, -22.4), (36.3, -54.9), (24.3, -55.0)]), 0, 9.5))      # north-east block
    for ring, b, t, r in [
            ([(-38.8, -22.5), (-38.8, -15.4), (-26.4, -15.4), (-26.3, -22.5)], 0, 8.5, 3.5),            # stair, west walk
            ([(24.3, -22.5), (24.3, -15.3), (32.8, -15.3), (32.8, -22.4)], 0, 8.5, 3.5),                # stair, east walk
            ([(-20.1, 66.5), (-20.1, 60.9), (-7.2, 60.9), (-7.2, 66.5)], 0, 4.0, 4.0),                  # south ramp, foot
            ([(-20.1, 56.2), (-20.1, 51.1), (-7.2, 51.1), (-7.2, 56.3)], 4.0, 8.5, 4.5),                # south ramp, head
            ([(-23.9, -49.8), (-24.0, -38.9), (-17.3, -38.9), (-17.2, -49.8)], 0, 8.5, 5.0),            # north stair
            ([(80.3, -22.4), (32.8, -22.4), (32.8, -15.3), (80.3, -15.1)], 0, 5.0, 0),                  # east wing
            ([(-78.2, -15.5), (-38.8, -15.4), (-38.8, -22.5), (-78.2, -22.6)], 0, 5.0, 0)]:             # west wing
        parts.append(P(s.ring(ring), b, t, r, 'skillion' if r else ''))

    # The auditorium drum, under the ring beam.
    parts.append(P(s.circle(0, 5.1, 26.0, 40), 8.5, 20.5))

    # The shell: a lens 82 m by 63 m, edged by the two arches, hung between them. Drawn as slabs on a grid of
    # strips, each standing at the height of the saddle surface at its middle.
    A, W, C = 40.6, 31.5, 5.2          # half length (east-west), half width, centre (out)

    def edge(a):                        # half width of the lens at `along`
        u = min(abs(a) / A, 1.0)
        return W * (1 - u * u)

    def z(a, w):                        # saddle height; w is the fraction of the half width, -1..1
        u = min(abs(a) / A, 1.0)
        crown = 9.0 + 16.0 * (1 - u * u) ** 0.7
        return crown - 4.0 * (1 - u * u) * (1 - w * w)

    na = 8
    bands = (-1, -0.86, -0.4, 0.4, 0.86, 1)      # the arch rims, the slopes behind them, the hollow of the saddle
    for i in range(na):
        a0, a1 = -A + 2 * A * i / na, -A + 2 * A * (i + 1) / na
        am = (a0 + a1) / 2
        e0, e1 = edge(a0), edge(a1)
        for w0, w1 in zip(bands, bands[1:]):
            wm = (w0 + w1) / 2
            rim = abs(wm) > 0.86
            top = round(z(am, wm), 1)
            low = round(min(z(am, w0), z(am, w1), z(a0, wm), z(a1, wm), top) - (1.5 if rim else 0.8), 1)
            ring = s.ring([(a0, C + e0 * w0), (a1, C + e1 * w0), (a1, C + e1 * w1), (a0, C + e0 * w1)])
            if e0 < 0.3 and e1 < 0.3:
                continue
            parts.append(P(ring, low, top))

    # The two abutments, where the arches come down to the ground beside the podium.
    for a in (-A, A):
        parts.append(P(s.box(a - 2.5 if a < 0 else a - 1.0, a + 1.0 if a < 0 else a + 2.5, C - 2.0, C + 2.0), 0, 9.5))

    outline = [(-44.9, -55.5), (45.2, -55.4), (45.0, -22.4), (80.3, -22.4), (80.3, -15.1), (45.0, -15.3), (45.0, 37.4),
               (-7.2, 37.3), (-7.2, 66.5), (-20.1, 66.5), (-20.0, 37.1), (-45.1, 37.0), (-45.0, -15.4), (-78.2, -15.5),
               (-78.2, -22.6), (-45.0, -22.6)]
    return {
        'o': [s.ring(outline)],
        'p': parts,
        'v': 0,                        # from the reflecting pool, looking north at the south arch
        'g': [
            '...........',
            '...#####...',
            '.##.....##.',
            '#..#####..#',
            '#.#.....#.#',
            '##.......##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '...........',
        ],
    }
