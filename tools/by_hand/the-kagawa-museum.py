"""The Kagawa Museum, Takamatsu: opened as the prefecture's history museum in 1999, the Kagawa Museum since 2008.

Two stone blocks with a glass hall between them: a low one to the north and a tower to the south, each under a roof that
curves up toward the hall. From photographs of the west side (walkerplus.com) and of the entrance on the east side (Kagawa's
tourism association, on asoview.com) and the aerial picture of the Geospatial Information Authority of Japan. The plan is
OpenStreetMap's. The top, 44 m above the ground, is measured in the city's 3D model (Project PLATEAU, 2022). The other
heights are read from the west photograph against that: tower eaves 37.5 m, the shoulder beside it 35.5 m, the low block
20.7 to 27.3 m, the glass 20.5 m. They agree with how far the roofs lean in the aerial picture. Estimated: the open
ground floor on the street side (7 m high, 6 m deep, with few columns).
`along` runs 96 degrees (to the street), `out` runs 186 degrees (from the low block to the tower).
"""


def draw(h):
    s = h.site(96, 34.3497, 134.0534)

    def vault(a0, a1, low, high, eave, top, falls):
        """A roof that rises in a curve from its low edge to its high edge, in six sloping strips."""
        z = lambda t: eave + (top - eave) * (1 - (1 - t) ** 1.8)
        out = []
        for i in range(6):
            t0, t1 = i / 6, (i + 1) / 6
            o0, o1 = low + (high - low) * t0, low + (high - low) * t1
            out.append([[s.box(a0, a1, min(o0, o1), max(o0, o1))], eave, round(z(t1), 2), round(z(t1) - z(t0), 2), 'skillion', falls, 0])
        return out

    bay = [(8, -6), (14.7, -6), (15.8, -2.6), (16.5, 1.3), (16.2, 5.8), (15, 9.3), (8, 9.3)]
    p = [
        # The low block over its open ground floor.
        h.part(s.box(-38, 16.5, -30.6, -6), 0, 7),
        h.part(s.box(16.5, 22.6, -10, -6), 0, 7),
        h.part(s.box(20.4, 21.6, -21, -19.8), 0, 7),
        h.part(s.box(20.4, 21.6, -30, -28.8), 0, 7),
        h.part(s.box(-38, 22.6, -30.6, -6), 7, 20.7),
        *vault(-38, 22.6, -30.6, -6, 20.7, 27.3, 6),
        # The tower, the same.
        h.part(s.box(-36.7, 12.4, 9.3, 32.5), 0, 7),
        h.part(s.box(12.4, 18.4, 9.3, 13.3), 0, 7),
        h.part(s.box(16.2, 17.4, 22, 23.2), 0, 7),
        h.part(s.box(16.2, 17.4, 30.8, 32), 0, 7),
        h.part(s.box(-36.7, 18.4, 9.3, 32.5), 7, 37.5),
        *vault(-36.7, 18.4, 32.5, 9.3, 37.5, 44, 186),
        h.part(s.box(-31, 9, 4.5, 9.3), 20.5, 35.5),
        # The glass hall, its bowed bay over the entrance, and the plant floor on its roof.
        h.part(s.box(-34.5, 11, -6, 9.3), 0, 20.5),
        h.part(s.ring(bay), 9, 20.5),
        h.part(s.box(-30, 4, -6, 4.5), 20.5, 23),
    ]
    o = s.ring([(22.6, -30.6), (-38, -30.6), (-38, -6), (-34.5, -6), (-34.5, 9.3), (-36.7, 9.3), (-36.7, 32.5), (18.4, 32.5), (18.4, 9.3), (15, 9.3),
                (16.2, 5.8), (16.5, 1.3), (15.8, -2.6), (14.7, -6), (22.6, -6)])
    mark = ['..###......',
            '#####......',
            '#####......',
            '#####...##.',
            '#####...###',
            '#####.#.###',
            '#####.#.###',
            '#####.#.###',
            '#####.#.###',
            '#..##...##.',
            '#..##.#.##.']
    return {'o': [o], 'p': p, 'v': 292, 'g': mark}
