"""Palazzo Zuckermann, Corso Garibaldi 33, Padua: a town palace of three tall storeys and thirteen bays, the middle three and both ends brought forward,
with a heavy cornice and a parapet over it; now the city's museum of applied arts and the Museo Bottacin.

Measured: plan from the Veneto region's building outlines (1:5,000) laid over its 2024 aerial, which also gives where each roof, the machine deck and the
light court lie. No surveyed height is open for Padua. The parapet's top came out at 21.3 m from an open street panorama (Panoramax, 6 March 2026) with
the camera placed by the plan, and at 19.5 m from a straight-on photograph (padovacultura.padovanet.it) by the width
of the three middle bays; 20.6 here, good to about 1 m, and the cornice 1.3 m below it.
Estimated: everything behind the front: the rear wings' height (17.5 to 19), the deck (18.3) and all roof slopes.
Left out: balconies, the two small rounded terraces at the garden corners, plant on the roof, the garden and its fountain wall.

Frame: `along` runs north by east with Corso Garibaldi (bearing 9.7), `out` east to the street.
"""


def draw(h):
    s = h.site(9.7, 45.4115, 11.8783)
    b, part = s.box, h.part
    C, P = 19.3, 20.6                                   # cornice, parapet

    def lean(ring, low, high, falls):
        q = part(ring, low, high, high - low, 'skillion')
        q[5] = falls
        return q
    ps = [
        part(b(-26.9, -23, -4.8, 1.3), 0, C), part(b(-23, -8.5, -4.8, .7), 0, C),       # front range: ends and middle stand forward
        part(b(-8.5, 3.4, -4.8, 1.3), 0, C), part(b(3.4, 17.7, -4.8, .7), 0, C), part(b(17.7, 22.9, -4.8, 1.3), 0, C),
        part(b(-27.6, 23.6, .7, 2), C - .7, C),                                 # cornice
        part(b(-26.7, 22.7, .1, 1), C, P),                                      # parapet
        lean(b(-26.7, 22.7, -4.8, .1), C, 20.9, 99.7),
        part(b(17.3, 22.9, -6.7, -4.8), 0, C),
        part(b(-10.5, -7, -19.7, -4.8), 0, 20.3, 1, 'gabled'),
        part(b(-7, 5.5, -19.7, -4.8), 0, 18.3),                                 # deck over the stairs
        part(b(5.5, 17.3, -13, -4.8), 0, 21, 1.7, 'hipped'),
        part(b(5.5, 17.3, -19.7, -13), 0, 19, 1.5, 'hipped'),                   # rear wings
        part(b(-24.3, -10.5, -19.7, -13), 0, 19, 1.5, 'hipped'),
        part(b(-24.3, -19.5, -13, -8.5), 0, 17.5),
        lean(b(-24.3, -10.5, -8.5, -4.8), 17.5, 19, 279.7),
        part(b(-24.3, -10.5, -8.5, -4.8), 0, 17.5),
    ]
    o = [s.ring([(-26.9, 1.3), (-26.9, -4.8), (-24.3, -4.8), (-24.3, -19.7), (17.3, -19.7), (17.3, -6.7), (22.9, -6.7), (22.9, 1.3)]),
         b(-19.5, -10.5, -13, -8.5)]
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': o, 'p': ps, 'v': 305, 'g': mark}
