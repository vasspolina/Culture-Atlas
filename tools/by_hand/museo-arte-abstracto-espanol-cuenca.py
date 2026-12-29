"""Museo de Arte Abstracto Espanol, Cuenca: the two houses of the Casas Colgadas known as the Casas del Rey, over the Huecar gorge
(spain.info). The third house, the white one to the south with the restaurant, is not drawn.

The tall narrow house stands on the edge of the rock, with timber galleries hung one above another on the gorge side, stepping back
in bays to the south, and a set-back attic under a tiled roof. The lower ochre house beside it closes the small terrace.

Sources: photographs from the gorge, the San Pablo bridge and the terrace (press, travel sites, stock); IGN's aerial photograph; the
Catastro's outlines; IGN's 5 m surface levels, which put the tall house 10 to 14 m above the terrace.
Measured: the plan, with the steps of the galleries (Catastro). Read off a photograph, taking a gallery rail as 1 m: gallery floors
2.1, 4.7 and 7.7 m above the terrace, gallery roof 11.4 m, eaves 13.4 m, ridge 14.6 m. By lidar and photograph: ochre house 12.6 m.
Estimated: the attic's plan, the number of posts, the low stone part by the terrace (8 m), the roof behind the ochre house (10.5 m).
Heights are counted from the terrace; the rock face below it is not drawn.

Frame: h.site(70) at 40.07785, -2.12852: `along` runs towards the gorge with the tall house's north wall, `out` southwards; the ochre
house is given in metres east and south of the same point.
"""


def draw(h):
    s, e = h.site(70, 40.07785, -2.12852), h.site(90, 40.07785, -2.12852)
    P, b, r = h.part, s.box, s.ring
    p = [
        # ochre house
        P(e.ring([(-10.1, -9.3), (-4.4, -9.6), (-4.5, -5.5), (-.8, -4.1), (-10, -3.7)]), 0, 10.4),
        P(e.ring([(-4.4, -9.6), (.5, -9.8), (.7, -8), (-.6, -4.2), (-4.5, -5.5)]), 0, 8),
        P(e.ring([(-10, -3.7), (-.8, -4), (1.4, 1.9), (-7.1, 5.7)]), 0, 12.6, 1.6, 'gabled'),
        P(e.ring([(-7.1, 5.7), (1.4, 1.9), (2.7, 3), (4.8, 10.5), (-6.1, 11.2)]), 0, 10.5)]
    # tall house: walls to the gallery roof, then the attic
    core = [(1.5, 3.4), (12.5, 3.1), (12.5, 7.7), (10.8, 7.7), (10.8, 9.1), (9.5, 9.1), (9.5, 10.5), (8.2, 10.5), (8.2, 11.8), (.9, 11.5)]
    p += [P(r(core), 0, 11),
          P(b(1.5, 5, 3.3, 9), 11, 12.9, .8, 'hipped'),
          P(b(5, 11.8, 3.1, 7.6), 11, 14.6, 1.2, 'hipped'),
          P(b(3.5, 9.8, 7.6, 10.4), 11, 14, 1, 'hipped'),
          P(b(6, 8.6, 2.1, 3.2), 4.7, 7.9)]                                    # closed balcony on the north wall
    # galleries: floors, rails, posts and roof of each bay (inner edge, outer edge, north end, south end, floors)
    for a0, a1, o0, o1, floors in ((12.5, 13.8, 3.3, 8.8, (2.1, 4.7, 7.7)), (10.8, 12.1, 8.8, 10.2, (4.7, 7.7)),
                                   (9.5, 10.8, 10.2, 11.6, (4.7, 7.7)), (8.2, 9.4, 11.6, 12.9, (4.7, 7.7))):
        back = o0 - 1.1 if o0 > 4 else o0
        for f in floors:
            p += [P(b(a0, a1, back, o1), f - .3, f), P(b(a1 - .12, a1, o0, o1), f, f + 1)]
        n = 4 if o1 - o0 > 3 else 1
        p += [P(b(a1 - .25, a1, o, o + .25), floors[0], 10.8) for o in (o0 + (o1 - o0 - .25) * i / n for i in range(n + 1))]
        p += [P(b(a0, a1 + .4, back, o1), 10.8, 11.4)]
    o = [s.at(*q) for q in [(13.8, 3.3), (13.8, 8.8), (12.1, 8.8), (12.1, 10.2), (10.8, 10.2), (10.8, 11.6), (9.4, 11.6), (9.4, 12.9)]]
    o += [e.at(*q) for q in [(4.8, 10.5), (-6.1, 11.2), (-7.1, 5.7), (-10, -3.7), (-10.1, -9.3), (.5, -9.8), (.7, -8), (-.7, -4), (1.4, 1.9)]]
    o += [s.at(1.5, 3.4)]
    return {'o': [o + o[:1]], 'p': p, 'v': 245, 'g': [
        '..#####....',
        '.#######...',
        '.#.#.#####.',
        '.#.#.#...##',
        '.#####.#.##',
        '.#.#.#...##',
        '.#####.#.##',
        '.#.#.#...##',
        '.#####.####',
        '...########',
        '....#######']}
