"""Musee national de Ceramique, 2 place de la Manufacture, Sevres: the main building of the porcelain works, by the architect
Alexandre Laudin, opened in 1876. The museum is the long building on the Seine side; the works' yards behind it (the kiln
hall, workshops and stores) are separate buildings and are not drawn.

A stone range 93 m long, two tall storeys on a basement under a dormered slate roof, ends in pavilions with pediments. The
middle pavilion rises above it with a curved pediment and clock on the entrance front, a truncated slate roof and, on
the garden side, a round domed tower.

Sources: photographs of both fronts and one from the air (filmfrance.net, monumentum.fr, whichmuseum.com, sallylclark.com,
through image search); the Ile-de-France heritage inventory for the architect and date; OpenStreetMap's outline and parts;
IGN's aerial photograph and LiDAR HD heights. Measured: the outline, eaves near 15.6 m, main ridge 21 m, middle pavilion
20.3 m with its roof at 26 m, rotunda 14.5 m. Estimated from photographs: the drum's height (10.4 m), the curved pediment
(22.9 m), the end pediments and the entrance steps.

Frame: h.site(69.7, 48.8283, 2.2224), a point behind the building: `along` runs from the works to the entrance front and the
Seine (east-north-east), `out` runs with the front (south-south-east), in metres.
"""


def draw(h):
    s = h.site(69.7, 48.8283, 2.2224)
    P, B = h.part, s.box

    def falls(q, d):
        q[5] = d % 360     # the way the roof falls
        return q
    SIDE, FRONT = 69.7 + 90, 69.7
    p = [
        # long range: walls, dormered slope, upper roof
        P(B(55.4, 69.0, -69.6, 23.5), 0, 15.6),
        P(B(56.0, 68.4, -61.5, 15.5), 15.6, 18.4),
        falls(P(B(56.0, 68.4, -61.5, 15.5), 18.4, 21.0, 2.6, 'gabled'), FRONT),
    ]
    # end pavilions: walls, hipped end of the roof, a pediment on each front
    for o0, o1, e0, e1, d in ((12.3, 23.6, 15.5, 23.0, SIDE), (-69.8, -58.5, -69.2, -61.5, SIDE + 180)):
        p.append(P(B(54.9, 70.1, o0, o1), 0, 15.6))
        p.append(falls(P(B(56.0, 68.4, e0, e1), 15.6, 19.6, 3.6, 'skillion'), d))
        for a0, a1 in ((54.9, 57.4), (67.6, 70.1)):
            p.append(falls(P(B(a0, a1, o0, o1), 15.6, 18.2, 2.6, 'gabled'), SIDE))
    p += [
        # middle pavilion, its truncated roof, and the curved pediment over the entrance
        P(B(52.2, 70.2, -30.3, -15.9), 0, 20.3),
        P(B(55.4, 68.8, -30.0, -16.2), 20.3, 23.6, 3.3, 'mansard'),
        P(B(57.8, 66.4, -27.5, -18.7), 23.6, 25.8, 2.2, 'mansard'),
        falls(P(B(67.6, 70.4, -29.6, -16.6), 20.3, 22.9, 2.6, 'round'), SIDE),
        # rotunda on the garden side
        P(s.circle(51.6, -23.0, 5.5), 0, 10.4),
        P(s.circle(51.6, -23.0, 4.8), 10.4, 14.5, 4.1, 'dome'),
    ]
    # entrance steps
    for i in range(4):
        p.append(P(B(70.2, 74.6 - 1.0 * i, -28.6, -17.6), 0, 0.4 * (i + 1)))
    ring = [(55.4, -58.5), (55.4, -30.3), (52.2, -30.3), (52.2, -28.4), (49.6, -28.1), (47.3, -26.4), (46.1, -23.0), (47.3, -19.6),
            (49.6, -17.9), (52.2, -17.6), (52.2, -15.9), (55.4, -15.9), (55.4, 12.3), (54.9, 12.3), (54.9, 23.6), (70.1, 23.6),
            (70.1, 12.3), (69.0, 12.3), (69.0, -15.9), (70.2, -15.9), (70.2, -30.3), (69.0, -30.3), (69.0, -58.5), (70.1, -58.5),
            (70.1, -69.8), (54.9, -69.8), (54.9, -58.5)]
    return {
        'o': [s.ring(ring)],
        'p': p,
        'v': 275,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '...##.##...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
        ],
    }
