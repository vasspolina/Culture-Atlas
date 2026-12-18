"""Museu Nacional de Arte Antiga, Rua das Janelas Verdes, Lisbon: the Palacio Alvor (late 17th century, for Francisco de
Tavora, 1st Count of Alvor; bought in 1759 by Paulo de Carvalho e Mendonca; the museum from 1884; its east wing rebuilt
1942 to 1947) and the annex to its west (Guilherme Rebelo de Andrade, opened 1940) on the site of the demolished
convent of Santo Alberto, whose 17th-century chapel, the Capela das Albertas, stands between the two.

OpenStreetMap maps the museum well in plan (relation 22231079: the palace, the annex, the chapel and the link between
them as parts) but gives no heights. The plan here is that mapping, squared up in a frame along the palace; the Esri
aerial view agrees with it to a few metres. The heights and roofs are read from photographs on Wikimedia Commons: the
annex's west front with its stair and portal ("Museu Nacional de Arte Antiga, Fachada Oeste 01", "MNAA.jpg"), the
annex seen from the river ("Palacio Alvor (visto da gare Maritima da Rocha Conde de Obidos) 8275", "... de Alcantara
8262"), the palace's garden front ("Lisbonne MNAA arriere") and its street front ("Museu Nacional de Arte Antiga2081").
Published: the dates, the architect and the plan. Estimated: every height. The palace stands two storeys on the street
and three on the garden, which lies lower; here it stands to its garden eaves, 15.5 m, under a hipped tiled roof that
rides higher over its south-west half (to 21.5 m) than over the rest (20 m). The annex is two gallery storeys over a
podium on the west and four storeys towards the river; here 19 m to the cornice, with tiled pavilion roofs on three
corners (23.5 m) and a two-tier raised block with a hipped roof over its middle (26.5 m), and the long glazed roof of
its south range. The chapel 13 m with a 3.5 m gable roof.

`along` runs north-east (bearing 60.2) up Rua das Janelas Verdes, from the annex's west front (along = -71.4) to the
palace's east end (along = 88.1); `out` runs south-south-east, from the street front (out = -15.6) towards the river:
the palace's garden front is at out = 6.6, the annex's south front at out = 25.4.
"""


def draw(h):
    s = h.site(60.2)
    part = h.part
    p = []
    # The palace: one long range along the street, without the link block at its south-west end.
    palace = s.ring([(-16.9, -15.6), (88.1, -15.5), (88.1, -4.5), (82.6, -4.5), (82.6, 6.7), (48.8, 6.6), (48.8, 8.0),
                     (21.8, 8.0), (21.8, 6.6), (-11.3, 6.6), (-11.3, -6.5), (-16.9, -6.5)])
    p.append(part(palace, 0, 15.5))
    # Its roof: higher over the south-west half, lower over the north-east half and the east end.
    p.append(part(s.box(-16.9, 26, -15.6, 6.6), 15.5, 21.5, 6.0, 'hipped'))
    p.append(part(s.box(26, 82.6, -15.6, 6.6), 15.5, 20.0, 4.5, 'hipped'))
    p.append(part(s.box(82.6, 88.1, -15.5, -4.5), 15.5, 19.0, 3.5, 'hipped'))
    # The link between palace and annex.
    p.append(part(s.ring([(-16.9, -6.5), (-11.3, -6.5), (-11.3, 6.6), (-16.9, 6.6), (-16.9, -3.0), (-21.0, -3.0),
                          (-21.0, -6.5)]), 0, 15.0))
    # The Capela das Albertas, its front on the street.
    p.append(part(s.box(-39.0, -16.9, -15.6, -6.5), 0, 16.5, 3.5, 'gabled'))
    # The annex.
    annex = s.ring([(-71.4, -15.9), (-39.0, -15.9), (-39.0, -6.5), (-21.0, -6.5), (-21.0, -3.0), (-16.9, -3.0),
                    (-16.9, 12.3), (-21.0, 12.3), (-21.0, 25.4), (-71.4, 25.3)])
    p.append(part(annex, 0, 19.0))
    # Its raised middle: a wide attic under a low hipped roof, and on it a higher block with a tall hipped roof.
    p.append(part(s.box(-63, -37, -11, 9), 19.0, 22.5, 1.5, 'hipped'))
    p.append(part(s.box(-58, -42, -7, 5), 21.0, 26.5, 3.5, 'hipped'))
    # Pavilions on three corners: the two ends of the west front and the river front's east end.
    for a0, a1, o0, o1 in ((-71.4, -63.4, -15.9, -7.9), (-71.4, -63.4, 17.3, 25.3), (-29.0, -21.0, 17.4, 25.4)):
        p.append(part(s.box(a0, a1, o0, o1), 19.0, 23.5, 3.0, 'hipped'))
    # The glazed roof over the south range's galleries.
    p.append(part(s.box(-61, -29, 11, 17), 19.0, 21.0, 2.0, 'gabled'))
    outline = [s.ring([(-71.4, -15.9), (88.1, -15.5), (88.1, -4.5), (82.6, -4.5), (82.6, 6.7), (48.8, 6.6),
                       (48.8, 8.0), (21.8, 8.0), (21.8, 6.6), (-16.9, 6.6), (-16.9, 12.3), (-21.0, 12.3),
                       (-21.0, 25.4), (-71.4, 25.3)])]
    # Its mark: the annex's west front: corner pavilions, the raised middle behind, the portal and its stair.
    mark = ['....###....',
            '##.#####.##',
            '###########',
            '#....#....#',
            '#...###...#',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '###########',
            '..#######..',
            '.#########.']
    # From the garden below the west front, looking north-east: the west front, with the river front to the right.
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
