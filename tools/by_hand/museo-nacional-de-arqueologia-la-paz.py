"""Museo Nacional de Arqueología (MUNARQ), Calle Tiahuanacu, La Paz: a stone house in the neo-Tiwanaku manner. Two storeys on a
basement stand round three sides of a court open to the street, with a pillared porch in the middle of the court, crowned by a
carved figure, and a tall square tower on the street corner.

Sources: OpenStreetMap way 439933448 (outline of the U and its rear block); four photographs of the street front, the corner
tower and the side (Wikimedia Commons and boliviaesturismo.com); the Esri aerial, half in shadow, for the red roof and the
tower's place at the east corner.

From OpenStreetMap: all plan positions of the wings, the court and the rear block. Estimated from the photographs: every
height (eaves 10 m, tower 17.8 m), the size of the tower and of the porch, the street wall. The height of the rear block is a
guess: no photograph shows it.

Frame: h.site(57) at the point below: `along` runs north-east with Calle Tiahuanacu, `out` runs toward the street, in metres.
"""

LAT, LON = -16.5025, -68.130556


def draw(h):
    s = h.site(57, LAT, LON)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def eaves(a0, a1, o0, o1):
        """The projecting eaves with the low parapet over them."""
        box(a0, a1, o0, o1, 10.0, 9.6)

    # The two wings and the range at the back of the court.
    box(-6.2, 0.6, -17, 0.2, 9.6)
    box(15.5, 23.6, -17.3, -1.4, 9.6)
    box(0.6, 15.5, -17, -6.4, 9.6)
    eaves(-6.9, 1.3, -17.4, 0.9)
    eaves(14.8, 24.3, -17.7, -0.7)
    eaves(1.3, 14.8, -17.4, -5.7)
    # Their roofs, low behind the parapet.
    box(-5.6, 0, -16.4, -0.4, 11.4, 10, 1.4, 'hipped')
    box(16.1, 23, -16.7, -5, 11.4, 10, 1.4, 'hipped')
    box(0, 16.1, -16.4, -7, 11.4, 10, 1.4, 'hipped')
    # The rear block.
    box(0.65, 18.8, -26.1, -17, 8.6)

    # The corner tower: shaft, cornice, the four posts on top.
    box(19.3, 24, -4.3, 0.6, 17.2)
    box(18.5, 24.8, -5.1, 1.4, 17.8, 17.2)
    box(19.3, 24, -4.3, 0.6, 18.3, 17.8)
    for a in (19.2, 22.7):
        for o in (-4.4, -0.7):
            box(a, a + 1.4, o, o + 1.4, 19.2, 17.8)

    # The porch in the court: two pillars, the balcony between them, the roof, the stepped crest and the figure.
    for a in (5.4, 9.7):
        box(a, a + 1.1, -3.4, -2.3, 9.6)
    box(5.4, 10.8, -6.4, -2.6, 5.6, 5.0)
    box(4.8, 11.4, -6.4, -1.7, 10.0, 9.6)
    box(5.4, 10.8, -3.5, -2.3, 10.8, 10)
    box(6.4, 9.8, -3.3, -2.5, 11.5, 10.8)
    box(7.3, 8.9, -3.3, -2.5, 13.2, 11.5)

    # The balconies that run round the court.
    box(0.6, 1.8, -6.4, -2, 5.8, 4.9)
    box(14.3, 15.5, -6.4, -2, 5.8, 4.9)
    box(1.8, 14.3, -6.4, -5.2, 5.8, 4.9)

    # The two flights that come down from the wings toward the porch.
    for i in range(4):
        box(1.8 + .9 * i, 2.7 + .9 * i, -3.2, -2, 5.2 - i, 4.2 - i)
        box(13.4 - .9 * i, 14.3 - .9 * i, -3.2, -2, 5.2 - i, 4.2 - i)

    # The street wall and its gate, returning along the side street.
    box(-6.2, 6.3, 2.6, 3.1, 1.7)
    box(9.9, 26, 2.6, 3.1, 1.7)
    box(25.5, 26, -17.3, 2.6, 1.7)
    box(6.3, 7.2, 2.4, 3.3, 4.2)
    box(9, 9.9, 2.4, 3.3, 4.2)
    box(6.3, 9.9, 2.4, 3.3, 4.8, 4.2)

    o = [s.ring([(-6.2, 0.2), (-6.2, -17), (0.65, -17), (0.65, -26.1), (18.8, -26.1), (18.8, -17.3), (23.6, -17.3), (24, 0.6),
                 (19.3, 0.6), (19.3, -1.4), (15.5, -1.4), (15.5, -6.4), (0.6, -6.4), (0.6, 0.2)])]
    # Its mark: the open court with the figure over its porch, and the tower on the right.
    mark = ['........#.#',
            '........###',
            '........###',
            '........###',
            '.....#..###',
            '###.###.###',
            '###.#.#.###',
            '#########.#',
            '###.#.#.###',
            '###########']
    # From across the street, a little from the left, looking into the court.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
