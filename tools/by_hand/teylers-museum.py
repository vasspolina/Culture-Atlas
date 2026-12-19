"""Teylers Museum, Spaarne 16, Haarlem: the museum on the west bank of the Spaarne between the Damstraat and the
Bakenessergracht. Leendert Viervant's Ovale Zaal (designed from 1779, opened 1784) behind Pieter Teyler's house on
the Damstraat, the Fundatiehuis (part of the museum since December 2021); the reading room and gallery of 1825 and the
painting galleries of 1838 and 1893; the Spaarne wing of 1878 to 1885, the entrance building with its sculpted front,
skylit hall and rotunda by Christian Ulrich of Vienna and the fossil galleries and instrument room behind it by
Adrianus van der Steur; Hubert-Jan Henket's extension (competition 1990): the former Zegelwaarden building of 1951 on
the Bakenessergracht, turned into depot and offices in 1993, and the garden room (now the cafe) and temporary
exhibition hall of 1996. The museum shop at Spaarne 18 (since 2002) and the two small outbuildings beside it, mapped
in the same OpenStreetMap site, are drawn too.

Sources: OpenStreetMap site relation 9424494 ("Teylersmuseum", wikidata Q474563) and its eight buildings (ways
265312958 the main building, 265313125 "uitbreiding Teylers" 1996, 265313117 the 1951 building, 265313088 Teylers
Fundatiehuis, 265313111 Spaarne 18, 265313293, 265313191, 265313151), whose plans are the outline and set the parts;
3D BAG (3dbag.nl, roof planes fitted to the AHN5 lidar survey of 2023) for those buildings, which gives the roof
heights above the ground used here; the Dutch Wikipedia article (architects, dates, the square belvedere on the Ovale
Zaal's roof built instead of an observatory). Wikimedia Commons photographs: "Luchtopname Teylersmuseum in 1995.jpg"
(aerial: the ribbed dome behind the Spaarne front, the long flat-topped fossil galleries with a glazed band along
their roof, the Ovale Zaal's broad slate roof with dormers and the white belvedere, the two glazed pitched roofs of
the painting galleries running towards the tall 1951 block, the garden before the 1996 extension), "Spaarne 14-26,
westzijde ... Inventarisnummer NL-HlmNHA 10705.JPG" (the front: two storeys of three bays, a pediment over the arched
central window, balustrades, the sculpture group on a central attic).

Heights from 3D BAG (measured, rounded): front block roof 13.9 m, its attic over the centre bay 16.2 m and the
balustraded front 15.4 m; the rotunda's dome 17.0 m; fossil galleries 16.9 m on the flat top of a roof sloping from
13.1 m; Ovale Zaal roof top 18.7 m from eaves about 11 m, belvedere 21.9 m, the rooms round it 9.4 to 11.1 m; painting
galleries 13.4 and 13.7 m at the ridge, eaves about 7 m; 1996 extension 6.9 m with its block on the Nauwe
Appelaarsteeg 9.3 m; 1951 building 18.6 m (stair tower 20.5 m, lower north end 14.2 m); Fundatiehuis 17.6 m at the
ridge, its wings 10.8 to 13.8 m; Spaarne 18 13.1 m. Estimated: the sculpture group (not caught by the lidar), about
4 m on the attic, from the photograph; outbuilding 265313191 4.7 m (no 3D BAG entry; its neighbour is 4.0 m).
No dimension of the museum is published; plans are the mapped ones.

`along` runs north-west (bearing 314) down the fossil galleries from their south-east end (52.380459, 4.6402182);
`out` runs square to it, to the north-east. The galleries lie between out -6.2 and 6.2 from along 0 to 33.5; the
front block is at along -21 to 0, its facade on the Spaarne a slanting line; the Ovale Zaal is centred near along 46,
out 0.5; the painting galleries run out from 8 to 40.5 at along 46.5 to 57; the Fundatiehuis is at out -48 to -23.6.
A second frame, bearing 70.6 from the facade's south-west corner (52.3803014, 4.6402182), runs along the Spaarne
front (20.8 m), with `out` towards the river.
"""

# OpenStreetMap way 265312958
MAIN = [
    [4.6395453, 52.3805611], [4.6395517, 52.380565], [4.6395553, 52.3805653], [4.6395647, 52.3805627],
    [4.6396478, 52.3806165], [4.6395943, 52.3806507], [4.6394952, 52.3805942], [4.6394882, 52.3805985],
    [4.6395012, 52.3806084], [4.6395849, 52.3806567], [4.6396454, 52.3806904], [4.6396028, 52.3807164],
    [4.6396041, 52.3807171], [4.6395468, 52.3807524], [4.6395753, 52.3807675], [4.6395566, 52.3807803],
    [4.6396753, 52.3808529], [4.6398379, 52.380956], [4.64003, 52.381076], [4.6401404, 52.3810099],
    [4.6400368, 52.3809455], [4.6400723, 52.3809243], [4.6399358, 52.3808408], [4.6400309, 52.380785],
    [4.6399136, 52.3807147], [4.639951, 52.3806924], [4.6400791, 52.3806176], [4.6401092, 52.3806025],
    [4.6401124, 52.3806007], [4.6401102, 52.3805993], [4.6402823, 52.3804993], [4.64027, 52.3804914],
    [4.6403367, 52.3804526], [4.6403602, 52.3804678], [4.6403861, 52.3804532], [4.6404381, 52.380417],
    [4.6405061, 52.3803637], [4.6405024, 52.3803628], [4.6405005, 52.3803649], [4.6404734, 52.3803583],
    [4.6404753, 52.3803554], [4.6404621, 52.3803527], [4.6404638, 52.3803498], [4.6404493, 52.3803472],
    [4.6404484, 52.3803487], [4.6404177, 52.3803432], [4.640419, 52.3803406], [4.6404126, 52.3803393],
    [4.6404173, 52.3803311], [4.6403949, 52.3803261], [4.6403935, 52.3803282], [4.6403671, 52.380322],
    [4.6403407, 52.3803159], [4.6403418, 52.3803143], [4.6403177, 52.3803089], [4.6403121, 52.380316],
    [4.6403091, 52.3803151], [4.6403078, 52.3803166], [4.6403016, 52.3803149], [4.6403005, 52.3803163],
    [4.6402823, 52.3803116], [4.6402836, 52.3803101], [4.6402771, 52.3803084], [4.6402779, 52.3803075],
    [4.6402655, 52.3803041], [4.6402632, 52.3803068], [4.6402516, 52.3803037], [4.6402492, 52.3803066],
    [4.6402436, 52.3803052], [4.6402423, 52.3803065], [4.6402259, 52.3803023], [4.6402179, 52.3803018],
    [4.6401937, 52.3803221], [4.6402181, 52.380328], [4.6401836, 52.3803799], [4.6401946, 52.3803824],
    [4.6402244, 52.3803892], [4.6401639, 52.3804256], [4.6401535, 52.3804189], [4.6399825, 52.3805199],
    [4.6399803, 52.3805189], [4.6399473, 52.3805378], [4.6399496, 52.3805394], [4.6398067, 52.3806244],
    [4.6397844, 52.3806096], [4.6398158, 52.3805907], [4.6397369, 52.3805415], [4.6397052, 52.3805605],
    [4.6396235, 52.3805084], [4.6396219, 52.3805094], [4.6395947, 52.3804912], [4.6395537, 52.3805173],
    [4.6395512, 52.3805192], [4.6395797, 52.3805366], [4.639576, 52.380539], [4.6395795, 52.3805413],
    [4.6395453, 52.3805611],
]

# OpenStreetMap way 265313125
EXTENSION = [
    [4.6401092, 52.3806025], [4.6400791, 52.3806176], [4.6400812, 52.380619], [4.6400844, 52.3806172],
    [4.6401336, 52.3806489], [4.6400032, 52.380726], [4.639951, 52.3806924], [4.6399136, 52.3807147],
    [4.6400309, 52.380785], [4.6399358, 52.3808408], [4.6400723, 52.3809243], [4.6400368, 52.3809455],
    [4.6401404, 52.3810099], [4.64003, 52.381076], [4.6399909, 52.381099], [4.6400761, 52.3811531],
    [4.6401587, 52.3811044], [4.6401768, 52.381118], [4.6401981, 52.3811074], [4.6401786, 52.3810927],
    [4.6403356, 52.3809996], [4.6400792, 52.3808373], [4.640431, 52.3806292], [4.6403487, 52.380578],
    [4.6403386, 52.3805863], [4.6402907, 52.3805556], [4.6401587, 52.3806338], [4.6401092, 52.3806025],
]

# OpenStreetMap way 265313117
DEPOT_RING = [
    [4.6400573, 52.3811777], [4.6400547, 52.381179], [4.6403453, 52.3813983], [4.640348, 52.3813983],
    [4.640381, 52.3814188], [4.6403798, 52.3814217], [4.6405355, 52.3814529], [4.6406255, 52.3812745],
    [4.6405019, 52.3812502], [4.6404761, 52.3812452], [4.6404295, 52.3812104], [4.6404097, 52.3812121],
    [4.6403755, 52.3812283], [4.6402127, 52.3811059], [4.6402096, 52.3811075], [4.6402051, 52.3811039],
    [4.6401981, 52.3811074], [4.6401768, 52.381118], [4.6400573, 52.3811777],
]

# OpenStreetMap way 265313088
FUNDATIEHUIS = [
    [4.6392477, 52.3804304], [4.6393774, 52.3805073], [4.6394155, 52.3804818], [4.639462, 52.3805105],
    [4.6394221, 52.3805357], [4.6394565, 52.3805581], [4.6395006, 52.3805869], [4.6395453, 52.3805611],
    [4.6395795, 52.3805413], [4.639576, 52.380539], [4.6395797, 52.3805366], [4.6395512, 52.3805192],
    [4.6395072, 52.3804923], [4.6395548, 52.3804672], [4.6393904, 52.3803503], [4.6393303, 52.3803843],
    [4.6392477, 52.3804304],
]

# OpenStreetMap way 265313111
SHOP = [
    [4.6400662, 52.380419], [4.6400696, 52.3804206], [4.6401293, 52.3803723], [4.6401276, 52.3803715],
    [4.64019, 52.3803212], [4.6401937, 52.3803221], [4.6402179, 52.3803018], [4.6402259, 52.3803023],
    [4.6402203, 52.3803003], [4.6402214, 52.380299], [4.6401285, 52.3802754], [4.640074, 52.3803196],
    [4.6400502, 52.3803388], [4.6400096, 52.3803718], [4.6399936, 52.3803847], [4.6400001, 52.3803878],
    [4.6400662, 52.380419],
]

# OpenStreetMap way 265313293
SLIP = [
    [4.6401293, 52.3803723], [4.6401737, 52.3803941], [4.6401946, 52.3803824], [4.6401836, 52.3803799],
    [4.6402181, 52.380328], [4.6401937, 52.3803221], [4.64019, 52.3803212], [4.6401276, 52.3803715],
    [4.6401293, 52.3803723],
]

# OpenStreetMap way 265313191
SHED_A = [
    [4.6399694, 52.3804127], [4.6399902, 52.3804232], [4.6400319, 52.380445], [4.6400662, 52.380419],
    [4.6400001, 52.3803878], [4.6399694, 52.3804127],
]

# OpenStreetMap way 265313151
SHED_B = [
    [4.6399739, 52.3804195], [4.6399099, 52.3804791], [4.6399564, 52.3805074], [4.6400319, 52.380445],
    [4.6399739, 52.3804195],
]


FRONT = [(0, 6.2), (0, 5.0), (-6.3, 5.1), (-6.3, 7.4), (-8.7, 7.5), (-14.0, 7.0), (-21.4, 6.0), (-12.5, -12.2),
         (-12.1, -12.6), (-9.4, -12.1), (-10.1, -10.5), (-4.4, -8.0), (-4.8, -7.3), (-5.7, -5.3), (0.1, -5.2),
         (0.1, -6.3)]
ROOMS = [(32.9, -6.2), (46.0, -6.2), (46.0, -8.5), (55.5, -8.2), (55.3, -5.6), (57.2, -5.5), (57.0, 8.0), (32.9, 8.0)]
OVAL = [(41.0, -4.5), (51.0, -4.5), (54.5, -1.0), (54.5, 2.0), (51.0, 5.5), (41.0, 5.5), (37.5, 2.0), (37.5, -1.0)]
PASSAGE = [(29.9, -8.5), (32.8, -8.4), (32.9, -6.2), (37.5, -6.2), (37.5, -14.2), (40.1, -14.2), (40.0, -22.5),
           (40.8, -23.6), (32.9, -23.6), (32.9, -16.1), (29.9, -16.1)]
COURT = [(40.1, -14.2), (46.2, -14.1), (46.5, -23.3), (40.8, -23.6), (40.0, -22.5)]
LINK = [(34.5, 8.0), (46.5, 8.0), (46.5, 30.4), (43.1, 30.4), (43.3, 17.2), (34.4, 17.3)]
DEPOT = [(50.4, 51.2), (63.5, 50.0), (66.4, 81.2), (66.3, 84.5), (58.5, 84.0), (56.5, 78.0), (52.4, 77.6), (51.8, 69.0)]
DEPOT_LOW = [(47.3, 76.7), (52.4, 77.6), (56.5, 78.0), (58.5, 84.0), (66.3, 84.5), (61.3, 94.6), (43.1, 84.5)]
STAIR = [(47.8, 70.1), (48.9, 69.3), (51.8, 69.0), (52.4, 77.6), (47.3, 76.7), (48.2, 75.1)]
TEYLER_REAR = [(37.3, -31.0), (40.9, -31.0), (40.9, -31.6), (44.8, -31.4), (44.9, -28.0), (45.0, -23.6), (37.6, -23.6),
               (37.3, -26.7)]


def draw(h):
    s = h.site(314, 52.380459, 4.6402182)
    f = h.site(70.6, 52.3803014, 4.6402182)
    part = h.part
    p = []
    # The Spaarne wing (1878-85): the entrance building, flat behind its balustraded front, an attic over the centre
    # bay carrying the sculpture group, and the ribbed dome over the rotunda.
    p.append(part(s.ring(FRONT), 0, 13.9))
    p.append(part(f.box(0, 20.8, -3.0, 0), 0, 15.4))
    p.append(part(f.box(7.6, 13.2, -3.5, 0), 0, 16.2))
    p.append(part(f.box(9.2, 11.6, -2.6, -0.9), 16.2, 20.0, 2.0, 'pyramidal'))
    p.append(part(s.circle(-10.0, -0.1, 3.8), 13.9, 17.0, 3.0, 'dome'))
    # The fossil galleries: walls to 13.1 m, a glazed band sloping in to a flat top.
    p.append(part(s.box(0, 33.5, -6.2, 6.2), 0, 16.9, 3.8, 'mansard'))
    # The Ovale Zaal (1779-84): the rooms round it, its broad hipped roof and the square belvedere on top.
    p.append(part(s.ring(ROOMS), 0, 10.6))
    p.append(part(s.ring(OVAL), 0, 18.7, 7.7, 'hipped'))
    p.append(part(s.box(44.3, 46.8, -0.8, 1.7), 17.5, 21.9))
    # The passage and rooms between the Ovale Zaal and Teyler's house.
    p.append(part(s.ring(PASSAGE), 0, 11.1))
    p.append(part(s.ring(COURT), 0, 9.7))
    p.append(part(s.ring([(32.9, -23.6), (37.6, -23.6), (37.3, -26.7), (33.0, -26.9)]), 0, 3.5))
    # The corridor towards the painting galleries, and the two top-lit painting galleries (1838, 1893).
    p.append(part(s.ring(LINK), 0, 7.2))
    p.append(part(s.box(46.5, 57.0, 8.0, 24.0), 0, 13.4, 6.8, 'gabled'))
    p.append(part(s.box(46.5, 57.0, 24.0, 40.5), 0, 13.7, 6.3, 'gabled'))
    # Henket's extension of 1996 in the garden, with its higher block on the Nauwe Appelaarsteeg.
    p.append(part([[lon, lat] for lon, lat in EXTENSION], 0, 6.9))
    p.append(part(s.box(46.4, 60.6, 40.5, 48.9), 0, 9.3))
    # The 1951 Zegelwaarden building on the Bakenessergracht (depot and offices since 1993).
    p.append(part(s.ring(DEPOT), 0, 18.6, 2.4, 'hipped'))
    p.append(part(s.ring(DEPOT_LOW), 0, 14.2))
    p.append(part(s.ring(STAIR), 0, 20.5))
    # Teylers Fundatiehuis on the Damstraat: the house, its side wing and its back wings.
    p.append(part(s.ring([(37.4, -47.9), (45.2, -48.1), (44.8, -35.8), (37.4, -35.8)]), 0, 17.6, 4.3, 'hipped'))
    p.append(part(s.ring([(32.1, -47.8), (37.4, -47.9), (37.4, -30.8), (33.1, -30.7)]), 0, 10.8, 4.0, 'gabled'))
    p.append(part(s.box(37.3, 40.9, -35.8, -31.0), 0, 13.5, 3.0, 'gabled'))
    p.append(part(s.ring(TEYLER_REAR), 0, 13.8, 6.0, 'hipped'))
    # The shop at Spaarne 18, a gabled house, and the small buildings beside and behind it.
    p.append(part(SHOP, 0, 13.1, 5.2, 'gabled'))
    p.append(part(SLIP, 0, 11.5))
    p.append(part(SHED_A, 0, 4.7))
    p.append(part(SHED_B, 0, 4.0))
    return {
        'o': [MAIN, EXTENSION, DEPOT_RING, FUNDATIEHUIS, SHOP, SLIP, SHED_A, SHED_B],
        'p': p,
        'v': 340,   # looking north-north-west, at the Spaarne front
        'g': [
            '.....#.....',
            '....###....',
            '#..#####..#',
            '###########',
            '#..#...#..#',
            '#.##.#.##.#',
            '#..#.#.#..#',
            '###########',
            '#.#..#..#.#',
            '#.#.###.#.#',
            '###########',
        ],
    }
