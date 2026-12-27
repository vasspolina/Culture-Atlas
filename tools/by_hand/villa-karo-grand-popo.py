"""Villa Karo, Grand-Popo, Benin: the Finnish-African cultural centre's own buildings on both sides of the coast road.

From the air photograph from the south-west, the view of the main house from the road (December 2017), the views of the
Petit Musee and the Musee Karo and the night view of the Lissa Gbassa hall (all on Wikimedia Commons), and Esri's
imagery. Drawn: the residence, two storeys under a hipped roof with columned galleries; the Petit Musee, one storey
with an arcade; Lissa Gbassa, a low bar with three wings whose roofs rise toward it, and the red stage between two of
them; the round thatched shelter in the yard; and, across the road, the Musee Karo. The neighbours' house
with thatch on its roof, the road gate (its place is not certain) and the eight-sided building beside the Musee Karo are left out.
Plans are OpenStreetMap's outlines (named there). All heights are estimates from the storeys and doors in the
photographs. `along` runs east with the main house (bearing 85), `out` runs south toward the sea, from the pin.
"""


def draw(h):
    s = h.site(85)
    part = h.part
    p = []

    def slope(ring, base, top, roof, down):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = down
        p.append(q)

    # The residence: the walled core, the gallery floor between, the columns, and the wide hipped roof.
    p.append(part(s.box(-9.5, 12.6, -4.2, 8.0), 0, 6.6))
    p.append(part(s.box(-13.0, 13.0, -6.4, 10.0), 0, 0.4))
    p.append(part(s.box(-13.0, 13.0, -6.4, 10.0), 3.3, 4.4))
    for a in (-12.7, -8.4, -4.2, 0, 4.2, 8.4, 12.5):
        for o in (-6.1, 9.7):
            p.append(part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0.4, 6.6))
    p.append(part(s.box(-13.6, 13.6, -6.9, 10.6), 6.6, 9.8, 3.0, 'hipped'))
    # The Petit Musee: a low house behind its arcade, a gabled roof.
    pm = [s.of(q) for q in (h.site(90).at(-52.1, 11.8), h.site(90).at(-34.8, 18.6))]
    a0, o0, a1, o1 = pm[0][0], pm[0][1], pm[1][0], pm[1][1]
    p.append(part(s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5), 0, 3.6))
    p.append(part(s.box(a0, a1, o0, o1), 3.6, 5.4, 1.7, 'gabled'))
    # Lissa Gbassa: the bar on the north, its roof falling north, and the three wings, their roofs falling to the south.
    w = h.site(90)
    b0, c0 = s.of(w.at(-57.5, 33.8))
    slope(s.box(b0, b0 + 33.6, c0, c0 + 5.2), 0, 4.4, 1.6, 355)
    for x0, x1 in ((0, 6.1), (16.7, 22.4), (28.0, 33.6)):
        slope(s.box(b0 + x0, b0 + x1, c0 + 5.2, c0 + 16.2), 0, 6.2, 3.4, 175)
    p.append(part(s.box(b0 + 6.1, b0 + 16.7, c0 + 5.2, c0 + 20.0), 0, 0.7))
    p.append(part(s.box(b0 + 22.4, b0 + 28.0, c0 + 5.2, c0 + 15.0), 0, 0.4))
    # The thatched shelter.
    ha, ho = s.of(w.at(-44, -1))
    p.append(part(s.circle(ha, ho, 2.4, 16), 0, 0.9))
    p.append(part(s.circle(ha, ho, 3.0, 16), 2.0, 4.4, 2.2, 'cone'))
    p.append(part(s.circle(ha, ho, 0.3, 8), 0.9, 2.2))
    # The Musee Karo across the road: one storey, a wide hipped roof with a small raised cap.
    ma, mo = s.of(w.at(-12.9, -69.0))
    p.append(part(s.box(ma - 9.2, ma + 9.2, mo - 8.3, mo + 7.0), 0, 3.6))
    for a in (-8.9, -3.0, 3.0, 8.9):
        p.append(part(s.box(ma + a - 0.25, ma + a + 0.25, mo + 8.4, mo + 8.9), 0, 3.6))
    p.append(part(s.box(ma - 10.5, ma + 10.5, mo - 9.6, mo + 9.6), 3.6, 6.6, 2.8, 'hipped'))
    p.append(part(s.box(ma - 3.4, ma + 3.4, mo - 1.6, mo + 1.6), 5.8, 7.0, 0.8, 'hipped'))
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '#..#...#..#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    o = [s.box(-13.6, 13.6, -6.9, 10.6), s.box(a0, a1, o0, o1), s.box(b0, b0 + 33.6, c0, c0 + 16.2),
         s.box(ma - 10.5, ma + 10.5, mo - 9.6, mo + 9.6)]
    # As in the air photograph: from the south-west, over the three rising roofs of Lissa Gbassa.
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
