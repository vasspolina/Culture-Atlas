"""Designmuseum Danmark, Copenhagen: the former Frederiks Hospital, Bredgade 68 (Nicolai Eigtved and Lauritz de Thurah,
1752 to 1757; made a museum by Kaare Klint and Ivar Bentsen, 1920s).

Four wings round the garden court Grønnegården, between Bredgade and Amaliegade. OpenStreetMap maps the block as one
flat ring with the court as a hole (relation 5693118, named, with the court way 27291215); that outline is kept here,
corner for corner. The heights are estimated from photographs (Wikimedia Commons: the front from the forecourt on
Bredgade, and the forecourt at night): on the Bredgade side a two-storey centre pavilion of seven bays under a hipped
tile roof with a pediment, about 12 m to the eaves and 19 m to the ridge; the rest of the wings one tall storey under a
steep tile roof, about 6.5 m to the eaves and 12 m to the ridge. No heights are published that I found; the plan sizes
come from the mapped outline (about 87 by 113 m, wings 14 to 15 m deep, court 58 by 85 m).

The pavilions that flank the forecourt on Bredgade are separate buildings in OpenStreetMap and are not drawn here.

`along` runs north-north-east, with the Bredgade front (bearing 25); `out` runs east-south-east, from the Bredgade
front (out = -5) to the Amaliegade wing (out = 108). The court lies between along -29 and 29, out 9.5 and 94.
"""


def draw(h):
    s = h.site(25, 55.686573, 12.592794)
    part = h.part
    outer = s.ring([(43.2, 108.2), (44.0, -3.5), (12.2, -3.7), (12.3, -5.1), (0.4, -5.2), (-14.9, -5.3), (-14.9, -4.5),
                    (-43.3, -4.6), (-44.0, 107.7), (-0.8, 107.9)])
    court = s.ring([(-29.6, 93.6), (-28.7, 9.2), (0.3, 9.5), (29.0, 9.9), (28.1, 94.2), (-1.0, 93.9)])
    eave, ridge = 6.5, 12.0
    p = []
    # The Bredgade wing, either side of the pavilion, and the Amaliegade wing: hipped at their ends.
    p.append(part(s.box(-43.6, 43.8, -4.6, 9.5), 0, ridge, ridge - eave, 'hipped'))
    p.append(part(s.box(-43.8, 43.4, 94.0, 108.0), 0, ridge, ridge - eave, 'hipped'))
    # The two long side wings between them.
    p.append(part(s.box(-43.8, -29.2, 9.5, 94.0), 0, ridge, ridge - eave, 'gabled'))
    p.append(part(s.box(28.8, 43.6, 9.5, 94.0), 0, ridge, ridge - eave, 'gabled'))
    # The centre pavilion on the forecourt: two storeys under a hipped roof.
    p.append(part(s.box(-14.9, 12.3, -5.25, 10.5), 0, 19.0, 7.0, 'hipped'))
    # Its two chimneys, either side of the ridge's ends.
    for a in (-9.0, 6.4):
        p.append(part(s.box(a - 0.8, a + 0.8, 1.6, 3.4), 15.0, 21.0))
    mark = [
        '...........',
        '....###....',
        '...#####...',
        '..#######..',
        '.#########.',
        '..#.#.#.#..',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#####.#####',
    ]
    return {'o': [outer, court], 'p': p, 'v': 115, 'g': mark}
