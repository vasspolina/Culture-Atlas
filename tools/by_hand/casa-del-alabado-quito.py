"""Museo de Arte Precolombino Casa del Alabado, Quito: a 17th-century house (the door is dated 1671) of two storeys round two courts.

Plan: OpenStreetMap's outlines and courts (the front house carries the museum's name there), which agree with the Esri
satellite view; ridges are read from that view. A press photograph (Primicias, 2026) shows the plain white front on Calle Cuenca with its stone doorway
and balconies; photographs on Flickr and Wanderlog show the first court: timber galleries over stone columns on the long
sides, three white arches carrying a terrace at the street end. Heights are estimates from them: eaves 7 m, ridges 9.4 m.
The rear house round the planted court is taken for the museum's second court, which the press describes; how far the museum runs
beyond it is not known, and nothing further back is drawn. Its heights are a guess. The doorway's place along the front is an estimate.
`along` runs with Calle Cuenca (bearing 37.5), `out` towards the street (south-east).
"""


def draw(h):
    s = h.site(37.5)
    p = []

    def add(ring, base, top, roof=0, shape='', face=None):
        p.append([[ring], base, top, roof, shape, face, 0])

    b = s.box
    A, B = 37.5, 217.5                                          # falling with along, against along
    # The front house: street wing, the wing behind the court, the two side wings with their galleries.
    add(b(-4.9, 21.2, 8.9, 19.1), 0, 9.4, 2.4, 'gabled')
    add(b(-4.0, 18.6, -10.0, -1.7), 0, 9.4, 2.4, 'gabled')
    add(b(-4.4, -2.2, -1.7, 8.9), 0, 9.0, 1.2, 'skillion', B)
    add(b(-2.2, 2.2, -1.7, 8.9), 0, 9.0, 1.6, 'skillion', A)
    add(b(2.2, 4.0, -1.7, 8.9), 3.3, 3.8)                       # the galleries towards the court
    add(b(2.2, 4.1, -1.7, 8.9), 6.6, 7.4, 0.6, 'skillion', A)
    add(b(16.6, 20.0, -1.7, 8.9), 0, 9.2, 1.6, 'skillion', A)
    add(b(11.6, 16.6, -1.7, 8.9), 0, 9.2, 1.8, 'skillion', B)
    add(b(9.7, 11.6, -1.7, 8.9), 3.3, 3.8)
    add(b(9.6, 11.6, -1.7, 8.9), 6.6, 7.4, 0.6, 'skillion', B)
    for o in (-1.3, 1.3, 3.9, 6.4):
        for a in (3.75, 9.95):
            add(b(a - 0.22, a + 0.22, o - 0.22, o + 0.22), 0, 6.7)
    # Three arches at the street end, with a terrace on them.
    for a in (4.1, 5.9, 7.8, 9.6):
        add(b(a - 0.25, a + 0.25, 6.7, 7.2), 0, 2.9)
    add(b(3.9, 9.8, 6.7, 8.9), 2.7, 3.8)
    add(b(3.9, 9.8, 6.7, 6.95), 3.8, 4.7)
    # The doorway and the balconies on the street.
    add(b(5.6, 9.2, 19.1, 19.4), 0, 3.7)
    for a in (-2.2, 2.6, 7.4):
        add(b(a - 0.95, a + 0.95, 19.1, 19.75), 4.2, 5.1)
    # The rear house round the planted court.
    add(b(-5.0, 18.4, -15.1, -10.0), 0, 8.2, 1.7, 'gabled')
    add(b(-5.0, 3.9, -19.0, -15.1), 0, 8.2, 1.5, 'skillion', A)
    add(b(8.9, 18.4, -19.0, -15.1), 0, 8.2, 1.5, 'skillion', B)
    add(b(-5.0, 18.4, -22.9, -19.0), 0, 8.2, 1.5, 'skillion', 127.5)
    outline = [s.ring([(-4.9, 19.1), (21.2, 19.1), (18.6, -1.7), (18.4, -22.9), (-5.0, -22.9), (-4.0, -10.0), (-4.4, 8.9)]),
               b(4.0, 9.7, -1.7, 8.9), b(3.9, 8.9, -19.0, -15.1)]
    # Its mark: tiled eaves, balconies, the great stone door.
    mark = ['.#########.',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '###########',
            '#######...#',
            '#.##.##...#',
            '#.##.##...#']
    return {'o': outline, 'p': p, 'v': 318, 'g': mark}
