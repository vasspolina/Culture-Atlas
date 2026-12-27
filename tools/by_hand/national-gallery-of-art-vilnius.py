"""National Gallery of Art, Konstitucijos pr. 22, Vilnius: built 1971 to 1980 as the Museum of the Revolution to the
competition design of Gediminas Baravykas and Vytautas Vielius, rebuilt 2004 to 2009 by Audrius Bucas, Darius Caplinskas
and Gintaras Kuginys (Lithuanian National Museum of Art and Lithuanian Culture Institute pages, as quoted by a web
search). Pale stone blocks, each pushed out past the next, hang over a glass ground floor beside a raised terrace; the
rebuilding added the long low hall on the avenue with two dark boxes standing on its edge.

Sources: OpenStreetMap ways 24569949 and its parts 917589007, 917589008 and 1579947858 for the plan; the museum's
photograph from the south-east, a photograph of the same corner from the steps (Lithuanian Culture Institute), one of the
glazed inner court at night, and Esri World Imagery from above (the stepped blocks, two barrel roof lights, sixteen low
lights on the hall, the court between hall and blocks, the terraces). The aerial photograph shows the roofs leaning about
6 m east and 4 m north of their mapped walls; the map's position is kept. No height is published: the blocks' underside
at 6.5 m and top at 14.5 m, the terrace and hall at 5 m and the dark boxes at 11 m come from people and a van in the
photographs and from shadows, good to about 1.5 m. The avenue side was seen only from above. The ground is drawn level.

`along` runs east-south-east with the avenue (bearing 118), `out` runs south-south-west, towards the river; the
record's pin is on the building.
"""


def draw(h):
    s = h.site(118)
    part, box = h.part, s.box
    p = []
    # The low hall along the avenue, the west terrace level with its roof, the east terrace and the steps down from it.
    p.append(part(box(-48.0, 61.6, -25.6, -11.5), 0, 5.0))
    p.append(part(box(-48.0, -3.2, -11.5, 33.3), 0, 5.0))
    p.append(part(box(47.0, 61.6, -11.5, -1.0), 0, 5.0))
    p.append(part(box(47.5, 63.0, -1.0, 24.6), 0, 4.6))
    for i in range(4):
        p.append(part(box(52.0, 62.0, 24.6 + i * 2.6, 27.2 + i * 2.6), 0, 3.7 - i * 1.0))
    for i in range(8):
        for o in (-18.0, -6.3):
            p.append(part(box(-44.6 + i * 4.5, -42.8 + i * 4.5, o, o + 7.6), 5.0, 6.0))
    # The two dark boxes on its street edge.
    p.append(part(box(-34.2, -7.2, -25.7, -20.8), 0, 11.0))
    p.append(part(box(34.6, 61.5, -25.7, -20.8), 0, 11.0))
    # The glass ground floor and the stone piers under the blocks.
    p.append(part(box(-1.0, 46.0, 0, 25.5), 0, 6.5))
    for a0, a1, o in ((1.0, 4.5, 30.0), (13.5, 17.0, 32.5), (26.0, 29.5, 29.8), (40.0, 44.0, 26.5)):
        p.append(part(box(a0, a1, 25.5, o), 0, 6.5))
    # The hanging blocks, west to east, each to its own line at both ends.
    for a0, a1, o0, o1, z in ((-3.1, 9.4, -1.0, 35.1, 14.3), (9.4, 22.8, -4.5, 38.2, 14.5), (22.8, 35.0, -5.5, 35.2, 14.6), (35.0, 50.0, 13.0, 32.3, 14.8), (35.0, 47.5, -3.5, 13.0, 14.7)):
        p.append(part(box(a0, a1, o0, o1), 6.5, z))
    # The two barrel roof lights.
    p.append(part(box(22.5, 36.0, 8.5, 14.0), 14.6, 17.5, 2.9, 'round'))
    p.append(part(box(8.5, 22.5, 15.5, 21.0), 14.5, 17.4, 2.9, 'round'))
    o = s.ring([(-48.0, -25.6), (61.6, -25.6), (63.0, -1.0), (63.0, 24.6), (62.0, 24.6), (62.0, 35.0), (52.0, 35.0), (52.0, 24.6),
                (50.0, 24.6), (50.0, 32.3), (35.0, 32.3), (35.0, 35.2), (22.8, 35.2), (22.8, 38.2), (9.4, 38.2), (9.4, 35.1),
                (-3.1, 35.1), (-3.1, 33.3), (-48.0, 33.3)])
    # The stepped blocks hanging over the glass, the barrel lights on top, the steps at the right.
    mark = ['.....##.##.',
            '...########',
            '.##########',
            '###########',
            '###########',
            '###########',
            '..#..#..#..',
            '..#..#..###',
            '..#..#.####']
    return {'o': [o], 'p': p, 'v': 325, 'g': mark}
