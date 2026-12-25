"""Memory July 15 Museum (Hafıza 15 Temmuz Müzesi), Burhaniye, Üsküdar, Istanbul (opened 15 July 2019).

Built for the 15 July Association at the Asian end of the 15 Temmuz Şehitler Köprüsü, on the slope below the
Şehitler Makamı (the stone lattice dome of the martyrs' memorial, about 25 m east of the building's east tip; not
drawn here). Architect Hilmi Şenalp is named as its curator (Turkish Museums; Küre Ansiklopedi). Published: about
1,500 m2 on two floors (Türkiye Gazetesi; İstiklal). Sources: those figures; OpenStreetMap way 1114859805
("Hafıza 15 Temmuz Müzesi"), whose outline Esri World Imagery confirms: a wedge about 60 m along its south side,
narrowing to a point in the east, its north-east side a straight diagonal, with a 16 by 22 m arm at its north-west
corner; the imagery shows a grey roof over the wedge and a lighter, separate roof over the arm. Photographs (Anadolu
Ajansı; Wikimedia Commons "Hafıza 15 Temmuz" 1 to 11) show plain grey stone walls, a taller block lettered
"HAFIZA 15 TEMMUZ" under a deep wood-lined eave, and a lower block with a parapet of planters beside it. No full
exterior view was found. Heights are estimates from those photographs: the wedge 10 m, the arm 7 m; the ground falls
across the site and is taken as level. The small white-roofed box north of the arm (OSM way 1333668846) is left out.
`along` runs east along the south facade (bearing 91) from the south-west corner; `out` runs square to it, to the
south.
"""

A = [29.0412932, 41.0374126]   # north corner of the arm
B = [29.0411232, 41.0373419]
C = [29.0412531, 41.0371644]
D = [29.0411492, 41.0371211]
E = [29.0412651, 41.0369628]   # south-west corner
F = [29.0419727, 41.0369562]   # east tip
G = [29.0419809, 41.0369752]
H = [29.0415704, 41.0371947]
I = [29.0414634, 41.0372519]
J = [29.041423, 41.0372351]


def draw(h):
    s = h.site(91, E[1], E[0])
    outline = [A, B, C, D, E, F, G, H, I, J, A]
    wedge = [C, D, E, F, G, H, I, J, C]
    arm = [A, B, C, J, A]
    # eave: the wood-lined roof edge overhangs the lettered north-east wall by about 1.5 m
    ha, ho = s.of(H)
    ga, go = s.of(G)
    ia, io = s.of(I)
    eave = s.ring([(ia, io), (ha, ho), (ga, go), (ga + 0.85, go - 1.25), (ha + 0.85, ho - 1.25), (ia + 0.85, io - 1.25)])
    parts = [
        h.part(wedge, 0, 10),
        h.part(eave, 9.4, 10),
        h.part(arm, 0, 7),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 215,
        'g': [
            '#..........',
            '##.........',
            '###........',
            '###........',
            '#####......',
            '#######....',
            '#########..',
            '###########',
        ],
    }
