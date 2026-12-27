"""Musee national du Tchad, N'Djamena, opposite the Palais du 15 Janvier.

From the view of the front across the avenue (Wikimedia Commons, "Musee national 2.jpg"), a view from the garden to the
north (momaa.org) and Esri's imagery. Two brown stone-clad blocks set one behind the other with a deep slot between
them; the front one is cut by a wide portal whose sides splay in to two tall windows under a deep lintel; a small dome
stands on the back block and a low annex on the south-east side. The National Library beside it is its twin and is not
drawn: it is a building of its own.
The outline is OpenStreetMap's (32.7 by 29 m), split as the imagery shows. Heights are estimates from the width of the
front in the photograph (about 11 m high for 29 m wide). `along` runs with the front, west to east (bearing 119), `out`
runs away from the avenue, from the middle of the building.
"""


def draw(h):
    s = h.site(119, 12.125407, 15.077427)
    part = h.part
    p = []
    f, H = -16.35, 11.0
    # The front block: its body behind the portal, the two splayed cheeks, and the lintel.
    p.append(part(s.box(-14.5, 14.5, f + 4.2, -0.9), 0, H))
    p.append(part(s.ring([(-14.5, f), (-11.3, f), (-6.0, f + 4.2), (-14.5, f + 4.2)]), 0, H))
    p.append(part(s.ring([(14.5, f), (11.3, f), (6.0, f + 4.2), (14.5, f + 4.2)]), 0, H))
    p.append(part(s.ring([(-11.3, f), (11.3, f), (6.0, f + 4.2), (-6.0, f + 4.2)]), 7.4, H))
    # The pier between the two windows, and the steps.
    p.append(part(s.box(-1.0, 1.0, f + 3.4, f + 4.2), 0, 7.4))
    p.append(part(s.box(-9.0, 9.0, f - 1.6, f + 3.4), 0, 0.5))
    # The slot, then the back block with its dome.
    p.append(part(s.box(-11.5, 11.5, -0.9, 0.7), 0, 9.6))
    p.append(part(s.box(-14.3, 14.3, 0.7, 16.35), 0, 10.6))
    p.append(part(s.circle(-0.5, 8.4, 2.5, 24), 10.6, 12.6, 1.9, 'dome'))
    # The low annex on the south-east side.
    p.append(part(s.box(14.5, 17.8, -11.8, 0.6), 0, 4.2))
    # Plant on the front block's roof.
    p.append(part(s.box(3.0, 7.0, -8.8, -6.6), H, H + 1.1))
    p.append(part(s.box(3.0, 7.0, -5.4, -3.2), H, H + 1.1))
    p.append(part(s.box(-10.5, 1.0, -7.4, -6.6), H, H + 0.6))
    mark = ['###########',
            '###########',
            '###########',
            '##.......##',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##']
    o = [s.ring([(-14.5, f), (14.5, f), (14.5, -11.8), (17.8, -11.8), (17.8, 0.6), (14.3, 0.7), (14.3, 16.35), (-14.3, 16.35), (-14.5, -0.9)])]
    # From the avenue on the north-east, a little from the north so that both blocks show.
    return {'o': o, 'p': p, 'v': 192, 'g': mark}
