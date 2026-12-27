"""Museu Abelardo Rodrigues, in the Solar Ferrão, Rua Gregório de Matos 45, Pelourinho, Salvador.

The museum is on the main floor of this large town house of the late 17th or early 18th century (the state heritage
institute, IPAC), which other collections of the same institute share; the whole house is drawn. A long white front on the
street: a row of doors, a row of small windows, then the main floor with its balconies under deep eaves, and a carved
stone portal near the south end. The house is said to have six floors, counting those below the street at the back, where
the ground falls away; only the three above the street are drawn, since the map is flat. Drawn from OpenStreetMap's
outline, one small photograph along the front and one along the back (Flickr), and a satellite view (Esri World Imagery)
for the roof: one ridge from the south end, hipped at the wider north end, and a separate white roof on the block at the
back. No height is published: the eaves at 10.8 m are scaled from a person at the portal; the ridge at 15 m and the back
block's 10 m are estimates.
`along` runs north with the street front, from its south end; `out` runs away from the street.
"""


def draw(h):
    b = 5.0
    s = h.site(b, -12.972616, -38.508368)            # the south-west corner
    p = []

    def add(box, base, top, roof=0, shape=''):
        p.append(h.part(s.box(*box), base, top, roof, shape))

    def slope(pts, low, high, falls):
        q = h.part(s.ring(pts), low - 0.05, high, round(high - low, 2), 'skillion')
        q[5] = falls % 360
        p.append(q)

    north = [(29.0, 0), (44.9, 0), (39.4, 22.3), (29.0, 22.0)]
    # Walls and eaves.
    add((0, 29.0, 0, 21.4), 0, 10.4)
    p.append(h.part(s.ring(north), 0, 10.8))
    add((0, 29.0, -0.7, 21.9), 10.4, 10.8)
    p.append(h.part(s.ring([(29.0, -0.7), (45.7, -0.7), (39.9, 22.9), (29.0, 22.6)]), 10.8, 11.2))
    # The roof: two slopes from the south end, then the hipped north end, a little higher.
    slope([(0, -0.7), (29.0, -0.7), (29.0, 10.8), (0, 10.8)], 10.8, 15.0, b + 270)
    slope([(0, 21.9), (29.0, 21.9), (29.0, 10.8), (0, 10.8)], 10.8, 15.0, b + 90)
    slope([(29.0, -0.7), (45.7, -0.7), (33.5, 11.0), (29.0, 11.0)], 11.2, 15.4, b + 270)
    slope([(45.7, -0.7), (39.9, 22.9), (33.5, 11.0)], 11.2, 15.4, b + 14)
    slope([(39.9, 22.9), (29.0, 22.6), (29.0, 11.0), (33.5, 11.0)], 11.2, 15.4, b + 90)
    # The block at the back.
    add((-0.8, 8.6, 21.4, 30.1), 0, 10.0, 0.6, 'gabled')
    # The portal: jambs and lintel, a broken pediment, the coat of arms.
    add((1.6, 2.3, -0.6, 0), 0, 4.4)
    add((4.7, 5.4, -0.6, 0), 0, 4.4)
    add((1.3, 5.7, -0.9, 0), 4.4, 5.0)
    add((1.5, 2.7, -0.7, 0), 5.0, 5.8)
    add((4.3, 5.5, -0.7, 0), 5.0, 5.8)
    add((2.9, 4.1, -0.6, 0), 5.0, 6.6)
    # The balconies of the main floor.
    for i in range(12):
        a = 3.5 + i * 3.45
        add((a - 1.0, a + 1.0, -0.7, 0), 6.9, 7.8)

    outline = s.ring([(-0.7, 0), (44.9, 0), (39.4, 22.3), (8.7, 21.4), (8.5, 30.2), (-0.9, 30.0)])
    # Its mark: the long front under its roof, the portal at the right.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#####',
            '######.#.##',
            '#.#.#.##.##',
            '#.#.#.##.##']
    # Opens from the street, looking along the front from the portal end.
    return {'o': [outline], 'p': p, 'v': 65, 'g': mark}
