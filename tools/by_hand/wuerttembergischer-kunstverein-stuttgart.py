"""Kunstgebäude, Schlossplatz 2, Stuttgart: home of the Württembergischer Kunstverein (Kuppelsaal and Vierecksaal).

Theodor Fischer, 1910-1913 (site architect Hans Daiber); destroyed in the Second World War except the domed hall, rebuilt
1956-1961 by Paul Bonatz and Günter Wilhelm, who added the Vierecksaal behind it. The building is known from the
Schlossplatz: a low wing with a seven-bay arcade under a tiled hipped roof, and behind it the domed hall, whose round
lantern drum with a gallery and a green dome carries Ludwig Habich's golden stag.

Sources: German Wikipedia (dates, seven arcades, the Kuppelsaal 500 m², the Vierecksaal 36 by 36 m, the connecting
building 290 m²); OpenStreetMap way 9713669 and its building parts, and ways 962996320 (the Vierecksaal) and 962996321
(the connecting building); Bing aerial tiles at zoom 19 and 20 (the hipped south wing, the glass roofs of the west and
north wings and of two inner halls, the sixteen-sided copper roof of the domed hall about 26 m across with the round drum
on it, the Vierecksaal's six glazed ridges); one photograph of the Schlossplatz front (Commons, S-Kunstgebäude -1.jpg).
Published: the plan sizes above. Estimated from the photograph, scaled by the seven bays over the 45 m front: the
arcade wing's eave about 9.5 m and ridge about 13.5 m; the drum's gallery about 17.7 m, its cornice about 25 m, the dome's
crown about 29 m, the stag to about 32 m. Estimated without a photograph: the other wings' heights, the domed hall's
eave, the Vierecksaal (about 9 m with 2 m ridges) and the connecting building (7 m).

Frame: `along` runs NNE (bearing 25) from the south-west corner of the arcade wing, along the west front, toward the
Vierecksaal; `out` runs ESE (bearing 115) along the Schlossplatz front. The outline is OpenStreetMap's, joined to the
connecting building and the Vierecksaal.
"""


def draw(h):
    s = h.site(25, 48.779181, 9.180526)
    P = h.part
    p = [
        # the arcade wing on the Schlossplatz, tiled hipped roof
        P(s.box(0, 12.8, 0, 45.2), 0, 13.5, 4, 'hipped'),
        # west and north wings, glass roofs
        P(s.box(12.8, 63.8, 0, 8.2), 0, 13, 3, 'hipped'),
        P(s.box(55, 63.8, 8.2, 45.4), 0, 13, 3, 'hipped'),
        # low flat core around the domed hall (east strip with skylights)
        P(s.box(12.8, 55, 8.2, 45.3), 0, 8),
        # two inner halls with glazed gabled roofs
        P(s.box(12.8, 21.9, 8.2, 36.6), 0, 11.5, 2.7, 'gabled'),
        P(s.box(21.9, 28.7, 8.2, 33), 0, 11, 2, 'gabled'),
        # the domed hall: sixteen-sided, copper roof sloping up to the drum
        P(s.circle(41.5, 22.6, 13.1, 16), 0, 13.5),
        P(s.circle(41.5, 22.6, 13.1, 16), 13.5, 21, 7.5, 'pyramidal'),
        # gallery platform and balustrade
        P(s.circle(41.7, 22.4, 7.7, 24), 16.5, 18.6),
        # the round drum of columns and its cornice
        P(s.circle(41.7, 22.4, 6.2, 24), 18.6, 24.2),
        P(s.circle(41.7, 22.4, 6.5, 24), 24.2, 25),
        # the green dome, lantern and the stag
        P(s.circle(41.7, 22.4, 5.7, 24), 25, 29, 4, 'dome'),
        P(s.circle(41.7, 22.4, 0.8, 12), 28.6, 30.2),
        P(s.box(41.2, 42.2, 21.6, 23.2), 30.2, 32),
        # connecting building and the Vierecksaal (1956-61)
        P(s.box(63.8, 86, 17, 30), 0, 7),
        P(s.ring([(86, 12), (123, 13), (123, 50), (86, 50)]), 0, 9),
    ]
    for i in range(6):
        a0 = 86 + i * 37 / 6
        p.append(P(s.box(a0, a0 + 37 / 6, 12.5, 50), 9, 11, 2, 'gabled'))
    o = [s.ring([(0, 0), (63.8, 0.2), (63.8, 17), (86, 17), (86, 12), (123, 13), (123, 50), (86, 50), (86, 30),
                 (63.8, 30), (63.8, 45.4), (-0.2, 45.2)])]
    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '...#.#.#...',
        '..#######..',
        '.#########.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
    ]
    return {'o': o, 'p': p, 'v': 25, 'g': g}
