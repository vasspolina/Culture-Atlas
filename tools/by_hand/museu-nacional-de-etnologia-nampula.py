"""Museu Nacional de Etnologia, Avenida Eduardo Mondlane, Nampula (built as the Museu Regional de Nampula, opened 1956;
a national museum since 1996).

One long two-storey bar with red walls, about 87 m by 10 m, parallel to the avenue. A taller grey stone portal with the
word MUSEU stands forward of it; to its left the long wing has a row of full-height piers before the wall, to its right
a shorter wing is a plain wall with small windows. From photographs of the front that show the lettering
(jornalrigor.co.mz, valoie.blogspot.com, nampula.visitmozambique.gov.mz, es.wikipedia), a 1950s perspective drawing of
the project (hpip.org) and OpenStreetMap's outline (way 511493693, named for the museum). Esri World Imagery is very
coarse here: it shows the pale roof where the outline lies and little else. Heights are read from the photographs
against a person standing before the portal: portal about 9 m high and 9.4 m wide, wings about 7.7 m. Where the portal
stands along the bar (about two thirds of the way from the west end) is taken from the perspective drawing and the
photographs, and that the front faces the avenue from the gate and forecourt in them: both are less sure than the rest.
The frame runs with the bar to the east-south-east (`along`) and out towards the avenue (`out`), from a point
on the forecourt.
"""


def draw(h):
    s = h.site(114.5, -15.1181, 39.2665)
    p = [  # the wing of piers: its wall, the roof over wall and piers
        h.part(s.box(-45.6, 10.5, -12.0, -5.0), 0, 7.2),
        h.part(s.box(-45.6, 10.5, -12.0, -3.0), 7.2, 7.7),
        # the portal
        h.part(s.box(10.5, 19.9, -12.0, -0.5), 0, 9.0),
        # the plain wing
        h.part(s.box(19.9, 41.0, -12.0, -3.0), 0, 7.7)]
    for k in range(14):
        a = -45.3 + k * 4.1
        p.append(h.part(s.box(a, a + 0.5, -3.5, -3.0), 0, 7.2))
    mark = ['...........',
            '...........',
            '......###..',
            '......###..',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.###',
            '#.#.#.#.###']
    o = [s.ring([(-45.6, -12.0), (41.0, -12.0), (41.0, -3.0), (19.9, -3.0), (19.9, -0.5), (10.5, -0.5), (10.5, -3.0), (-45.6, -3.0)])]
    return {'o': o, 'p': p, 'v': 24.5, 'g': mark}
