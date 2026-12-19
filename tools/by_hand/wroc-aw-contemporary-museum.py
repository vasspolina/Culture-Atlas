"""Wrocław Contemporary Museum, in the air-raid shelter on Plac Strzegomski (Richard Konwiarz, 1942; refurbished 2010-11,
roof pavilion and terrace added for the museum, opened 2 September 2011).

Sources: the Polish Wikipedia article on the shelter (a cylinder about 31 m across, 25 m high, six storeys); OpenStreetMap
(way 101213796 and its parts: the round body, a low block on the west side, the two porticoes, the glazed roof drum and
its rim); Esri aerial imagery, which shows the roof slab running square past the circle on the east side (a risalit
tangent to the drum) and the glass pavilion with its raised rim in the middle of a planted terrace; and two Wikimedia
Commons photographs ("Muzeum Współczesne Wrocław, pl. Strzegomski.jpg", from the south-east, and "... wejście.jpg",
the east entrance front head-on). The diameter (31 m, here 15.5 m radius from OpenStreetMap's circle) and the overall
25 m are published. Estimated from the photographs, scaled by the 15 m width of the east risalit: the main wall to
17.8 m, the cornice and parapet to 19.5 m, the glazed drum to 24 m with its rim to 25 m, the east portico 5.2 m. The
west block (13 m) and west portico (4.5 m) are OpenStreetMap's heights. `along` runs north along the east front
(bearing 8.5); `out` runs east, out of that front; the origin is the centre of the drum.
"""


def draw(h):
    s = h.site(8.5, 51.1132256, 17.0050336)
    part = h.part
    R = 15.5
    p = []
    # The drum: six storeys of wall, a projecting cornice and a plain parapet.
    p.append(part(s.circle(0, 0, R, 48), 0, 17.8))
    p.append(part(s.circle(0, 0, R + 0.4, 48), 17.8, 18.5))
    p.append(part(s.circle(0, 0, R, 48), 18.5, 19.5))
    # The east risalit: a flat front tangent to the drum, the museum's face to the square, with its own cornice and attic.
    p.append(part(s.box(-7.5, 7.5, 9.0, R + 0.1), 0, 17.8))
    p.append(part(s.box(-7.9, 7.9, 9.0, R + 0.5), 17.8, 18.5))
    p.append(part(s.box(-7.5, 7.5, 9.0, R + 0.1), 18.5, 19.5))
    # The east portico of square piers under a deep entablature, now glazed between the piers: the entrance.
    p.append(part(s.box(-7.3, 7.0, R, 18.6), 0, 4.4))
    p.append(part(s.box(-7.6, 7.3, R, 18.9), 4.4, 5.2))
    # The roof: the glass pavilion in the middle of the terrace, and the raised rim on its roof.
    p.append(part(s.circle(0, 0, 8.6, 36), 19.5, 24.0))
    p.append(part(s.circle(0, 0, 5.6, 36), 24.0, 25.0))
    # The west side, as OpenStreetMap maps it (metres east and north of the drum's centre): the lower block that held
    # the shelter's two original entrances, and the five-bay portico before it, now closed in.
    def en(pts):
        r = [[round(s.lon + e / s.k, 7), round(s.lat + n / 111320, 7)] for e, n in pts]
        return r + [r[0]]
    p.append(part(en([(-19.5, -6.7), (-16.4, 12.6), (-10.3, 11.6), (-13.4, -7.7)]), 0, 13.0))
    p.append(part(en([(-18.9, -1.9), (-21.8, -1.4), (-20.2, 8.5), (-17.1, 8.1)]), 0, 4.5))
    # The ground it covers: OpenStreetMap's outline of the shelter.
    o = [[17.0047453, 51.1133017], [17.0047894, 51.1132979], [17.0048003, 51.113339], [17.0048876, 51.1133297],
         [17.0049169, 51.1133438], [17.0049581, 51.1133566], [17.0049901, 51.1133619], [17.0050176, 51.1133642],
         [17.0050575, 51.1133638], [17.0050973, 51.1133589], [17.0051281, 51.1133515], [17.0051613, 51.1133393],
         [17.0051927, 51.1133221], [17.0052119, 51.1133072], [17.0052254, 51.1132941], [17.005239, 51.1132759],
         [17.0052713, 51.1132731], [17.0052698, 51.1132667], [17.0053122, 51.1132616], [17.0052968, 51.1131988],
         [17.0052814, 51.1131357], [17.0052362, 51.1131387], [17.0052345, 51.1131329], [17.0052019, 51.1131353],
         [17.0051733, 51.1131177], [17.0051448, 51.1131052], [17.0051153, 51.1130963], [17.0050893, 51.1130907],
         [17.0050548, 51.1130873], [17.0050123, 51.1130873], [17.0049871, 51.11309], [17.004945, 51.1130983],
         [17.0049092, 51.1131109], [17.0048697, 51.1131331], [17.0048419, 51.1131561], [17.0047556, 51.1131655],
         [17.0047644, 51.1132082], [17.0047223, 51.1132126], [17.0047453, 51.1133017]]
    # Its mark: the east front head-on, the glass drum on the roof, the flat risalit between the drum's round flanks
    # with their portholes, and the portico's piers at the foot.
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.#######.#',
            '###########',
            '#.#######.#',
            '###########',
            '#.#######.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # Seen from the south-east across the square, as in the photograph: the east front and the drum's south side.
    return {'o': [o], 'p': p, 'v': 295, 'g': mark}
