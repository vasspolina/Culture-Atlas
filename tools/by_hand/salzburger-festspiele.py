"""Salzburger Festspiele: the Grosses Festspielhaus, Hofstallgasse 1, Salzburg (Clemens Holzmeister, 1956 to 1960,
opened 26 July 1960; built into the prince-archbishops' court stables of 1606-07, whose street front it keeps).

The record is the festival, which plays in three houses in a row along the Hofstallgasse under the Moenchsberg: the
Grosses Festspielhaus, the Felsenreitschule and the Haus fuer Mozart. Its address, Hofstallgasse 1, and its pin are
the Grosses Festspielhaus, so that house is drawn; the Felsenreitschule and the Haus fuer Mozart (OpenStreetMap way
64204965, south-east of it) are left out.

Sources. OpenStreetMap way 64132509 (named for the house) and its five building parts, which split it as the
photographs and Esri World Imagery show: a pavilion at each end, a narrow street range, the hall under a dark roof,
and the stage house against the rock. Every corner here is one of theirs, squared to the street (they lie within a
metre of it). Wikimedia Commons photographs: the street front looking south-east ("Salzburg Grosses Festspielhaus
2013 01", "Haus fuer Mozart und Grosses Festspielhaus") and the whole house from the Kapuzinerberg ("Salzburg
Kapuzinerberg Moenchsbergblick -2583"), which shows the hall roof with a glazed ridge light and, behind and above it,
the long concrete stage house with buttress piers and hollowed bays, standing against the cliff. Published (German
Wikipedia): the stage 100 m wide and 25 m deep, the portal 30 m by 9 m, the hall about 35 m square, 55,000 cubic
metres of rock cut away. No height is published: all are estimates, the street front from its storeys (a
rusticated arcade, three storeys and an attic, about 22 m), the hall roof and the stage house from the Kapuzinerberg
view, where the stage house stands about as far above the hall roof as the hall roof stands above the attic.

`along` runs south-east down the Hofstallgasse from the house's north corner, by the Herbert-von-Karajan-Platz;
`out` runs south-west, from the street front (out = 0) into the Moenchsberg.
"""


def draw(h):
    s = h.site(135.8, 47.799253, 13.040766)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The ground: the mapped outline, squared.
    outline = s.ring([(0, 0), (120.4, 0), (119.6, 18.8), (102.6, 18.8), (102.7, 38.2), (101.2, 54.7), (99.9, 66.2),
                      (21.2, 61.3), (21.5, 42.1), (15.0, 42.3), (15.1, 18.9), (0, 18.9)])

    # North-west pavilion on the Karajan-Platz (Fischer von Erlach's marble portal), under a low hipped roof.
    block(0, 22.2, 0, 18.9, 24.0, 3.0, 'hipped')
    block(15.0, 22.0, 18.9, 42.2, 20.0)
    # The street range: the old court-stable front, arcade, three storeys and an attic.
    block(22.2, 102.6, 0, 6.0, 22.0)
    # The hall and its foyers behind it, under a low dark roof with a glazed light along the ridge.
    p.append(part(s.ring([(22.1, 6.0), (102.6, 5.5), (102.7, 38.2), (21.6, 37.0)]), 0, 27.0, 4.0, 'gabled'))
    block(40.0, 86.0, 17.5, 25.5, 29.5, 2.5, 'gabled', base=26.0)
    # South-east pavilion, flat-roofed.
    block(102.6, 120.0, 0, 18.8, 21.0)

    # The stage house against the cliff: a long concrete block, slightly lower at its north-west end, with six
    # buttress piers on its face to the hall and the bays between them hollowed back.
    p.append(part(s.ring([(36.0, 39.5), (102.6, 40.5), (101.2, 54.7), (99.9, 66.2), (36.0, 62.2)]), 0, 38.0))
    p.append(part(s.ring([(21.5, 39.5), (36.0, 39.5), (36.0, 62.2), (21.2, 61.3)]), 0, 35.5))
    for a in (21.5, 37.0, 53.0, 69.0, 85.0, 100.5):
        block(a, a + 2.2, 37.0, 40.5, 38.0 if a > 30 else 35.5)

    # Its mark: the street front, arcade below, with the stage house's piers rising behind.
    mark = ['.#.#.#.#.#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Looking south-west across the Hofstallgasse at the street front, the stage house behind.
    return {'o': [outline], 'p': p, 'v': 226, 'g': mark}
