"""Kestner Gesellschaft in the former Goseriedebad, Goseriede 11, Hannover (bathhouse by Carl Wolff, 1902-1905,
Neo-Baroque with Jugendstil detail; converted for the Kestner Gesellschaft and radio ffn by Koch Panse, 1997, with a
glass entrance hall in the middle of the street front).

The whole bathhouse is drawn. OpenStreetMap splits it in two: the way named Goseriedebad (the women's bath, now the
Kestner Gesellschaft's main hall, the 1997 glass front and the halls behind it) and, to the north, the way of radio ffn
(the former men's pool, Stiftstrasse 8), whose street end is the great stone gable with the arched window that the
Kestner Gesellschaft is known by. Both outlines are kept as mapped.

Sources: the street views on Wikimedia Commons ("Goseriedebad building Kestnergesellschaft Goseriede Mitte Hannover
Germany.jpg", "Hannover Fassade Goseriedebad.jpg", "20230320 Goseriedebad Hannover 01.jpg", "Kestner Gesellschaft
neu.jpg"); the LGLN Niedersachsen 20 cm orthophoto (DOP20) for the roofs: the women's hall has a red tiled roof with its
ridge square to the street, rounded at the street end as an apse with a small ridge turret, and the men's hall behind
the gable a long red roof the same way; OpenStreetMap for the outlines and its building:part heights (10-14 m for the
hall behind the glass, 14 m eaves and a cross gable to 22 m at the gable block). The German Wikipedia article gives the
dates and the division of the building. No heights are published: all are estimates scaled from the photographs
(cars, a bicycle) and the orthophoto: the gable's apex 24 m, its finial 27 m, eaves 15 m; the women's hall eaves
14.5 m, ridge 21.5 m, turret 26 m; the glass front 10 m.

`along` runs north up Goseriede (bearing 355) from the pin; `out` runs square to it toward the street (east), the
street front at out = 2 to 5. The women's hall is from along -31 to -11, the glass front -11 to 10, the gable block
10 to 27, the north wing to 32.
"""


def draw(h):
    s = h.site(355)
    part = h.part
    p = []
    # The outlines as OpenStreetMap maps them (ways 208147781, Goseriedebad, and 208147782, radio ffn).
    gose = [[9.7312348, 52.377531], [9.7316297, 52.3775216], [9.7316351, 52.3774499], [9.731636, 52.3774384],
            [9.73164, 52.3774371], [9.7316432, 52.377435], [9.7316453, 52.3774325], [9.7316462, 52.3774297],
            [9.7316457, 52.3774269], [9.731644, 52.3774243], [9.7316412, 52.3774221], [9.7316374, 52.3774205],
            [9.7316382, 52.377409], [9.7316466, 52.3773323], [9.7316575, 52.3773329], [9.7316631, 52.3773007],
            [9.7316673, 52.3773009], [9.7316713, 52.3772821], [9.7316879, 52.3772701], [9.7316972, 52.3772554],
            [9.7316989, 52.3772397], [9.7316931, 52.3772243], [9.7316794, 52.377211], [9.7316828, 52.3771934],
            [9.7317079, 52.3771953], [9.7317144, 52.3771642], [9.731512, 52.3771467], [9.7312389, 52.3771529],
            [9.7312348, 52.377531]]
    ffn = [[9.7316297, 52.3775216], [9.7315955, 52.3777226], [9.7310843, 52.3777383], [9.7309779, 52.3777413],
           [9.7309133, 52.3777504], [9.7309009, 52.3775389], [9.7312348, 52.377531], [9.7316297, 52.3775216]]
    # Low ground: everything inside the two outlines that is not drawn higher (yards, stairs, offices).
    p.append([[gose], 0, 7.0, 0, '', None, 0])
    p.append([[ffn], 0, 9.0, 0, '', None, 0])

    # The women's bath (now the main exhibition hall): a hall square to the street, hipped at the back, ending at the
    # street in a half-round apse with arched windows; a narrow corner pavilion on the south; a curved lower bay in
    # front of the apse; a short lower piece on the north.
    p.append(part(s.box(-26.0, -14.0, -23.9, -4.0), 0, 21.5, 7.0, 'hipped'))
    p.append(part(s.arc(-20.0, -4.0, 0.05, 6.0, 0, 180, 16), 0, 20.5, 6.0, 'pyramidal'))
    p.append(part(s.ring([(-25.0, -1.0), (-25.0, 3.0), (-23.6, 4.0), (-21.9, 4.6), (-20.1, 4.6), (-18.5, 4.1),
                          (-17.0, 3.1), (-14.9, 3.0), (-14.9, -1.0)]), 0, 10.0))
    p.append(part(s.box(-30.4, -26.9, -7.0, 4.8), 0, 14.5))
    p.append(part(s.box(-14.9, -11.3, -5.0, 2.7), 0, 11.0, 1.0, 'hipped'))
    # The ridge turret near the apse: a red tiled shaft and a green lantern with a small cupola.
    p.append(part(s.box(-21.4, -20.0, -3.6, -2.2), 18.0, 23.5))
    p.append(part(s.circle(-20.7, -2.9, 0.75, 12), 23.5, 26.0, 1.2, 'dome'))

    # The 1997 glass entrance front between the two old blocks, and the hall behind it with its strip skylights.
    p.append(part(s.box(-11.3, 9.8, -4.0, 2.2), 0, 10.0))
    p.append(part(s.box(-10.4, 9.5, -14.2, -4.0), 0, 12.5))

    # The great gable of the former men's bath: a block on the street with a cross gable (ridge square to the street),
    # the finial's pedestal at its apex; the plain north wing beside it; the long pool hall behind, hipped at its end.
    q = part(s.box(9.8, 27.3, -7.0, 2.4), 0, 24.0, 9.0, 'gabled')
    q[6] = 1
    p.append(q)
    p.append(part(s.box(17.4, 19.8, 0.6, 2.6), 21.5, 27.2, 1.2, 'pyramidal'))
    p.append(part(s.box(27.3, 32.3, -7.0, 2.2), 0, 15.0))
    p.append(part(s.ring([(13.2, -5.4), (31.1, -5.2), (35.9, -41.2), (18.0, -43.4)]), 0, 22.0, 8.0, 'hipped'))

    # Its mark: the street front, the apse with its turret on the left, the glass front, the great gable.
    mark = ['........#..',
            '.#......#..',
            '.#.....###.',
            '###...#####',
            '####..##.##',
            '####..#...#',
            '####..#...#',
            '###########',
            '###########',
            '###########']
    # The front faces east onto Goseriede: the camera looks west.
    return {'o': [gose, ffn], 'p': p, 'v': 265, 'g': mark}
