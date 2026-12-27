"""Samara Regional Art Museum, ulitsa Kuibysheva 92: the former Volga-Kama Commercial Bank of 1915, by Vladimir Yakunin
(putevka.com; its north pavilion carries the date MCMXV). Three storeys, an Ionic portico of four columns on
the ground floor, and a raised pavilion at each end.

Sources: OpenStreetMap relation 2082311 (the outline, kept); photographs of the front, one of them square on (Flickr), others from
the north-east and south-east (putevka.com); Esri World Imagery for the roofs.

Measured: the plan. Estimated: the front's heights, scaled from its mapped 38.4 m in the square-on photograph (cornice
15.6 m, pavilions 17.9 m, pediment 20.2 m). The wing behind, its height and the round stair on its north side are seen
only from above: their heights are guesses.

`along` runs north with the front (bearing 22.4) from its south corner; `out` runs towards the street.
"""


def draw(h):
    s = h.site(22.4, 53.18926, 50.089885)
    part = h.part
    b = s.box
    outline = s.ring([(0, 0), (38.4, 0), (37.9, -18.5), (28, -18.8), (28.8, -53.6), (9.6, -54.1), (8.9, -27.9), (13.2, -27.7),
                      (13, -20.6), (0.3, -20.9)])
    front = s.ring([(0, 0), (38.4, 0), (37.9, -18.5), (0.2, -18.5)])
    p = [
        part(front, 0, 6.6),
        part(s.ring([(5.7, -0.3), (32.7, -0.3), (32.7, -2), (37.9, -2), (37.9, -18.5), (0.2, -18.5), (0.2, -2), (5.7, -2)]), 6.6, 15.6),
        part(b(0.3, 37.9, -18.5, -0.3), 15.6, 17.8, 2.2, 'hipped'),
        part(b(5.7, 32.7, -1, 0.1), 15.2, 15.7),              # the cornice
        part(b(13, 28, -28, -16), 0, 15.0, 2.2, 'hipped'),    # behind: the hall and the long wing
        part(s.ring([(9.2, -27.8), (28.3, -27.8), (28.8, -53.6), (9.6, -54.1)]), 0, 14.4, 2.9, 'gabled'),
        part(s.circle(28, -25, 4.5, 24), 0, 13.0, 1.2, 'cone'),
        part(b(0.3, 13, -20.9, -18.5), 0, 12.0),
        # the portico
        part(b(13.6, 24.8, 0, 1.5), 0, 6.6),
        part(b(13.6, 24.8, -1, 1.5), 14.7, 16.8),
        part(b(13.3, 25.1, -11, 1.8), 16.8, 20.2, 3.2, 'gabled'),
        part(b(18.6, 19.8, 0.8, 1.5), 20.0, 21.1),
        part(b(13.6, 14.6, 0.6, 1.5), 17.0, 18.3),
        part(b(23.8, 24.8, 0.6, 1.5), 17.0, 18.3),
    ]
    for a in (14.4, 17.5, 20.7, 23.8):
        p.append(part(s.circle(a, 0.8, 0.5, 12), 6.6, 14.7))
    for a0 in (0, 32.7):                                      # the end pavilions
        a1 = a0 + 5.7
        p += [
            part(b(a0, a1, 0, 0.6), 0, 6.6),
            part(b(a0, a0 + 1.2, -2, 0.5), 6.6, 15.0),
            part(b(a1 - 1.2, a1, -2, 0.5), 6.6, 15.0),
            part(b(a0, a1, -6, -0.6), 6.6, 15.0),
            part(b(a0, a1, -6, 0.6), 15.0, 17.3),
            part(b(a0 - 0.2, a1 + 0.2, -6.2, 0.9), 17.3, 17.9),
            part(b(a0 + 1.0, a1 - 1.0, -0.5, 0.4), 17.9, 19.5),
        ]
    return {
        'o': [outline],
        'p': p,
        'v': 292,
        'g': [
            '.....#.....',
            '#...###...#',
            '##.#####.##',
            '###########',
            '#.#######.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
