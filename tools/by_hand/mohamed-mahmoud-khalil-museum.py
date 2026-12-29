"""Mohamed Mahmoud Khalil Museum, Giza: the collector's palace beside the Nile, built 1915 or 1920 (sources disagree),
reopened in 2021.

A nearly square block of three tall storeys over a low basement under a flat roof. On the garden side (west), where
visitors come in, two end pavilions stand forward, each closed by a round-arched gable with urns; between them a door,
tall columns and a balustrade.

Measured: the outline from OpenStreetMap (way 201188348, 22.4 by 21.2 m). Estimated from straight-on photographs of the
garden front against its width (arabcont.com, the contractor; theartnewspaper.com; Flickr): cornice 17.4 m, balustrade
18.4 m, pavilions 19 m, urns 20.6 m. From the satellite view: the raised block and the stair head on the roof and the
low landing on the river side; their heights are guesses. The river side and the ends were not seen from the ground.

`along` runs north with the garden front from its south corner, `out` runs east towards the Nile, away from the visitor;
the pavilions' fronts are at out = 0.
"""


def draw(h):
    s = h.site(16.1, 30.0354877, 31.2194458)
    part, box = h.part, s.box
    p = [
        # The body, its cornice, the parapet round the roof.
        part(box(0, 22.4, 2.2, 21.2), 0, 16.7),
        part(box(-.5, 22.9, 1.7, 21.7), 16.7, 17.4),
        part(box(7.6, 14.8, 2.1, 2.7), 17.4, 18.4),
        part(box(0, 22.4, 20.7, 21.2), 17.4, 18.4),
        part(box(0, .5, 7, 20.7), 17.4, 18.4),
        part(box(21.9, 22.4, 7, 20.7), 17.4, 18.4),
        # On the roof: the raised block and the stair head.
        part(box(6.5, 15.5, 12, 19.5), 17.4, 19.6),
        part(box(.8, 4, 9.5, 12.5), 17.4, 19.8),
        # The door between the pavilions, the landing and the steps; string course over the ground floor.
        part(box(9.4, 13, 1.8, 2.3), 0, 6.9),
        part(box(7.6, 14.8, 1.9, 2.3), 7.2, 8.6),
        part(box(7.4, 15, -1, 2.2), 0, 1.2),
        part(box(9.2, 13.2, -1.8, -1), 0, .8),
        part(box(9.2, 13.2, -2.6, -1.8), 0, .4),
        # The river side: a low landing off centre.
        part(box(7, 13, 21.2, 23.6), 0, 1.2),
    ]
    p += [part(s.circle(a, 2, .4, 10), 8.6, 15.6) for a in (9.8, 12.6)]
    for a0, a1 in ((0, 7.6), (14.8, 22.4)):
        m = (a0 + a1) / 2
        p += [
            part(box(a0, a1, 0, 2.4), 0, 16.7),
            # The cornice breaks for the arch, which rises through it to the attic.
            part(box(a0 - .5, m - 2.1, -.5, 2.4), 16.7, 17.4),
            part(box(m + 2.1, a1 + .5, -.5, 2.4), 16.7, 17.4),
            part(box(a0 + .4, a1 - .4, .3, 7), 16.7, 18.9),
            [[box(m - 2.4, m + 2.4, -.6, .6)], 16.4, 19.1, 2.4, 'round', None, 1],
            # The stone balcony on the first floor and the iron one above it.
            part(box(m - 2.5, m + 2.5, -1, 0), 7.2, 8.7),
            part(box(m - 1.5, m + 1.5, -.7, 0), 12.6, 13.7),
        ]
        for a in (a0 + .8, a1 - .8):
            p.append(part(box(a - .45, a + .45, .3, 1.2), 18.9, 19.4))
            p.append([[s.circle(a, .75, .45, 10)], 19.4, 20.6, .7, 'onion', None, 0])
    outline = s.ring([(0, 0), (7.6, 0), (7.6, -1), (14.8, -1), (14.8, 0), (22.4, 0), (22.4, 21.2), (0, 21.2)])
    # Its mark: the garden front, an arched pavilion at either end.
    mark = ['#...#.#...#',
            '.###...###.',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '####...####']
    # From the garden, a little north of the walk, looking towards the Nile.
    return {'o': [outline], 'p': p, 'v': 124, 'g': mark}
