"""HIAP, Helsinki International Artist Programme: building Suomenlinna B 28, Susisaari (a former garrison barracks).

HIAP is a residency programme, not a building. Its office, Gallery Augusta and the Suomenlinna studios are in the
long barracks at Suomenlinna B 28, which it shares with the Nordic Culture Point; its other studios are on the
fourth floor of the Cable Factory and are not drawn. The pin lies inside B 28. OpenStreetMap way 24917000
(Varuskuntakasarmi, B 28, wikidata Q131643567, whose labels name HIAP Gallery Augusta) and the Wikidata coordinates
(60.143193, 24.982902) both put the building here.

Sources: the OpenStreetMap outline (kept as mapped: about 128 m long and 20 to 22 m deep, with a slight bend in the
middle and chamfered corners); Esri World Imagery at zoom 19 (one long gabled roof, ridge down the middle, a row of
chimneys on the south-west slope, gable ends to west and east); the Commons photograph Suomenlinna-B28.jpg (a
single tall storey of plastered red walls with round-arched windows under a dark metal roof, the stone rampart of
Bastion Polhem against its west end). No dimensions are published: the eaves at 6 m and the ridge at 9.5 m are
estimates from the window heights in the photograph and the roof pitch seen from above.

Frame: `along` runs at bearing 113 (east-south-east, the length of the barracks); `out` runs to its right,
south-south-west, toward the side the photograph shows. The building is drawn in two gabled halves meeting at the
bend in the mapped outline.
"""


def draw(h):
    s = h.site(113)
    ring = [[24.9820607, 60.1435106], [24.9829888, 60.1432808], [24.9832751, 60.1432101], [24.9839354, 60.1430643],
            [24.9840288, 60.1430434], [24.9840562, 60.1430341], [24.9840789, 60.1429938], [24.9839527, 60.1428776],
            [24.9838618, 60.1428657], [24.9831782, 60.1430147], [24.9828427, 60.1430973], [24.9828185, 60.1431036],
            [24.9827891, 60.1431117], [24.9824782, 60.1431898], [24.9822546, 60.1432469], [24.9818716, 60.1433481],
            [24.9820033, 60.1434918], [24.9820607, 60.1435106]]
    eave, ridge = 6, 9.5
    # west half: from the chamfered west end to the bend (along about -11)
    west = s.ring([(-70.2, -11.4), (-68.1, -14.6), (-10.8, -11.1), (-11.7, 10.7), (-32.8, 9.3), (-46.7, 8.2), (-70.7, 6.2)])
    # east half: from the bend to the chamfered east end
    east = s.ring([(-10.8, -11.1), (6.9, -10.1), (46.9, -9.4), (54.4, -9.0), (57.3, -5.3), (56.0, 9.3), (51.8, 12.5),
                   (10.5, 12.0), (-11.7, 10.7)])
    parts = [h.part(west, 0, ridge, ridge - eave, 'gabled'),
             h.part(east, 0, ridge, ridge - eave, 'gabled')]
    # the row of small chimneys down the south-west slope, as the aerial view shows them (spacing estimated)
    for a in range(-62, 53, 9):
        o = 4.5 + 0.03 * (a + 11) if a < -11 else 5.2
        parts.append(h.part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 7, 9.2))
    return {
        'o': [ring],
        'p': parts,
        'v': 23,   # looking north-north-east at the long south-west front, the side in the photograph
        'g': [
            '...........',
            '...........',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
