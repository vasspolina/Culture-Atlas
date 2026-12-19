"""Autry Museum of the American West, 4700 Western Heritage Way, Griffith Park (Widom Wein Cohen, opened November 1988).

From the Wikimedia Commons views of the entrance front from the plaza ("Autry Exterior AH.jpg", "Autry National Center
2017.jpg", "Los Angeles, CA, Autry National Center of the American West, 2010 - panoramio.jpg"), the tower seen from
the south court ("Tower at the Autry National Center DSCN0098.JPG"), the north-west corner from the plaza ("Los Angeles,
CA, USA - panoramio (93).jpg"), Esri aerial imagery, and OpenStreetMap's outline (way 422130703), which the aerial view
matches. The museum is a flat-roofed stucco block about 78 by 129 m: a west front on the plaza with a Mission-style
curved gateway that leads into a court open to the south; a higher central hall running north; four square pavilions
under hipped tile roofs at the north; low wings round the court, a round brick drum at its west corner, and a square
bell tower with chamfered top and a small tile roof at its east corner.
Published: the 32.2 m height on the OpenStreetMap way (Los Angeles County building data; taken as the tower's top).
The drum's 5.3 m is OpenStreetMap's. Every other height is estimated from the photographs (lamp posts, people and
storey heights): the front about 13.5 m, the main galleries 12 m, the central hall 15 to 16 m, the pavilions' eaves
10 m under 5 m roofs, the court wings 7 m, the gateway 4.9 m with its curved crest at 6.8 m. Plan positions are from
the outline and the aerial view. `along` runs north from the pin, `out` runs east; the plaza front is at out = -36.1.
"""

OUTLINE = [(-118.281662, 34.1488221), (-118.2816012, 34.1488225), (-118.2816025, 34.1489643), (-118.2816604, 34.148964),
           (-118.281662, 34.1491505), (-118.2814337, 34.149152), (-118.2814327, 34.1490294), (-118.2813706, 34.1490298),
           (-118.2813708, 34.149046), (-118.2812633, 34.1490466), (-118.2812632, 34.1490325), (-118.2811977, 34.1490329),
           (-118.2811987, 34.1491485), (-118.2809729, 34.1491499), (-118.2809735, 34.1489641), (-118.2809977, 34.1489642),
           (-118.2809981, 34.1488211), (-118.2809734, 34.148821), (-118.2809734, 34.1488138), (-118.280974, 34.1486502),
           (-118.2809271, 34.1486501), (-118.2809274, 34.1485489), (-118.2809715, 34.148549), (-118.2809719, 34.1484364),
           (-118.2808413, 34.1484361), (-118.2808418, 34.148277), (-118.2809699, 34.1482773), (-118.2809706, 34.1480555),
           (-118.2811973, 34.148056), (-118.2812255, 34.1481605), (-118.2812487, 34.1481565), (-118.2812658, 34.148225),
           (-118.281191, 34.1482379), (-118.2811931, 34.1484749), (-118.2812546, 34.1484746), (-118.2812545, 34.1484627),
           (-118.2813749, 34.148462), (-118.281375, 34.148473), (-118.2814381, 34.1484726), (-118.2814361, 34.1482531),
           (-118.2814718, 34.1482529), (-118.2814716, 34.1482225), (-118.2814896, 34.1482224), (-118.281489, 34.1481524),
           (-118.2814738, 34.1481525), (-118.2814728, 34.1480453), (-118.2815098, 34.1480451), (-118.2815093, 34.147996),
           (-118.2815377, 34.1479958), (-118.2815381, 34.148044), (-118.2816937, 34.1480431), (-118.2816947, 34.1481525),
           (-118.2816457, 34.1481529), (-118.2816463, 34.1482222), (-118.2816603, 34.1482221), (-118.2816634, 34.1485729),
           (-118.2816098, 34.1485732), (-118.2816103, 34.1486336), (-118.2816603, 34.1486333), (-118.2816619, 34.1488141)]


def draw(h):
    s = h.site(0, 34.1486, -118.28127)
    part = h.part
    p = []
    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The north pavilions: four square blocks under hipped tile roofs, two on each side of the central hall.
    for a0, a1 in ((40.6, 61.3), (4.9, 23.8)):
        box(a0, a1, -36.1, -15.1 if a0 > 30 else -13.0, 0, 15.0, 5.0, 'hipped')
        box(a0, a1, 6.7 if a0 > 30 else 8.7, 27.4, 0, 15.0, 5.0, 'hipped')
    # The flat links between them, set back from the side walls as the outline is.
    box(23.8, 40.6, -30.6, -15.1, 0, 10.0)
    box(23.8, 40.6, 8.7, 25.1, 0, 10.0)
    # The central hall, its higher head at the north, and the low block in the north recess.
    box(4.9, 31.0, -15.1, 8.7, 0, 15.0)
    box(31.0, 41.4, -17.5, 8.7, 0, 16.0)
    box(41.4, 47.8, -15.0, 6.7, 0, 6.0)
    box(47.8, 49.7, -9.3, 0.6, 0, 6.0)
    # The main galleries: the block across the building north of the court, with its small east bay.
    box(-14.0, 4.9, -36.1, 27.4, 0, 12.0)
    box(-5.7, 5.6, 27.4, 31.6, 0, 8.0)
    # The plaza front: the west range beside the court, highest where the gateway stands, and the curved gateway.
    box(-42.1, -14.0, -36.1, -16.0, 0, 12.0)
    box(-42.1, -11.0, -36.1, -24.0, 12.0, 13.5)
    box(-32.2, -21.8, -37.3, -36.1, 0, 4.9)
    box(-29.0, -25.0, -37.3, -36.1, 4.9, 6.8, 1.9, 'round')
    # The east range beside the court and its service bay to the east.
    box(-36.0, -14.0, 7.0, 27.5, 0, 11.0)
    box(-36.0, -18.2, 27.5, 39.5, 0, 9.0)
    # The low wings at the south ends, either side of the court's open side.
    box(-60.6, -36.0, 7.0, 27.6, 0, 7.0)
    box(-62.0, -42.1, -39.0, -18.7, 0, 7.0)
    box(-67.2, -62.0, -24.7, -22.0, 0, 4.0)
    # In the court: the round brick drum at the west corner and the arcade across the south side.
    p.append(part(s.circle(-45.6, -14.8, 4.8, 24), 0, 5.3))
    p.append(part(s.circle(-45.6, -14.8, 4.2, 24), 5.3, 6.3, 1.0, 'dome'))
    box(-53.0, -51.0, -10.0, 1.0, 0, 4.0)
    # The bell tower at the east corner: a square shaft, its corners cut away at the belfry, a low tile roof, to 32.2 m.
    ta, to, w, c = -46.0, 4.8, 3.8, 1.2
    box(ta - w, ta + w, to - w, to + w, 0, 23.0)
    oct_ = [(ta - w + c, to - w), (ta + w - c, to - w), (ta + w, to - w + c), (ta + w, to + w - c),
            (ta + w - c, to + w), (ta - w + c, to + w), (ta - w, to + w - c), (ta - w, to - w + c)]
    p.append(part(s.ring(oct_), 23.0, 29.6))
    box(ta - w - 0.3, ta + w + 0.3, to - w - 0.3, to + w + 0.3, 29.6, 32.2, 2.6, 'pyramidal')
    o = [[round(x, 7), round(y, 7)] for x, y in OUTLINE]
    # Its mark: the plaza front with its curved gateway, and the bell tower standing up behind it on the right.
    mark = ['........#..',
            '.......###.',
            '.......#.#.',
            '.......###.',
            '###########',
            '###########',
            '####...####',
            '###.....###',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # Seen from the plaza, as in the photographs: the camera looks east at the west front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 90, 'g': mark}
