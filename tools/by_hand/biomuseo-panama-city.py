"""Biomuseo, Amador Causeway, Panama City (Frank Gehry, Gehry Partners; designed from 1999, opened October 2014).

A cluster of gallery boxes round an open-air atrium, roofed by some 49 folded steel planes painted red, yellow, blue,
green and orange (MKA's project page). Sources: OpenStreetMap's footprint (way 74450873, "Biomuseo"), which lies on
the building as Esri's aerial imagery shows it and is kept as the outline; that imagery, read for where each coloured
roof lies; Wikimedia Commons photographs "Biomuseo of Panama.jpg" (from the canal to the southwest, the city behind),
"Biomuseo rear stereo pair L.agr.jpg" (the flat-topped orange box, the blue canopies, the yellow and red drums) and
"Frank Gehry's Biomuseum.jpg" (the entrance stair under the yellow canopy). Published: about 4,000 m2 of floor
(Dezeen). No height is published: the orange box at about 16 m and the highest red canopy at about 26 m are estimated
from the photographs, by people at the entrance and by the orange box against the canopies; the other heights are
scaled from those. The site's frame has bearing 0: `along` runs north, `out` runs east, in metres from the pin, which
sits on the building's west edge.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):            # (east, north) in metres -> ring
        return s.ring([(n, e) for e, n in pts])

    def canopy(pts, base, rise, thick=0.8):
        return part(ring(pts), base, base + thick + rise, rise, 'skillion')

    p = []
    # Northwest: the tall flat-topped orange box (a grey flat roof with a parapet from above).
    p.append(part(ring([(6, 43), (20, 47), (24, 34), (8, 30)]), 0, 16.0))
    # South of it the white gallery under the blue folded canopies.
    p.append(part(ring([(8, 30), (27, 33), (31, 20), (10, 11)]), 0, 9.0))
    p.append(canopy([(7, 31), (19, 33), (21, 21), (9, 19)], 9.0, 3.5))
    p.append(canopy([(14, 24), (30, 30), (32, 18), (12, 12)], 8.5, 3.0))
    # The yellow and red drums beside it.
    p.append(part(s.circle(23, 31, 4.0, 20), 0, 12.0))
    p.append(part(s.circle(13, 39, 5.0, 20), 0, 15.0, 2.0, 'cone'))
    # Northeast: the gallery under the yellow roof, and the red block south of it.
    p.append(part(ring([(35, 37), (48, 33), (46, 22), (36, 23)]), 0, 9.0))
    p.append(canopy([(34, 38), (49, 34), (47, 21), (35, 22)], 9.0, 3.0))
    p.append(part(ring([(31, 20), (46, 24), (50, 18), (44, 4), (31, 2)]), 0, 11.0))
    p.append(canopy([(30, 21), (47, 25), (51, 17), (45, 3), (30, 1)], 11.0, 3.5))
    # West: the low gallery under the orange canopy.
    p.append(part(ring([(-14, -4), (-4, 1), (2, -10), (-3, -19), (-13, -22), (-15, -13)]), 0, 7.0))
    p.append(canopy([(-15, -3), (-4, 2), (3, -10), (-3, -20), (-13, -23), (-16, -13)], 7.0, 4.0))
    # East: the gallery under the red canopy and the small light-blue roof beside it.
    p.append(part(ring([(42, -5), (65, -3), (65, -16), (48, -20), (44, -14)]), 0, 8.0))
    p.append(canopy([(41, -4), (66, -2), (66, -17), (48, -21), (43, -14)], 8.0, 3.5))
    p.append(canopy([(38, -2), (50, -4), (50, -13), (40, -12)], 12.0, 3.0))
    # The middle: the plinth and galleries round the atrium, then the stacked canopies over it on a steel core.
    p.append(part(ring([(8, -30), (33, -36), (42, -16), (36, 0), (14, -4), (4, -14)]), 0, 6.0))
    p.append(part(ring([(18, -26), (32, -28), (34, -12), (20, -9)]), 6.0, 16.0))
    p.append(canopy([(6, -30), (26, -38), (33, -26), (16, -17)], 14.0, 3.5))      # yellow, over the entrance stair
    p.append(canopy([(10, -20), (28, -4), (41, -12), (26, -30)], 17.0, 4.0))      # the big red one
    p.append(canopy([(26, -16), (38, -6), (44, -14), (34, -24)], 15.0, 3.5))      # green
    p.append(canopy([(18, -18), (28, -10), (34, -18), (24, -24)], 21.0, 4.2))     # the highest red peak, ~26 m
    p.append(canopy([(8, -12), (18, -6), (22, -14), (12, -20)], 13.0, 4.0))       # blue, west of the atrium
    # Southeast: the open-air gallery under the big blue sloping canopy, on a few columns.
    p.append(part(ring([(34, -46), (43, -60), (55, -55), (54, -42), (44, -34)]), 0, 4.0))
    for e, n in ((36, -36), (58, -40), (44, -60), (58, -54)):
        p.append(part(s.circle(n, e, 0.7, 8), 0, 9.0))
    p.append(canopy([(31, -48), (42, -63), (47, -62), (61, -55), (57, -44), (60, -38), (53, -32), (46, -25), (36, -34)],
                    9.0, 5.0))

    o = [list(q) for q in OUTLINE]
    # Its mark on the map: tilted roof planes heaped together, the flat-topped box at the left.
    mark = ['.....###...',
            '....####...',
            '...######..',
            '##.#######.',
            '##########.',
            '##.######..',
            '###########',
            '###########',
            '###########']
    # Seen from the canal entrance to the southwest, as in the photographs with the city behind.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}


# OpenStreetMap way 74450873, [lon, lat].
OUTLINE = [[-79.5445184, 8.9318175], [-79.5445257, 8.9318316], [-79.5445855, 8.9318285], [-79.5445816, 8.9317734],
           [-79.544562, 8.9317831], [-79.5445439, 8.931781], [-79.5445296, 8.9317727], [-79.5445157, 8.9317526],
           [-79.5445168, 8.931709], [-79.5444561, 8.9316611], [-79.5444811, 8.9316084], [-79.5444746, 8.931587],
           [-79.5444495, 8.9315075], [-79.5445729, 8.93144], [-79.5446147, 8.9314377], [-79.5446657, 8.9315461],
           [-79.5447052, 8.9315695], [-79.5447121, 8.9316315], [-79.5447318, 8.9316475], [-79.5447387, 8.9316669],
           [-79.5447355, 8.9316906], [-79.5447616, 8.9316816], [-79.5447974, 8.9316914], [-79.5448307, 8.9317006],
           [-79.5448411, 8.9317034], [-79.5448554, 8.9316629], [-79.5449594, 8.9317007], [-79.5449452, 8.9317421],
           [-79.5449219, 8.9317795], [-79.54491, 8.9318024], [-79.544925, 8.9318141], [-79.5448989, 8.9318416],
           [-79.5449537, 8.9319007], [-79.5450277, 8.9318299], [-79.5450331, 8.9318357], [-79.5451078, 8.9318008],
           [-79.5451146, 8.9318294], [-79.545132, 8.9318857], [-79.5451254, 8.9319654], [-79.5450351, 8.9320127],
           [-79.5450096, 8.9319849], [-79.5449838, 8.9320735], [-79.5448901, 8.9320528], [-79.5449094, 8.9320865],
           [-79.544933, 8.9322595], [-79.5449165, 8.9322626], [-79.5449492, 8.9323868], [-79.5448202, 8.9324222],
           [-79.5447844, 8.9323079], [-79.5447554, 8.9323142], [-79.544752, 8.9322667], [-79.5447259, 8.9322558],
           [-79.5447223, 8.932184], [-79.5446734, 8.9321693], [-79.5446532, 8.9322016], [-79.5446845, 8.9322108],
           [-79.544684, 8.9323331], [-79.5445642, 8.9322982], [-79.5445824, 8.9322226], [-79.5446035, 8.9321926],
           [-79.5445489, 8.9321627], [-79.5445387, 8.9321571], [-79.5445805, 8.9320901], [-79.5445759, 8.9320835],
           [-79.544617, 8.9320471], [-79.5445847, 8.9320036], [-79.5445511, 8.9319584], [-79.5444079, 8.9319694],
           [-79.5444044, 8.9319011], [-79.5444137, 8.9319003], [-79.54441, 8.9318562], [-79.5445184, 8.9318175]]
