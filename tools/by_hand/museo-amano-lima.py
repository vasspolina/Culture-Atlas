"""Museo Amano, Miraflores, Lima: a plain three-storey museum of 1964, its two upper floors hung out over the entrance.

Plan: from the Esri satellite view; OpenStreetMap's block is smaller and set askew. The front is known from the museum's own photograph on Google
Arts & Culture: two closed upper floors between white bands, slats at the left end, the ground floor set back under them, a low
penthouse behind the roof edge. The front is about 17 m wide in the satellite view, which makes it 11.4 m high in that photograph. The back has
been seen only from above: its height and the two light wells are estimates. The roof that adjoins on the
north-east (its own wall, set back 5 m from this front) and the low building to the south-west are taken for neighbours and left out.
`along` runs with the street front (bearing 47), `out` away from Calle Retiro.
"""


def draw(h):
    s = h.site(47)
    p = []

    def add(ring, base, top):
        p.append([[ring], base, top, 0, '', None, 0])

    b = s.box
    F = -11.0
    # The street block: ground floor set back, the garage end less so, and the two closed floors over it.
    add(b(-14.6, 1.3, F + 3.0, 1), 0, 3.9)
    add(b(-14.8, -10.6, F + 1.0, F + 3.0), 0, 3.9)
    add(b(-14.9, 1.6, F + 0.35, 1), 3.9, 11.3)
    for z in (3.8, 7.45, 11.0):                                 # white bands
        add(b(-15.1, 1.8, F, 1), z, z + 0.35)
    add(b(-15.1, -14.8, F, 1), 4.1, 11.0)                       # white edge at the right end
    for i in range(8):                                          # slats at the left end
        a = 1.4 - i * 0.48
        add(b(a - 0.09, a + 0.09, F + 0.05, F + 0.35), 4.15, 11.0)
    add(b(-14.0, 0.6, -7.2, 1), 11.35, 12.1)                    # penthouse
    # Behind it, round the wells.
    add(b(-11.2, -8.0, 1, 9.6), 0, 11.0)
    add(b(-1.6, 1.6, 1, 9.6), 0, 11.0)
    add(b(-5.6, -4.4, 1, 9.6), 0, 11.0)
    add(b(-15.0, -11.2, 5.8, 9.6), 0, 11.0)
    add(b(-15.0, 1.6, 9.6, 16.6), 0, 11.0)
    # Its mark: the slats, the two closed floors with the reliefs, the open ground floor.
    mark = ['###########',
            '#.#.#######',
            '#.#.#######',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '.#.......##',
            '.#.......##']
    outline = [s.ring([(-15.1, F), (1.8, F), (1.6, 16.6), (-15.0, 16.6)])]
    return {'o': outline, 'p': p, 'v': 144, 'g': mark}
