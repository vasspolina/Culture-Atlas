"""Museo de Artes Visuales MAVI UC, Plaza Mulato Gil de Castro, Santiago (Undurraga Deves, Cristian Undurraga, 1999 to 2000).

A concrete box closes the east end of the plaza, with a blind wall that carries a blue tile mural. Its roof is two halves:
the southern one sweeps down from a high back wall, the northern one is nearly flat, and a glazed lantern lights the
stair between them. An older house, restored in the same work, runs from the street along the plaza to the museum's door:
a tiled roof falling toward the plaza over an open gallery on posts, and a street front with a round window.

Measured: the outline, from OpenStreetMap (ways 727955516 and 727955517) and the architects' plan, which agree within half
a metre; the museum's heights, from the architects' section at its own scale (Arquitectura Viva): back wall 8.8 m, both
roofs 6.1 m where they meet the stair, lantern 7 m, the bay on the north 5.4 m.
Estimated: the old house: eaves 5 to 5.8 m, back of the roof 8.2 m, from doors and people in the photographs.
Seen: the mural wall, the plaza both ways, the gallery, the street front, Esri's aerial view.

`along` runs east (bearing 80.6) from the museum's south-east corner, `out` runs south.
"""


def draw(h):
    s = h.site(80.6, -33.4376 - 11.7 / 111320, -70.64054 + 8.7 / 92895)
    part = h.part

    def m(pts):          # from the plan, 23 to the metre
        return s.ring([((x - 1408) / 23, (y - 847) / 23) for x, y in pts])

    def slope(ring, base, top, rise):
        return [[ring], base, top, rise, 'skillion', 350.6, 0]
    p = []
    # The southern half: high at the back, falling to the stair.
    p.append(slope(m([(1031, 852), (1031, 672), (1072, 672), (1070, 590), (1428, 590), (1408, 847)]), 0, 8.8, 2.7))
    # The stair between, with its lantern.
    p.append(part(m([(1070, 590), (1069, 503), (1434, 503), (1428, 590)]), 0, 5.8))
    p.append(part(m([(1083, 582), (1083, 511), (1345, 511), (1345, 582)]), 5.8, 7))
    # The northern half behind the mural, and its bay.
    p.append(part(m([(1069, 503), (1068, 253), (1453, 252), (1434, 503)]), 0, 6.1))
    p.append(part(m([(1138, 253), (1138, 218), (1373, 214), (1373, 253)]), 0, 5.4))
    # The upright beside the mural wall, at the museum's door.
    p.append(part(s.box(-17.6, -16.4, -11.2, 0), 0, 7.2))
    # The mural, a shallow raised panel on the plaza wall.
    p.append(part(s.box(-15, -14.7, -24.2, -16.6), 0, 4.4))
    # The old house along the plaza: rooms, gallery posts, and one long roof falling north.
    p.append(part(s.box(-38.2, -17.6, -8.6, 0), 0, 5.4))
    for i in range(8):
        a = -37.6 + i * 2.75
        p.append(part(s.box(a - .13, a + .13, -12, -11.74), 0, 4.8))
    p.append(slope(s.box(-38.2, -17.6, -12.4, 0), 4.8, 8.2, 3.1))
    # The street end.
    p.append(slope(s.ring([(-49.4, 0), (-46.4, -14.8), (-42, -15.6), (-38.2, -14.8), (-38.2, 0)]), 0, 8.3, 2.4))

    outline = s.ring([(-49.4, 0), (-46.4, -14.8), (-42, -15.6), (-38.2, -14.8), (-38.2, -12.4), (-17.6, -12.4), (-14.7, -11.2), (-14.8, -25.8), (-11.7, -25.8),
                      (-11.7, -27.4), (-1.5, -27.5), (-1.5, -25.9), (2, -25.9), (0, 0)])
    # The plaza wall: a concrete face with the mural set in it, the upright at its right.
    mark = ['.......####',
            '###########',
            '###########',
            '##.....####',
            '##.....#.##',
            '##.....#.##',
            '##.....#.##',
            '########.##']
    return {'o': [outline], 'p': p, 'v': 125, 'g': mark}
