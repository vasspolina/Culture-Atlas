"""Museum of Contemporary Art of Republika Srpska, Trg srpskih junaka 2, Banja Luka: the old town railway station
(1891, architect unknown, says the city's own heritage map; the art gallery was given it in 1971).

A long single-storey hall with arched openings between two two-storey end pavilions set across it, each with a hipped
roof, and a taller middle bay with a crossing roof and a clock on the garden side.

Measured: the plan, from OpenStreetMap (way 91396913), and the roof lines, from satellite imagery. Estimated, scaled from
photographs of the garden front and of the street side against the mapped widths: eaves of the hall 6.1 m, of the middle
bay 9.2 m, of the end pavilions 10.8 m, and the ridges. Seen: garden front (middle), street side from the south-west, above.

`along` runs north-north-east with the street front (bearing 29.9), `out` runs to the garden side; the hall's street wall
is at out = 1.
"""


def draw(h):
    s = h.site(29.9)
    part, box = h.part, s.box
    p = []
    # The two halves of the hall, one storey, gabled along the street, with the parapet line on the street side.
    for a0, a1 in ((-21, -4.9), (6.4, 22)):
        p.append(part(box(a0, a1, 1, 13.6), 0, 8.8, 2.7, 'gabled'))
        p.append(part(box(a0, a1, .8, 1.5), 0, 6.5))
    # The middle bay: a crossing roof hipped toward the street and the garden, a clock gable on either side.
    p.append(part(box(-4.9, 6.4, 1.2, 15.5), 0, 9.2))
    p.append(part(box(-5.3, 6.8, .8, 15.9), 8.6, 9.2))
    p.append(part(box(-4.9, 6.4, 1.2, 15.5), 9.2, 11.8, 2.6, 'hipped'))
    p.append(part(box(-.7, 2.2, 14.9, 15.7), 9.2, 11.2))
    p.append(part(s.ring([(-.3, 14.9), (1.8, 14.9), (1.8, 15.7), (-.3, 15.7)]), 11.2, 11.7))
    p.append(part(box(-.7, 2.2, .9, 1.7), 9.2, 10.9))
    # The end pavilions, two storeys, with a string course, a cornice, a hipped roof and a small gable to the street.
    for a0, a1, o0, o1 in ((-32.6, -20.8, -2.6, 17.5), (21.9, 34, -3.4, 17.5)):
        m = (a0 + a1) / 2
        p.append(part(box(a0, a1, o0, o1), 0, 10.8))
        p.append(part(box(a0 - .2, a1 + .2, o0 - .2, o1 + .2), 5.3, 5.8))
        p.append(part(box(a0 - .5, a1 + .5, o0 - .5, o1 + .5), 10.2, 10.8))
        p.append(part(box(a0 - .3, a1 + .3, o0 - .3, o1 + .3), 10.8, 14.1, 3.3, 'hipped'))
        p.append(part(box(m - 1, m + 1, o0 - .1, o0 + 1), 10.8, 12.7))

    outline = s.ring([(-32.6, -2.6), (-20.8, -2.6), (-20.8, 1), (21.9, 1), (21.9, -3.4), (34, -3.4), (34, 17.5), (21.9, 17.5),
                      (21.9, 13.6), (6.4, 13.6), (6.4, 15.5), (-4.9, 15.5), (-4.9, 13.6), (-20.8, 13.6), (-20.8, 17.5), (-32.6, 17.5)])
    # The street front: two tall ends, the low hall, the raised middle.
    mark = ['.#.......#.',
            '###.....###',
            '###..#..###',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 120, 'g': mark}
