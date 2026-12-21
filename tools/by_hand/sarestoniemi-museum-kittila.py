"""Särestöniemi Museum, Särestöntie 880, Kaukonen, Kittilä: the Gallery (Reima and Raili Pietilä for Reidar
Särestöniemi, completed 1972).

The museum is a farm site by the Ounasjoki: Old Särestö (main building 1873, with its outbuildings), the Gallery of
1972, the studio home (Ateljee) of 1978 about 200 m to the east, and the café and office building of 1988, all three
by the Pietiläs. The record's pin is OpenStreetMap's museum node 4116158945, set in the open about 60 m south-east of
the Gallery. The Gallery is drawn: it is the museum's exhibition building and the one nearest the pin. The café
(way 409751896, which carries OpenStreetMap's café node) and the burnt studio's stone foundation (way 409751895 most
likely) stand just south-west of it and are not drawn; neither is the studio home.

Which outline is the Gallery: the museum's own circuit map (kiertokartta.jpg on sarestoniemimuseo.com) draws the
Gallery as the long narrow building at the north end of the group beside the café and the burnt studio, with Old
Särestö to the south and the studio home far off by the forest. That matches OpenStreetMap way 409751894 (22.9 by
9.4 m, long axis at bearing 33), the outline taken here unchanged.

Sources: the museum's pages (gallery, atelier, brochure), finnisharchitecture.fi ("flat-roofed log structure", unhewn
logs cut to different lengths at the corners, slate stairs and fireplaces, a sauna and a pool; 270 m2 gross area).
Photographs seen: the museum's winter photograph of the Gallery's long side (two storeys of round logs on a low stone
plinth, a shallow roof with a deep log-ended eave). Published: the plan area. Estimated: every height. Some 22 log
courses at about 0.25 m give the wall about 6 m above the plinth; the roof is drawn as a low gable of 0.7 m, as the
photograph shows only a slight slope. The circuit map shows three raised marks along the roof, drawn as chimneys of
the slate fireplaces; their places are estimated. Which long side faces the approach is not established; the model
opens on the south-east side, the one met coming from the café.

Frame: h.site(33) at the Gallery's west corner (OpenStreetMap node of way 409751894): `along` runs north-north-east
with the long side, `out` runs south-east across it, in metres.
"""

LAT, LON = 67.5256717, 24.9799110   # west corner of way 409751894
L, W = 22.9, 9.4                    # mapped length and width


def draw(h):
    s = h.site(33, LAT, LON)
    o = s.box(0, L, 0, W)
    parts = [
        h.part(s.box(-0.3, L + 0.3, -0.3, W + 0.3), 0, 0.6),          # stone plinth
        h.part(o, 0.6, 6.6),                                           # two storeys of logs
        h.part(s.box(-0.6, L + 0.6, -0.6, W + 0.6), 6.6, 7.3, 0.7, 'gabled'),   # shallow roof, deep eaves
    ]
    for a in (4.5, 11.5, 18.5):                                        # slate-fireplace chimneys (estimated)
        parts.append(h.part(s.box(a - 0.5, a + 0.5, W / 2 - 0.5, W / 2 + 0.5), 6.6, 8.2))
    g = [
        '...........',
        '..#..#..#..',
        '..#..#..#..',
        '###########',
        '#.........#',
        '#.##...##.#',
        '#.........#',
        '#.##.#.##.#',
        '#....#....#',
        '###########',
    ]
    return {'o': [o], 'p': parts, 'v': 303, 'g': g}
