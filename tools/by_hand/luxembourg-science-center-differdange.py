"""Luxembourg Science Center, 1 rue John Ernest Dolibois, Differdange: opened on 5 October 2017 in the former training workshops of the
ArcelorMittal steelworks, the "Léierbud".

One very wide, low hall under a roof that falls gently either way from the middle, a second hall with a glazed roof behind a parapet at
its east end, and lower rooms along the south. The way in, on the car park, is a band of glass under a deep dark fascia.

Sources: a photograph of the entrance front on the opening day (fnr.lu), a satellite picture, Luxembourg's lidar survey of 2024 (0.5 m)
and OpenStreetMap's outline. Measured: the plan and every roof height. Estimated from the photograph: the depth of the fascia. The other
three sides were seen from the air only. A pointed shape by the entrance in the survey, which no photograph explains, and the halls next door
that only an unbuilt project shows are left out.

Frame: h.site(114, 49.52215, 5.89575): `along` runs east-south-east, `out` south-south-west.
"""


def draw(h):
    s = h.site(114, 49.52215, 5.89575)
    P, box = h.part, s.box

    def roof(a0, a1, o0, o1, eave, top, way):
        q = P(box(a0, a1, o0, o1), 0, top, top - eave, 'gabled')
        q[5] = way
        return q

    p = [
        # the wide hall
        roof(-26.4, 33.0, -23.3, 20.8, 5.7, 7.9, 204),
        # its north edge: the glass front under the fascia, and the wall either side
        P(box(-26.4, 5.5, -26.0, -23.3), 0, 5.6),
        P(box(5.5, 24.6, -23.9, -23.3), 3.3, 5.6),
        P(box(24.6, 33.0, -25.4, -23.3), 0, 5.6),
        # the lower rooms along the south, and the raised rooflight on them
        P(box(-26.4, 33.0, 20.8, 23.2), 0, 5.4),
        P(box(-26.4, 18.4, 23.2, 28.4), 0, 5.2),
        P(box(-26.4, -7.6, 28.4, 33.4), 0, 5.1),
        P(box(-25.4, -7.8, 24.2, 25.9), 5.2, 6.3),
        # the glazed hall inside its parapet
        roof(33.6, 55.0, -31.3, 22.6, 5.6, 6.6, 114),
        P(box(33.0, 33.6, -31.8, 23.2), 0, 6.8),
        P(box(55.0, 55.6, -31.8, 23.2), 0, 6.8),
        P(box(33.6, 55.0, -31.8, -31.3), 0, 6.8),
        P(box(33.6, 55.0, 22.6, 23.2), 0, 6.8),
    ]
    o = [s.ring([(-26.4, -26.0), (5.5, -26.0), (5.5, -23.9), (24.6, -23.9), (24.6, -25.4), (33.0, -25.4), (33.0, -31.8), (55.6, -31.8),
                 (55.6, 23.2), (18.4, 23.2), (18.4, 28.4), (-7.6, 28.4), (-7.6, 33.4), (-26.4, 33.4)])]
    mark = ['...#####...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 225, 'g': mark}
