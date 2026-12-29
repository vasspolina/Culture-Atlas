"""Museo de Reproducciones de Bilbao, calle San Francisco 14: the former church of the Corazon de Maria, neo-Gothic, late 19th
century, a museum since 2006 (Bilbao guides).

The stone front fills its plot between two taller blocks of flats: four buttresses, a gabled portal between the inner two, a
pierced crest. Behind it a wide, low roof covers nave and aisles together, a round drum with a flat cone stands over the crossing, and
three angular chapels close the far end.

Sources: photographs of the front, the national aerial, IGN lidar, the outline in OpenStreetMap. Measured: the plan, roof 15 m at the
sides and 17.5 in the middle, drum 21 m with its cone at 22. Estimated: buttress and crest heights, the portal's depth, the chapels'
outline (drawn from the aerial, set back 3 m for its lean). Only the front has photographs. Left out: pinnacles, tracery, skylights.

Frame: h.site(118) at 43.255889, -2.928262: `along` runs south-east with the front, `out` south-west to the street, in metres.
"""


def draw(h):
    s = h.site(118, 43.255889, -2.928262)
    P, b, r = h.part, s.box, s.ring
    nave = P(b(-11.8, 3.1, -13, 1.2), 0, 17.4, 2.4, 'gabled')
    nave[5] = 118
    apse = [(-12, -13), (-12.1, -21.5), (-13.6, -24.5), (-11.5, -28.3), (-7.5, -26.6), (-4.5, -29), (-1, -26.6), (1.5, -28.3), (4.6, -25), (3, -21.5), (3, -13)]
    gable = lambda a, w, o0, o1, z0, z1, n: [P(b(a - w * (1 - i / n) / 2, a + w * (1 - i / n) / 2, o0, o1), z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n) for i in range(n)]
    p = [
        nave,
        P(r(apse), 0, 17.4, 2.4, 'pyramidal'),
        P(s.circle(-4.6, -16.4, 4.2), 15, 22, 1, 'cone'),
        P(b(-11.8, 3.2, 1.2, 2.3), 0, 17.6),
        P(b(-7.6, -1, 1.4, 2.2), 17.6, 19)]
    for a in (-11.1, -8, -.6, 2.5):                      # buttresses
        p += [P(b(a - .7, a + .7, 2.3, 3.1), 0, 14), P(b(a - .5, a + .5, 1.6, 2.7), 14, 19.4)]
    # the portal: jambs, the wall over the arch, its gable
    p += [P(b(-7.3, -6.3, 2.3, 2.9), 0, 9.5), P(b(-2.3, -1.3, 2.3, 2.9), 0, 9.5), P(b(-7.3, -1.3, 2.3, 2.9), 9.5, 11.5)]
    p += gable(-4.3, 5.4, 2.3, 2.9, 11.5, 16.5, 6)
    o = [(-11.8, 2.7), (-12.1, -21.5), (-13.6, -24.5), (-11.5, -28.3), (-7.5, -26.6), (-4.5, -29), (-1, -26.6), (1.5, -28.3), (4.6, -25), (3, -21.5), (3.2, 2.7)]
    return {'o': [r(o)], 'p': p, 'v': 42, 'g': [
        '#..#.#.#..#',
        '#.#######.#',
        '###########',
        '#.#..#..#.#',
        '#.#.#.#.#.#',
        '#.##...##.#',
        '#.#.###.#.#',
        '#.#.###.#.#',
        '#.#.....#.#',
        '#.#.###.#.#',
        '###.###.###']}
