"""Artipelag, Artipelagstigen 1, Hålludden, Gustavsberg (Johan Nyrén, Nyréns Arkitektkontor; built 2009-12, opened 3 June 2012).

Sources: the architect's plans and sections as published on ArchDaily (entrance-level plan, upper plan, lower plan and
sections A, C and F, all at 1:800 with a scale bar); Wikimedia Commons photographs "Artipelag_02.JPG" (the glazed
south-west front seen from the shore boardwalk), "Artipelag_entré_02.JPG" (the white wall of the hall above the entrance
courtyard) and "Artipelag_03.JPG"; ArchDaily's photograph of the skylight boxes on the grass roof; OpenStreetMap's
outline (way 166334864), which lies on the published entrance-level plan almost line for line and is kept as `o`.

Published: about 10,400 m2 on three levels (Artipelag); the event hall ("black box", Artbox) 30 x 40 m inside with a
12 m ceiling; the restaurant on the top level. Read off the sections at 1:800 (so to about half a metre): the lower,
seaside level about 4 m below the entrance; the black box's roof about 14 m above the entrance floor; the foyer and
restaurant wedge about 7.5 m above it; the long west gallery about 7.7 m, its outer bays about 5 m; the skylight boxes
about 2 m on the grass. The north galleries are dug into the rock and stand lower; their 9 m is an estimate.

All heights are from the lower, seaside ground (the entrance level + 4 m), the side the building is seen from across
Baggensfjärden, so on the entrance courtyard every part stands about 4 m taller than it looks. Positions are metres
east (e) and north (n) of the pin, which stands inside the west gallery; the black box runs along bearing 60 with its
south-east wall on the courtyard.
"""


def draw(h):
    s0 = h.site(0)
    part = h.part

    def en(pts):
        return s0.ring([(n, e) for e, n in pts])

    p = []
    # The black box: the tall event hall, its long south-east wall on the entrance courtyard (OSM corners 1 and 0).
    bS, bE, bN, bW = (6.3, -13.4), (41.7, 7.3), (26.6, 33.2), (-8.85, 12.5)
    p.append(part(en([bS, bE, bN, bW]), 0, 18.0))
    # The north galleries, stepping in a saw-tooth along the rock, with the loading bay and artists' lodges to the east.
    p.append(part(en([(-14.3, 33.0), (-8.9, 30.4), (4.9, 32.6), (11.2, 44.6), (14.4, 42.2), (44.3, 57.6), (51.2, 41.7),
                      (36.2, 18.2), bN, bW, (-11.5, 17.0)]), 0, 9.0))
    # The narrow north-west point over the bedrock room.
    p.append(part(en([(-30.8, 5.7), (-25.2, 45.0), (-20.2, 46.8), (-14.3, 33.0), (-11.5, 17.0), (-29.5, 10.0)]), 0, 9.0))
    # The long west gallery: its outer bays on the timber west front, lower, and the hall behind them with the grass roof.
    p.append(part(en([(-30.8, 5.7), (-23.3, -16.2), (-16.25, -28.4), bS, bW, (-11.5, 17.0), (-29.5, 10.0)]), 0, 9.2))
    p.append(part(en([(-27.0, 8.5), (-19.7, -14.6), (-12.8, -26.4), bS, bW, (-10.0, 14.5), (-26.5, 11.5)]), 0, 11.7))
    # The glazed skylight boxes on the grass roof, in rows along the hall (a frame on the box's south corner, along its
    # south-west wall: along runs north-north-west, out runs toward the box).
    c = s0.at(bS[1], bS[0])
    sf = h.site(330, c[1], c[0])
    for a in (5, 11, 17, 23, 29):
        for o in (-5, -11, -17):
            if a < 9 and o < -15:
                continue
            p.append(part(sf.box(a - 1.3, a + 1.3, o - 1.3, o + 1.3), 11.7, 13.7, 2.0, 'skillion'))
    # The wedge to the south: lower foyer and café over two levels, its roof a terrace on the south-west sea side...
    wedge = [(-16.25, -28.4), bS, (19.3, -5.8), (28.2, -21.2), (50.2, -14.5), (51.7, -17.5), (37.0, -33.1), (34.0, -38.3),
             (30.1, -54.3), (10.9, -56.2), (-7.3, -43.8), (-9.7, -39.7)]
    p.append(part(en(wedge), 0, 8.0))
    # ...a thin canopy over the glazed café along that front...
    p.append(part(en([(-19.0, -29.5), (-12.3, -41.2), (-9.0, -46.6), (10.3, -59.0), (12.0, -56.0), (-7.3, -43.8),
                      (-9.7, -39.7), (-16.25, -28.4)]), 7.6, 8.1))
    # ...and the top storey with the restaurant and the offices, under a roof that overhangs on the sea side.
    top = [(-11.0, -25.4), bS, (19.3, -5.8), (28.2, -21.2), (50.2, -14.5), (51.7, -17.5), (37.0, -33.1), (34.0, -38.3),
           (29.0, -49.5), (12.0, -51.0), (-2.1, -40.8), (-4.5, -36.7)]
    p.append(part(en(top), 0, 11.2))
    p.append(part(en([(-13.0, -26.6), bS, (19.3, -5.8), (28.2, -21.2), (50.2, -14.5), (51.7, -17.5), (37.0, -33.1),
                      (34.0, -38.3), (29.6, -51.4), (11.4, -53.2), (-4.0, -42.0), (-6.6, -37.6)]), 11.2, 11.8))
    # The ground it covers: OpenStreetMap's outline, which matches the published plan.
    o = en([(41.7, 7.3), (19.3, -5.8), (23.7, -13.4), (28.2, -21.2), (50.2, -14.5), (51.7, -17.5), (37.0, -33.1),
            (34.0, -38.3), (36.7, -39.5), (34.5, -44.8), (31.1, -52.2), (30.1, -54.3), (10.9, -56.2), (-7.3, -43.8),
            (-9.7, -39.7), (-23.3, -16.2), (-30.8, 5.7), (-25.2, 45.0), (-20.2, 46.8), (-14.3, 33.0), (-8.9, 30.4),
            (4.9, 32.6), (11.2, 44.6), (14.4, 42.2), (44.3, 57.6), (51.2, 41.7), (36.2, 18.2)])
    # Its mark: the long low timber front with its glazed storey, the skylight boxes and the tall hall behind.
    mark = ['......####.',
            '......####.',
            '.#..#.####.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the shore to the south-west, as in the photographs: the camera looks north-east at the glazed wedge and the
    # long west front, with the black box behind.
    return {'o': [o], 'p': p, 'v': 50, 'g': mark}
