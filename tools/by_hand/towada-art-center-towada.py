"""Towada Art Center, 10-9 Nishi-Nibancho, Towada (Ryue Nishizawa, 2006-2008, opened 26 April 2008).

A town of separate white boxes, one gallery to each work, clad in pale metal and joined by low glass corridors round a
lawn that opens to Kanchogai-dori, the cherry avenue on the south-east side; the glass-fronted cafe box with Paul
Morrison's mural stands on the corner with the side street, and one stepped tower rises over the rest.
Sources: Japanese Wikipedia (steel frame; building area 1,685.73 m2, floor area 2,078.38 m2, site 4,358.46 m2; no
heights published), OpenStreetMap way 556758191 (the outline, which shows each box as a projection of one blob),
Wikimedia Commons photographs from the lawn ("Towada Art Center in Aomori.jpg") and from across the avenue at the
corner ("Towada Art Center.jpg", "Towada art center.JPG"), and Esri aerial imagery, where the tower's place and its
long shadow are seen. All heights are estimates from the photographs: the cafe about 9 m, the tower about 16 m with
a step at about 11.5 m, the galleries 5 to 8 m, the glass corridors and low rooms 4.5 m. The boxes take their corners
from the OpenStreetMap outline; the tower is placed from the aerial view. The pin lies on the lawn, about 8 m from
the nearest box. Coordinates here are metres east (e) and north (n) of the pin; the tower uses a frame whose
`along` runs north-east with the avenue and `out` runs south-east towards it.
"""


def draw(h):
    s = h.site(0)          # along = north, out = east
    g = h.site(60)         # along = north-east, with the avenue; out = south-east, towards it
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    # The ground the building covers, as OpenStreetMap outlines it, metres east and north of the pin.
    outline = [(24.9, 5.5), (25.7, 15.1), (15.7, 16.1), (22.3, 24.2), (12.3, 32.1), (6.3, 24.9), (8.3, 21.9), (5.5, 20.8),
               (2.7, 25.7), (-5.3, 20.9), (-2.3, 15.7), (-4.4, 14.5), (-10.1, 23.6), (-24.2, 15.3), (-22.6, 11.9),
               (-48.3, -2.9), (-56.6, 4.5), (-65.5, -5.1), (-54.8, -15.7), (-63.4, -16.2), (-62.2, -27.4), (-54.2, -27.0),
               (-54.8, -39.5), (-48.4, -36.3), (-47.2, -28.9), (-44.1, -28.6), (-40.0, -27.2), (-38.5, -25.7),
               (-37.6, -23.5), (-31.2, -27.2), (-27.2, -20.7), (-31.9, -18.0), (-22.2, -12.4), (-16.9, -20.5),
               (-8.5, -16.1), (-12.0, -9.4), (-9.0, 2.9), (-6.8, 12.4), (5.6, 18.2), (6.0, 19.3), (9.0, 20.0),
               (12.1, 19.7), (13.7, 18.2), (14.3, 16.1), (6.1, 16.9), (5.4, 7.0)]
    p = []
    # The glass corridors and the low rooms between the boxes: the whole outline at one storey.
    p.append(part(ring(outline), 0, 4.5))
    # The cafe on the corner: glass to the avenue and the side street, the mural on its side to the lawn.
    p.append(part(ring([(5.4, 7.0), (24.9, 5.5), (25.7, 15.1), (6.1, 16.9)]), 0, 9.0))
    # Across the corridor to the north, along the side street: a box set at an angle.
    p.append(part(ring([(15.7, 16.1), (22.3, 24.2), (12.3, 32.1), (6.3, 24.9)]), 0, 6.5))
    # A small gallery beside it.
    p.append(part(ring([(5.5, 20.8), (2.7, 25.7), (-5.3, 20.9), (-2.3, 15.7)]), 0, 5.5))
    # The long box on the north side, facing the lawn over the corridor.
    p.append(part(ring([(-4.4, 14.5), (-10.1, 23.6), (-24.2, 15.3), (-18.5, 6.0)]), 0, 7.5))
    # The west end: a box turned square to the others, and two galleries to the south of it.
    p.append(part(ring([(-48.3, -2.9), (-56.6, 4.5), (-65.5, -5.1), (-54.8, -15.7)]), 0, 8.0))
    p.append(part(ring([(-54.8, -15.7), (-63.4, -16.2), (-62.2, -27.4), (-54.2, -27.0)]), 0, 6.0))
    p.append(part(ring([(-54.2, -27.0), (-54.8, -39.5), (-48.4, -36.3), (-47.2, -28.9)]), 0, 5.5))
    # On the avenue side: a small box and a larger one that stands out towards the street.
    p.append(part(ring([(-37.6, -23.5), (-31.2, -27.2), (-27.2, -20.7), (-31.9, -18.0)]), 0, 5.5))
    p.append(part(ring([(-22.2, -12.4), (-16.9, -20.5), (-8.5, -16.1), (-12.0, -9.4)]), 0, 7.0))
    # Inside the cluster, behind the lawn: two middling galleries either side of the tower.
    p.append(part(ring([(-44.0, -6.0), (-36.0, -10.5), (-31.5, -2.5), (-39.5, 2.0)]), 0, 6.5))
    p.append(part(ring([(-17.0, -6.5), (-10.5, -7.5), (-8.5, 4.5), (-15.0, 5.5)]), 0, 6.0))
    # The tower, about 11 by 11 m, and its lower step on the north-east side.
    ta, to = g.of(s.at(-2.5, -26.0))
    p.append(part(g.box(ta - 5.5, ta + 5.5, to - 5.5, to + 5.5), 0, 16.0))
    p.append(part(g.box(ta + 5.5, ta + 12.5, to - 5.5, to + 3.5), 0, 11.5))

    o = [ring(outline)]
    # Its mark: the stepped tower over the low boxes, the cafe box on the right.
    mark = ['...##......',
            '...##......',
            '...####....',
            '...####....',
            '...####.###',
            '##.####.###',
            '##.####.###',
            '###########',
            '###########']
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
