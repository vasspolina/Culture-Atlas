"""Palazzo Pretorio, Piazzetta del Vicariato 4, Certaldo Alto: the vicars' brick palace at the top of the town, its battlemented front with a clock
turret at the right corner, a lower bay over the gate to the left, an open portico in front on the right, and plain ranges round a small court behind.

Measured, from Tuscany's building survey of 2006 (read through EUBUCCO v0.2), on the same outline as OpenStreetMap's: the plan of each unit, and heights of
the clock turret 16.5, the main block 13.1, the gate bay 13.9 (its high side), the portico 4.4, the court's north side 9.1 and the garden range 10.3.
Heights count from the terrace at the gate. The survey measures each unit from its own ground; the front photograph (collifirenze.it and others), scaled on
the surveyed width of the front, gives the same turret and puts the gate bay's front eaves at 11.0, the parapet at 13.7 and the battlements at 14.5; the
court photograph (souvenirdiviaggio.it) agrees with the north side and the garden range.
The north-east range is 7.7 in the survey but stands level with the court's north side in that photograph: drawn with eaves at 8.6, a compromise.
Roofs from an aerial photograph (freepik.com) and the satellite picture; the rise of the ridges is estimated.
Left out: the terrace wall and its steps, the church, the houses that touch the gate bay, the bells.

Frame: h.site(162.8, 43.5493, 11.0457): `along` runs south-south-east along the front, `out` west-south-west; the front faces `out`.
"""


def draw(h):
    s = h.site(162.8, 43.5493, 11.0457)
    main = [(-12.3, 7.9), (-2.3, 7.9), (-2.3, 5), (-.6, 5), (-.7, -1.6), (-12.5, -1.3)]

    def falls(ring, base, top, roof, way):
        q = h.part(s.ring(ring), base, top, roof, 'skillion')
        q[5] = way
        return q
    end = h.part(s.ring([(-18.5, -24.9), (-10.1, -25.4), (-8.7, -18.2), (-16.7, -17.1)]), 0, 10.3, 1.7, 'gabled')
    end[6] = 1
    parapet = h.part(s.ring(main), 12.6, 13.7)
    parapet[0].append(s.ring(s.inset(main, .5)))
    return {
        'o': [s.ring([(-12.2, 7.9), (-16.7, 9.2), (-21.2, 1.6), (-20.5, .9), (-27.3, -5.8), (-27.9, -6), (-33.7, -16.4), (-18.5, -24.9), (-10.1, -25.4), (-6.2, -1.6),
                      (-.7, -1.6), (-.6, 5), (.6, 5), (1, 7.6), (10.3, 7.3), (10.2, 13), (-6.1, 13), (-6.1, 7.9)]),
              s.ring([(-24.1, -8), (-16.2, -12.8), (-14.6, -3.8), (-19.2, -2)])],
        'p': [
            h.part(s.ring(main), 0, 12.6),                                                                     # main block, its roof behind the parapet
            parapet,
            *[h.part(s.box(a, b, 7.4, 7.9), 13.7, 14.5) for a, b in ((-12.3, -10.9), (-10.4, -9.4), (-8.6, -7.6), (-6.8, -5.8), (-5, -4))],   # battlements, front
            *[h.part(s.box(a, a + 1, -1.4, -.9), 13.7, 14.5) for a in (-12.3, -10.2, -8, -5.9, -3.7, -1.7)],   # and back
            h.part(s.ring([(-2.3, 5), (.6, 5), (.9, 7.9), (-2.3, 7.9)]), 0, 15.7),                             # clock turret
            *[h.part(s.box(a, a + .9, o, o + .5), 15.7, 16.5) for a in (-2.3, -.1) for o in (5, 7.4)],
            falls([(-12.3, 7.9), (-16.7, 9.2), (-21.2, 1.6), (-12.5, -1.3)], 0, 13.5, 2.5, 252.8),             # bay over the gate
            s.slope(((-24.1, -8), (-19.2, -2)), ((-27.3, -5.8), (-20.5, 1)), 9.1, 10.2),                       # north side of the court
            h.part(s.ring([(-16.7, -17.1), (-8.7, -18.2), (-6.2, -1.5), (-14.6, -1)]), 0, 12, 1.7, 'gabled'),  # garden range
            end,                                                                                               # its far end
            h.part(s.ring([(-27.9, -6), (-33.7, -16.4), (-18.5, -24.9), (-16.2, -12.8)]), 0, 10.3, 1.7, 'gabled'),   # north-east range
            falls([(-6.1, 7.9), (10.3, 7.3), (10.2, 13), (-6.1, 13)], 4.4, 5.6, 1.1, 252.8),                   # portico roof
            h.part(s.ring([(-.6, 7.9), (10.3, 7.3), (10.3, 7.8), (-.6, 8.4)]), 0, 4.5),                        # its back wall
            h.part(s.box(-6.1, -5.6, 7.9, 13), 0, 4.4),                                                        # its left end wall
            *[h.part(s.box(a - .25, a + .25, 12.5, 13), 0, 4.4) for a in (-2.3, 1.6, 5.7, 9.95)],
        ],
        'v': 73,
        'g': ['......#.#..',
              '#.#.#.###..',
              '#########..',
              '#########..',
              '#########..',
              '#.#.#.###..',
              '#########..',
              '###########',
              '###.#.#.#.#',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
