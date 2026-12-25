"""Bozar, Centre for Fine Arts (Palais des Beaux-Arts), Brussels (Victor Horta, designed 1919 to 1922, built 1922 to 1928).

Outline: OpenStreetMap relation 3299877 ("Palais des Beaux-Arts", 126 corners, which matches Horta's ground-floor plan
of 1928, Cahiers de Belgique, May 1928, corner for corner).
Heights: the laser survey Digitaal Hoogtemodel Vlaanderen II, 1 m surface model (geo.api.vlaanderen.be, DHMVII_DSM_1m,
flown 2013-15), read on this outline. 0 is the pavement at the rotunda (48.0 m in the survey). It gives every roof
below: the whole palace lies between 10 and 15 m, under the view from the Royal Palace, except the block of 21 m on Rue
Baron Horta. Rue Royale runs 10.7 to 11.3 m above the rotunda pavement, so the Rue Royale block (13.5 to 15 m here)
rises only about 4 m over that street.
Shapes: the roof plan (ridges, raised strips, light wells, the round hall by Rue Royale) from the same survey and the
Esri World Imagery vertical aerial. Photographs seen: the rotunda, its pier and stepped parapet from Rue Ravenstein, and
the Ravenstein front with the pavilion at its south end (dominikgehl.com, brussels-bozar-01 and -07); the Rue Royale
entrance, one low storey behind a balustrade (Wikimedia Commons, Rue Royale 10 oeg2043-05010 foto3).
The survey is older than the fire of January 2021; the roofs are drawn as surveyed.
Estimated: the two piers beside the rotunda, 15.3 m (from the photograph, about a metre above its parapet); the floors of
the narrow gaps between the roofs, all at 10.5 m; the edges of the light wells, to about a metre.
`along` runs east (bearing 97) along Rue Baron Horta, from the entrance rotunda toward Rue Royale and the Hotel Errera;
`out` runs south (bearing 187), from Rue Baron Horta toward Rue Terarken. The rotunda stands at along 0, out -2.
"""

OUTLINE = [
    [4.359365, 50.843383], [4.359317, 50.843409], [4.359198, 50.843475], [4.359185, 50.843483], [4.359189, 50.843508],
    [4.359204, 50.843507], [4.359223, 50.843505], [4.359254, 50.843659], [4.359258, 50.843682], [4.359252, 50.843685],
    [4.359252, 50.843688], [4.359234, 50.843698], [4.359155, 50.843742], [4.359131, 50.843756], [4.359084, 50.843782],
    [4.359014, 50.843821], [4.359010, 50.843818], [4.358965, 50.843843], [4.358961, 50.843846], [4.358954, 50.843850],
    [4.358957, 50.843852], [4.358953, 50.843854], [4.358997, 50.843890], [4.359009, 50.843883], [4.359284, 50.844106],
    [4.359396, 50.844206], [4.359381, 50.844212], [4.359440, 50.844274], [4.359459, 50.844285], [4.359475, 50.844288],
    [4.359507, 50.844296], [4.359532, 50.844296], [4.359586, 50.844285], [4.359641, 50.844274], [4.359638, 50.844268],
    [4.359677, 50.844260], [4.359838, 50.844228], [4.359914, 50.844213], [4.359988, 50.844198], [4.360062, 50.844183],
    [4.360107, 50.844174], [4.360108, 50.844176], [4.360157, 50.844166], [4.360256, 50.844146], [4.360290, 50.844139],
    [4.360343, 50.844128], [4.360335, 50.844097], [4.360378, 50.844092], [4.360361, 50.844029], [4.360367, 50.844028],
    [4.360351, 50.843980], [4.360403, 50.843970], [4.360387, 50.843933], [4.360392, 50.843932], [4.360385, 50.843915],
    [4.360379, 50.843913], [4.360374, 50.843912], [4.360370, 50.843910], [4.360365, 50.843906], [4.360362, 50.843902],
    [4.360360, 50.843897], [4.360360, 50.843894], [4.360360, 50.843890], [4.360362, 50.843886], [4.360364, 50.843883],
    [4.360366, 50.843881], [4.360368, 50.843878], [4.360360, 50.843860], [4.360356, 50.843860], [4.360353, 50.843854],
    [4.360353, 50.843849], [4.360353, 50.843845], [4.360354, 50.843840], [4.360356, 50.843834], [4.360360, 50.843830],
    [4.360366, 50.843824], [4.360372, 50.843821], [4.360379, 50.843818], [4.360386, 50.843815], [4.360391, 50.843814],
    [4.360398, 50.843812], [4.360407, 50.843811], [4.360425, 50.843791], [4.360369, 50.843679], [4.360363, 50.843680],
    [4.360316, 50.843580], [4.360441, 50.843556], [4.360442, 50.843557], [4.360447, 50.843556], [4.360453, 50.843567],
    [4.360492, 50.843559], [4.360459, 50.843495], [4.360447, 50.843497], [4.360441, 50.843483], [4.360418, 50.843488],
    [4.360322, 50.843292], [4.360349, 50.843287], [4.360354, 50.843284], [4.360356, 50.843282], [4.360356, 50.843279],
    [4.360256, 50.843082], [4.360133, 50.843098], [4.360128, 50.843084], [4.360036, 50.843096], [4.360042, 50.843122],
    [4.360022, 50.843117], [4.360013, 50.843120], [4.359993, 50.843137], [4.360004, 50.843165], [4.359990, 50.843167],
    [4.359972, 50.843171], [4.359958, 50.843175], [4.359945, 50.843180], [4.359929, 50.843189], [4.359914, 50.843200],
    [4.359902, 50.843212], [4.359893, 50.843224], [4.359890, 50.843229], [4.359884, 50.843240], [4.359878, 50.843244],
    [4.359840, 50.843308], [4.359612, 50.843435], [4.359508, 50.843443], [4.359458, 50.843423], [4.359453, 50.843426],
    [4.359365, 50.843383]
]


# Light wells open to the ground, as (along, out).
WELLS = [
    [(-6.3, 18), (-6.1, 38.7), (-14.3, 38.7), (-14, 45.5), (-19.5, 45.5), (-15, 35), (-10.5, 27)],
    [(56.3, 7), (61.7, 7.2), (61.5, 22), (58.6, 23.7), (56.3, 23.7)],
    [(56.5, 35), (61, 36), (61, 50), (56.5, 53.5)],
    [(53.7, 55), (59.6, 57), (58.3, 90), (55.3, 90)],
    [(59.5, 107.5), (63.5, 107.5), (62.5, 114), (59, 114)],
]
LOW = 10.5    # the lowest roofs, between the ridges


def draw(h):
    s = h.site(97)
    part = h.part
    p = []

    def flat(pts, top, base=LOW):
        p.append(part(s.ring(pts), base, top))

    def slab(a0, a1, o0, o1, top):
        p.append(part(s.box(a0, a1, o0, o1), LOW, top))

    def gable(a0, a1, o0, o1, top, roof):
        p.append(part(s.box(a0, a1, o0, o1), LOW, top, roof, 'gabled'))

    # The whole block to its lowest roofs, open at the light wells.
    p.append([[OUTLINE] + [s.ring(w) for w in WELLS], 0, LOW, 0, '', None, 0])
    # Rue Ravenstein: the long front with its roof terrace, and the pavilion at its south end.
    flat([(-5.5, -5.4), (-8.9, 2), (-7.8, 2.5), (-14.2, 14.5), (-30.4, 41.5), (-29.2, 48.3), (-20.1, 54.5), (-19.5, 46),
          (-15, 35), (-10.5, 27), (-6.3, 18), (-5.5, 9)], 13.3)
    flat([(-31.3, 40.9), (-33.9, 45.2), (-29.4, 48.5), (-27, 44)], 14.6)
    # Rue Baron Horta: the terrace, the roof house on it, and the tall block below the steps to Rue Royale.
    flat([(4, -7.8), (8.4, -7), (42.3, 0), (42.3, 6), (22, 6), (22, 9.5), (4, 9.5)], 13.3)
    slab(11.5, 21.5, 1.5, 9.5, 15.1)
    flat([(42.3, -0.2), (59.4, 3), (59.2, 6), (42.3, 5.5)], 21.0)
    # The entrance rotunda, the glass pyramid on it, and the two piers beside it.
    p.append(part(s.circle(0, -1.9, 6.7), 0, 14.2))
    p.append(part(s.box(-1.8, 1.8, -3.7, -0.1), 14.2, 15.2, 1.0, 'pyramidal'))
    p.append(part(s.box(5.2, 8.4, -6.9, -3.5), 0, 15.3))
    p.append(part(s.box(-8.6, -5.4, -0.6, 2.4), 0, 15.3))
    # The ring of exhibition galleries: north, west, east (in two lengths), south; the raised strips across them.
    gable(-5.5, 45, 9.7, 19.3, 13.9, 1.3)
    gable(-5.5, 6, 19.3, 39.5, 13.8, 2.0)
    gable(45, 56.3, 6.5, 24, 14.0, 1.4)
    gable(45, 56.3, 34.5, 54.3, 14.0, 1.4)
    gable(-6.5, 45, 39.5, 49, 13.5, 1.1)
    for o0, o1 in ((9.6, 19.2), (39.6, 49)):
        slab(7, 11, o0, o1, 15.0)
        slab(40.5, 44.7, o0, o1, 14.9)
    slab(-12.5, -6.5, 39.2, 49.2, 15.0)
    # The sculpture hall (Horta hall) under its glass roof between two aisles, and the hall east of it.
    slab(6, 45, 19.3, 22.8, 12.1)
    slab(11, 45, 36, 39.5, 12.0)
    gable(6.5, 36.5, 25.2, 33.2, 13.3, 2.3)
    gable(36.5, 58.5, 24, 34.5, 14.2, 1.6)
    # The passage between the galleries and the concert hall.
    gable(-19, 45, 49, 54.5, 13.9, 1.0)
    # The foyers west of the concert hall.
    gable(-4.5, 6, 54.5, 70, 14.0, 1.7)
    gable(-10.2, -4.5, 56, 70, 14.0, 1.0)
    gable(-10.2, 6, 70, 76, 13.9, 0.8)
    slab(-10.2, -5, 77, 86, 15.0)
    # The concert hall (Henry Le Boeuf hall): a low roof between two raised strips, and the ranges round it.
    slab(7, 11, 54.5, 80, 15.0)
    slab(40.5, 44.7, 54.5, 79.5, 15.1)
    gable(11, 33, 59, 74.5, 13.8, 2.8)
    slab(33, 40.5, 62, 71.5, 11.8)
    gable(-5, 45, 79.8, 85.9, 13.6, 1.5)
    gable(45, 53.5, 55, 77, 12.1, 1.6)
    gable(45.5, 55, 77, 97, 13.7, 1.5)
    # The strip along the Hotel Errera and its garden.
    flat([(61.9, 20), (65.5, 20), (63.9, 28), (65, 36.4), (69.6, 39.6), (61.2, 39.6)], 14.7)
    flat([(61.2, 39.6), (69.6, 39.6), (67.7, 49.5), (61, 49.5)], 16.1)
    flat([(61, 49.5), (67.7, 49.5), (66.8, 52.4), (64.9, 63.9), (74, 65.4), (77.5, 64.6), (76.6, 69), (59.4, 69), (60, 57)],
         14.4)
    # The Rue Royale block: the long flat roof, the round hall with the wing that leads to it, the entrance.
    flat([(59.4, 69), (76.6, 69), (76, 72), (73.3, 73.1), (69.8, 92), (58.3, 90)], 15.0)
    p.append(part(s.ring([(39, 85.5), (46, 92.5), (40.5, 98.5), (33, 91)]), LOW, 13.7, 1.5, 'gabled'))
    p.append(part(s.circle(50, 101.5, 10), LOW, 12.7))
    p.append(part(s.circle(50, 101.5, 4.5), 12.7, 13.4))
    gable(55.5, 69, 92, 99.5, 14.0, 0.9)
    flat([(60, 99.5), (71.1, 99.5), (67.5, 119.3), (58.7, 118.6), (58.5, 120.2), (51.9, 119.7), (52, 116.8), (50, 113),
          (58, 108), (59, 114), (62.5, 114), (63.5, 107.5), (59.5, 107.5)], 13.5)
    # Its mark: the rotunda with its stepped attic between the two piers, the long facades either side.
    mark = ['...#.#.#...',
            '..#######..',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##']
    # Seen from the junction of Rue Ravenstein and Rue Baron Horta, looking south-south-east at the rotunda.
    return {'o': [OUTLINE], 'p': p, 'v': 155, 'g': mark}
