"""Museum of Goa, Pilerne Industrial Estate (Dean D'Cruz, completed 2015 on the site of Subodh Kerkar's studio).

A white three-storey block of sharp corners: a tall hall under a corrugated roof, a lower wedge that comes to a point
at the north, an open roof terrace round the hall with a railing, and two low wings with sloping roofs to the west.

The plan is read from several dated Esri satellite pictures and moved about 4.5 m to fit OpenStreetMap's outline, which
is rough. Photographs seen, all on the museum's own site: the north point with the railing, the hall's wall behind it and
the low wing's roof; the roof terrace; the halls inside. No published height was found: every height is an estimate from
those photographs (terrace 8.5 m, hall 12.5 m, wings 5.5 to 6 m). The children's studio to the north, the garden
wall and the small roof by the entrance are left out.
`along` runs north and `out` east, from the record's pin.
"""


def draw(h):
    s = h.site(0, 15.525516, 73.795263)
    part = h.part

    def en(*pts):
        return s.ring([(n, e) for e, n in pts])

    p = []
    hall = [(-1.8, 16.6), (15.5, 23.4), (18.3, 11.5), (0.9, 6.7)]
    terrace = [(-12.8, 12.0), (-4.6, 20.7), (3.6, 31.0), (9.1, 23.0), (9.1, 20.9), (0.9, 6.7), (11.4, 5.6), (6.6, -0.2), (2.7, 2.4), (-0.5, -0.3), (-13.7, 10.2)]
    p.append(part(en(*terrace), 0, 8.5))
    p.append(part(en((0.9, 6.7), (18.3, 11.5), (11.4, 5.6), (6.6, -0.2)), 0, 8.5))
    p.append(part(en(*hall), 0, 12.0))
    # The hall's shallow roof, inside its parapet.
    p.append(part(en((-0.4, 16.2), (14.4, 22.0), (16.8, 12.1), (1.8, 7.9)), 12.0, 12.9, 0.9, 'gabled'))
    # The low wings and their sloping roofs.
    for ring, low, top, d in (([(-15.6, 16.6), (-6.4, 25.7), (-4.6, 20.7), (-12.8, 12.0)], 4.6, 5.8, 315),
                              ([(-13.7, 10.2), (-0.5, -0.3), (-3.7, -3.5), (-16.9, 6.7)], 5.0, 6.2, 220)):
        q = part(en(*ring), 0, top, top - low, 'skillion')
        q[5] = d
        p.append(q)
    # The fin beside the tall door of the north-west wall.
    p.append(part(en((-3.6, 22.0), (-2.4, 23.5), (-3.4, 24.3), (-4.6, 22.8)), 0, 6.8))
    # The terrace railing.
    rail = [(3.6, 31.0), (9.1, 23.0)], [(3.6, 31.0), (-4.6, 20.7)], [(11.4, 5.6), (6.6, -0.2)], [(-4.6, 20.7), (-12.8, 12.0)]
    for (e0, n0), (e1, n1) in rail:
        d = ((e1 - e0) ** 2 + (n1 - n0) ** 2) ** 0.5
        x, y = (n1 - n0) / d * 0.15, -(e1 - e0) / d * 0.15
        p.append(part(en((e0 - x, n0 - y), (e1 - x, n1 - y), (e1 + x, n1 + y), (e0 + x, n0 + y)), 8.5, 9.4))
    mark = ['######.....',
            '######.....',
            '######.#...',
            '#########..',
            '######.###.',
            '######.####',
            '######.####',
            '######.#.##',
            '######.#.##']
    outline = [en((-15.6, 16.6), (-6.4, 25.7), (-4.6, 20.7), (3.6, 31.0), (9.1, 20.9), (15.5, 23.4), (18.3, 11.5), (11.4, 5.6),
                  (6.6, -0.2), (2.7, 2.4), (-0.5, -0.3), (-3.7, -3.5), (-16.9, 6.7), (-13.7, 10.2))]
    return {'o': outline, 'p': p, 'v': 185, 'g': mark}
