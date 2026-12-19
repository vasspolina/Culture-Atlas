"""Theater Basel, Theaterstrasse 7 / Elisabethenstrasse 16 (Schwarz & Gutmann with Frank Gloor, 1968 to 1975; hanging
concrete roof engineered by Heinz Hossdorf; renovated 2014 to 2023).

Sources: the canton's project sheet for the second renovation (Staedtebau & Architektur Basel-Stadt, "Theater Basel,
2. Sanierungsetappe"), with its elevations to Theaterstrasse and to Theaterplatz and its plan of level 07; four
photographs on Wikimedia Commons (from Theaterplatz across the Tinguely fountain, "Stadttheater Basel 2006 831.jpg" and
"TheaterBasel 20230104-1.jpg"; down Theaterstrasse, "Basel Theater 02.jpg"; from Steinenberg, "Basel Theater 01.jpg").
Published: the roof runs over 60 m from the foyer over the auditorium up to the stage tower and is 12 cm thick; the
building has 13 storeys, two below ground; ground area 5,482 m2, which is OpenStreetMap's two ways together (the main
block and the low wing on Pyramidenplatz, 4,628 + 832 m2), so both outlines are kept as they are mapped. Estimated
(scaled from the elevations, taken at 16 px/m, which fits both the storeys of the office block and its length): the
pointed corner of the front wall 23.7 m, the roof's lowest sag about 15 m some 25 m behind it, the stage tower 34.5 m,
the office block on Theaterstrasse 31.5 m with a set-back top floor, the low parts round the east and south 11 to
13.5 m. The heights are taken from the Theaterstrasse pavement; the ground rises to the east (Kleine Buehne, Pyramidenplatz).
The low entrance hall under the raised Theaterplatz, north of the front wall, is not drawn (OpenStreetMap does not map it
and its extent under the square is unknown).
`along` runs north up Theaterstrasse (bearing 6), from the stage tower to the front wall on Theaterplatz; `out` runs
east, away from Theaterstrasse, whose facade is at out = -19 to -22. The front wall is the north face, from along 55
(the pointed corner on Theaterstrasse) to along 50.8 at out = 11.3; the stage tower stands from along -11 to -30.
"""

MAIN = [[7.5899306, 47.5529484], [7.5899239, 47.5529631], [7.5899426, 47.5530183], [7.5899381, 47.5530293],
        [7.5899561, 47.553082], [7.5899523, 47.5530944], [7.5899704, 47.5531472], [7.5899432, 47.5532513],
        [7.5900437, 47.5532354], [7.5901448, 47.5532193], [7.5903705, 47.5531836], [7.590349, 47.5531208],
        [7.5905352, 47.5530911], [7.5905584, 47.5530874], [7.5905151, 47.553028], [7.5906512, 47.5530065],
        [7.5906291, 47.5529853], [7.5906114, 47.5529329], [7.5905994, 47.5529223], [7.590581, 47.5528685],
        [7.5905696, 47.5528597], [7.5905506, 47.5528041], [7.5905082, 47.5527746], [7.5905026, 47.5527783],
        [7.5905103, 47.5527837], [7.5904382, 47.5527953], [7.5904071, 47.552704], [7.5903846, 47.5526881],
        [7.5905699, 47.5526582], [7.5905625, 47.5526375], [7.5905583, 47.5526382], [7.5905301, 47.5525589],
        [7.5905048, 47.5524864], [7.5906133, 47.5524693], [7.5905813, 47.5523736], [7.5905513, 47.552378],
        [7.5905187, 47.552284], [7.5904554, 47.5522941], [7.5904465, 47.5522691], [7.5901708, 47.5523127],
        [7.590187, 47.5523602], [7.5899831, 47.5523923], [7.589988, 47.5524081], [7.5898113, 47.5524362],
        [7.5898198, 47.5524617], [7.5898105, 47.5524631], [7.589815, 47.5524838], [7.5898612, 47.5526934],
        [7.589903, 47.5528209], [7.5898953, 47.552822], [7.5899169, 47.5528848], [7.5899092, 47.5528862],
        [7.5899306, 47.5529484]]
# The low wing on Pyramidenplatz, south-east (workshops over the underground paint hall).
WING = [[7.5908059, 47.5521625], [7.5907099, 47.5521775], [7.5907118, 47.552183], [7.5906188, 47.5521976],
        [7.5906207, 47.5522029], [7.5905272, 47.5522175], [7.5905289, 47.5522227], [7.5904357, 47.5522377],
        [7.5904465, 47.5522691], [7.5904554, 47.5522941], [7.5905187, 47.552284], [7.5905513, 47.552378],
        [7.5905813, 47.5523736], [7.5906133, 47.5524693], [7.5905048, 47.5524864], [7.5905301, 47.5525589],
        [7.5907323, 47.5525269], [7.5907387, 47.5525454], [7.5908384, 47.5525297], [7.5907809, 47.5523621],
        [7.5907683, 47.5523256], [7.5908571, 47.5523118], [7.5908059, 47.5521625]]


def draw(h):
    s = h.site(6, 47.55274, 7.59015)
    part = h.part
    p = []
    # The Theaterstrasse facade, out by along, as OpenStreetMap maps it.
    west_pts = [(-36.3, -21.8), (-31.0, -22.0), (-7.4, -21.0), (7.0, -19.4), (21.3, -18.8), (43.7, -18.2), (55.0, -21.4)]

    def west(a):
        for (a0, o0), (a1, o1) in zip(west_pts, west_pts[1:]):
            if a0 <= a <= a1:
                return o0 + (o1 - o0) * (a - a0) / (a1 - a0)
        return west_pts[0][1] if a < west_pts[0][0] else west_pts[-1][1]

    # The low parts all round: the main outline to 11 m, the wing on Pyramidenplatz the same, the south end to 13.5 m.
    p.append([[MAIN], 0, 11.0, 0, '', None, 0])
    p.append([[WING], 0, 11.0, 0, '', None, 0])
    p.append(part(s.box(-41.8, -36.0, -8.2, 30.0), 0, 13.5))
    p.append(part(s.box(-47.1, -41.8, 6.5, 28.0), 0, 13.5))
    # The front wall on Theaterplatz: a thin slab whose top curves up from the east to the pointed corner on Theaterstrasse.
    wa, wo, ea, eo = 55.0, -21.4, 50.8, 11.3
    n = 7
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        a0, o0 = wa + (ea - wa) * t0, wo + (eo - wo) * t0
        a1, o1 = wa + (ea - wa) * t1, wo + (eo - wo) * t1
        tm = (t0 + t1) / 2 if i else 0.0
        top = 19.4 + 4.3 * (1 - tm) ** 2.5
        p.append(part(s.ring([(a0, o0), (a1, o1), (a1 - 1.4, o1), (a0 - 1.4, o0)]), 0, round(top, 1)))
    # The hanging roof, in bands from the front wall back to the stage tower: it sags to about 15 m over the foyer and
    # the back of the stalls and sweeps up to the tower, narrowing as it rises.
    bands = [  # (along from, along to, east edge, height)
        (45.0, 38.0, 22.0, 16.8), (38.0, 31.0, 25.0, 15.6), (31.0, 24.0, 27.0, 15.0), (24.0, 17.0, 27.0, 15.4),
        (17.0, 11.0, 26.0, 16.3), (11.0, 6.0, 24.0, 18.0), (6.0, 2.0, 21.5, 21.0), (2.0, -2.0, 21.0, 24.5),
        (-2.0, -5.5, 20.5, 28.0), (-5.5, -8.5, 20.5, 31.5), (-8.5, -11.0, 20.5, 33.5)]
    # The first band, just behind the front wall, follows the wall's slant.
    p.append(part(s.ring([(wa - 1.4, wo + 0.3), (ea - 1.4, eo), (45.0, eo), (45.0, west(45.0))]), 0, 19.0))
    # East of the tower's line (out = 20.5) the roof's edge hangs lower, over the Kleine Buehne side.
    for a0, a1, east, top in bands:
        mid = min(east, 20.5)
        p.append(part(s.ring([(a0, west(a0)), (a0, mid), (a1, mid), (a1, west(a1))]), 0, top))
        if east > mid + 1:
            p.append(part(s.ring([(a0, mid), (a0, east), (a1, east), (a1, mid)]), 0, round(11.0 + (top - 11.0) * 0.55, 1)))
    # The stage tower, and the office block in front of it on Theaterstrasse with its set-back top floor and plant room.
    p.append(part(s.box(-30.0, -11.0, -6.0, 20.5), 0, 34.5))
    p.append(part(s.ring([(-11.0, west(-11.0)), (-11.0, -6.0), (-36.3, -6.0), (-36.3, west(-36.3))]), 0, 31.5))
    p.append(part(s.box(-36.0, -11.5, -19.5, -6.0), 31.5, 33.7))
    p.append(part(s.box(-32.5, -28.0, -16.0, -10.0), 33.7, 37.0))
    o = [MAIN, WING]
    # Its mark: the view from Theaterplatz, the tent of the roof rising behind the front wall and its pointed corner.
    mark = ['..####....#',
            '.######...#',
            '########.##',
            '###########',
            '###########',
            '###########',
            '#.#.#.#####',
            '###########']
    # Seen from the Tinguely fountain on Theaterplatz, looking south-south-west at the front wall.
    return {'o': o, 'p': p, 'v': 200, 'g': mark}
