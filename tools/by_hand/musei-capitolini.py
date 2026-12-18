"""Musei Capitolini, Rome: the palaces around Michelangelo's Piazza del Campidoglio (designed 1536 to 1546).

Palazzo dei Conservatori (Rossellino, 1453; recast by Michelangelo from 1563 and finished by Giacomo Della Porta),
Palazzo Nuovo (to Michelangelo's design, finished 1654) and, at the head of the piazza, Palazzo Senatorio (facade by
Michelangelo and Della Porta, 1573 to 1598; bell tower by Martino Longhi the Elder, 1578 to 1582), whose Tabularium is
part of the museum's route. Behind the Conservatori stand Palazzo Clementino and Palazzo Caffarelli, and in the
Giardino Romano the glass-roofed Esedra di Marco Aurelio (Carlo Aymonino, 2005), where the original bronze stands.

OpenStreetMap's museum relation (Musei Capitolini, Q333906) covers these three blocks, but stands the Conservatori
complex as flat 8 m slabs and gives the Senatorio no tower. Here the footprints are OpenStreetMap's own (the complex,
its named parts, Palazzo Nuovo and the Senatorio's outline, all fetched 18 Dec 2026), and the heights come from
photographs (Wikimedia Commons: the Senatorio straight on from the piazza, twice; Palazzo Nuovo from the piazza) and an
aerial view, scaled from the Senatorio's 60.5 m mapped facade. All heights are estimates measured from the piazza:
the Senatorio's cornice about 23 m and balustrade 24.5 m, its end pavilions a metre higher; its tower 41 m to the
parapet and about 44.5 m to the statue of Minerva (OpenStreetMap gives the tower 45 m); the Conservatori and Palazzo
Nuovo 19.5 m to the top of the balustrade; the Esedra about 14 m to the crown of its glass roof. The hill falls away
behind, so from the Forum the Senatorio stands taller over the Tabularium than drawn here. The Senatorio's double
staircase is drawn in steps. For the Senatorio, `along` runs north-north-east along its facade from the south corner,
and `out` runs from the facade into the building, away from the piazza.
"""

COMPLEX = [[12.482013,41.892543],[12.481681,41.892422],[12.481707,41.892355],[12.481606,41.892334],[12.481557,41.892324],[12.481536,41.892391],[12.481523,41.89239],[12.481487,41.892496],[12.481503,41.8925],[12.481481,41.892543],[12.481467,41.89257],[12.481808,41.892697],[12.481972,41.892759],[12.48199,41.892765],[12.481972,41.892808],[12.481993,41.892839],[12.48205,41.892878],[12.482182,41.892957],[12.482288,41.89306],[12.482508,41.893277],[12.483019,41.892962],[12.482968,41.892916],[12.482721,41.892705],[12.48264,41.892635],[12.482603,41.8926],[12.482534,41.892535],[12.482339,41.892393],[12.482336,41.89239],[12.482274,41.892333],[12.482225,41.892288],[12.481966,41.89205],[12.481874,41.892112],[12.481905,41.892139],[12.48205,41.892268],[12.482079,41.89225],[12.482156,41.892322],[12.482025,41.892524],[12.482013,41.892543]]
NUOVO = [[12.483394,41.893405],[12.483118,41.893497],[12.482892,41.893576],[12.48281,41.893605],[12.482894,41.893726],[12.483075,41.893668],[12.483271,41.893601],[12.483321,41.893682],[12.483325,41.893697],[12.483402,41.893673],[12.483526,41.893633],[12.483466,41.893529],[12.483394,41.893405]]
CONSERVATORI = [[12.482313,41.892848],[12.482367,41.892812],[12.482497,41.892728],[12.48264,41.892635],[12.482721,41.892705],[12.482968,41.892916],[12.483019,41.892962],[12.482508,41.893277],[12.482288,41.89306],[12.48244,41.892957],[12.482532,41.893036],[12.482701,41.892926],[12.482534,41.892784],[12.482365,41.892893],[12.482313,41.892848]]
CLEMENTINO = [[12.482365,41.892893],[12.482313,41.892848],[12.482259,41.892866],[12.482182,41.892957],[12.482288,41.89306],[12.48244,41.892957],[12.482365,41.892893]]
CAFFARELLI = [[12.481503,41.8925],[12.481481,41.892543],[12.481467,41.89257],[12.481808,41.892697],[12.481876,41.892722],[12.48199,41.892765],[12.482259,41.892866],[12.482313,41.892848],[12.482161,41.892781],[12.482045,41.892699],[12.482116,41.892591],[12.482121,41.892584],[12.482013,41.892543],[12.481681,41.892422],[12.481707,41.892355],[12.481606,41.892334],[12.481557,41.892324],[12.481536,41.892391],[12.481523,41.89239],[12.481487,41.892496],[12.481503,41.8925]]
ESEDRA = [[12.482221,41.89249],[12.482195,41.892471],[12.482121,41.892584],[12.482116,41.892591],[12.482045,41.892699],[12.482161,41.892781],[12.482313,41.892848],[12.482367,41.892812],[12.482497,41.892728],[12.482221,41.89249]]
ESEDRA_ROOF = [[12.482145,41.892778],[12.482158,41.892788],[12.482174,41.892799],[12.482191,41.892807],[12.48221,41.892815],[12.482233,41.892821],[12.482253,41.892826],[12.482279,41.892828],[12.482303,41.892827],[12.482325,41.892824],[12.482343,41.892818],[12.482362,41.892811],[12.482376,41.892803],[12.482389,41.892792],[12.482398,41.892782],[12.482404,41.89277],[12.482408,41.892758],[12.482409,41.892746],[12.482408,41.892733],[12.482403,41.892719],[12.482396,41.892706],[12.482387,41.892694],[12.482378,41.892684],[12.482365,41.892673],[12.482352,41.892665],[12.482339,41.892657],[12.482322,41.89265],[12.482302,41.892643],[12.482281,41.892637],[12.482261,41.892634],[12.48224,41.892633],[12.482231,41.892643],[12.482222,41.892658],[12.482212,41.892675],[12.482204,41.892687],[12.482196,41.8927],[12.482188,41.892712],[12.48218,41.892723],[12.482172,41.892736],[12.482165,41.892748],[12.482157,41.89276],[12.48215,41.892772],[12.482145,41.892778]]
WEST = [[12.482182,41.892957],[12.48205,41.892878],[12.481993,41.892839],[12.481972,41.892808],[12.48199,41.892765],[12.482206,41.892846],[12.482259,41.892866],[12.482182,41.892957]]
EAST = [[12.482339,41.892393],[12.482221,41.89249],[12.482497,41.892728],[12.48264,41.892635],[12.482603,41.8926],[12.482534,41.892535],[12.482339,41.892393]]
TERRACE = [[12.482195,41.892471],[12.482221,41.89249],[12.482339,41.892393],[12.482336,41.89239],[12.482274,41.892333],[12.482225,41.892288],[12.481966,41.89205],[12.481874,41.892112],[12.481905,41.892139],[12.48205,41.892268],[12.482079,41.89225],[12.482156,41.892322],[12.482025,41.892524],[12.482013,41.892543],[12.481681,41.892422],[12.481707,41.892355],[12.481606,41.892334],[12.481557,41.892324],[12.481536,41.892391],[12.481523,41.89239],[12.481487,41.892496],[12.481503,41.8925],[12.481481,41.892543],[12.481467,41.89257],[12.481808,41.892697],[12.481876,41.892589],[12.481889,41.892594],[12.481931,41.892527],[12.482023,41.892564],[12.482029,41.892555],[12.482116,41.892591],[12.482121,41.892584],[12.482195,41.892471]]
NICCOLO = [[12.483961,41.893139],[12.48403,41.893105],[12.484053,41.893094],[12.483985,41.893018],[12.483972,41.893025],[12.483894,41.893063],[12.483961,41.893139]]
BONIFACIO = [[12.483271,41.892752],[12.483306,41.892778],[12.483351,41.892745],[12.483335,41.892733],[12.483317,41.892719],[12.483271,41.892752]]
PATARINA = [[12.483548,41.892955],[12.483472,41.892992],[12.483503,41.893027],[12.483534,41.893063],[12.48361,41.893026],[12.483548,41.892955]]
SENATORIO = [[12.483613,41.892606],[12.483572,41.892558],[12.483335,41.892733],[12.483317,41.892719],[12.483271,41.892752],[12.483255,41.892763],[12.48322,41.892789],[12.483135,41.892858],[12.483226,41.892947],[12.483246,41.892936],[12.48329,41.892983],[12.483355,41.893056],[12.483381,41.893085],[12.483407,41.893114],[12.483469,41.893182],[12.483518,41.893237],[12.483487,41.893253],[12.48351,41.893281],[12.483541,41.89331],[12.483961,41.893139],[12.48403,41.893105],[12.484053,41.893094],[12.483985,41.893018],[12.483972,41.893025],[12.483859,41.892893],[12.483855,41.892888],[12.483808,41.892832],[12.483765,41.892784],[12.483748,41.892764],[12.483703,41.892711],[12.483699,41.892707],[12.483613,41.892606]]


def draw(h):
    part = h.part
    p = []
    # Behind the Conservatori, on the brow of the hill: the Caffarelli wing and terrace, the wings either side of the
    # Esedra, Palazzo Caffarelli and Palazzo Clementino.
    p.append(part(TERRACE, 0, 11.0))
    p.append(part(EAST, 0, 17.0))
    p.append(part(WEST, 0, 18.0))
    p.append(part(CAFFARELLI, 0, 21.0))
    p.append(part(CLEMENTINO, 0, 20.0))
    # The Esedra di Marco Aurelio: the hall, and its glass roof over the half-ellipse at the palace's back.
    p.append(part(ESEDRA, 0, 10.0))
    p.append(part(ESEDRA_ROOF, 10.0, 14.0, 4.0, 'dome'))
    # Palazzo dei Conservatori round its courtyard, and its twin across the piazza, Palazzo Nuovo.
    p.append(part(CONSERVATORI, 0, 19.5))
    p.append(part(NUOVO, 0, 19.5))
    # Palazzo Senatorio at the head of the piazza: the block to the balustrade, the end pavilions a little higher,
    # the medieval corner towers on the Forum side.
    s = h.site(33.8, 41.892858, 12.483135)
    p.append(part(SENATORIO, 0, 24.5))
    p.append(part(s.box(0, 12, -0.5, 14), 0, 25.8))
    p.append(part(s.box(48.5, 60.5, 2.0, 14), 0, 25.8))
    p.append(part(NICCOLO, 0, 26.5))
    p.append(part(BONIFACIO, 0, 26.5))
    # The bell tower in the middle: the shaft to its parapet, and the statue of Minerva-Roma on top.
    p.append(part(PATARINA, 0, 41.0))
    p.append(part(s.box(32.0, 33.6, 17.8, 19.4), 41.0, 44.5, 3.5, 'pyramidal'))
    # The double staircase: the landing in the middle, and the two flights falling away to either side in steps.
    p.append(part(s.box(26.0, 34.5, -5.5, 1.5), 0, 5.5))
    for i, top in enumerate((4.4, 3.3, 2.2, 1.1)):
        w = 5.0
        p.append(part(s.box(26.0 - w * (i + 1), 26.0 - w * i, -4.0, 1.5), 0, top))
        p.append(part(s.box(34.5 + w * i, 34.5 + w * (i + 1), -4.0, 2.5), 0, top))
    # Its mark: the Senatorio's facade with the tower and the double staircase.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#...###...#',
            '#.###.###.#',
            '###########']
    # From the top of the Cordonata, looking south-east up the piazza to the Senatorio between its two palaces.
    return {'o': [COMPLEX, NUOVO, SENATORIO], 'p': p, 'v': 124, 'g': mark}
