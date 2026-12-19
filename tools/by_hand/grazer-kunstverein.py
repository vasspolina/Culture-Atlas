"""Grazer Kunstverein, in the Palais Trauttmansdorff, Burggasse 4, Graz (a town palace made from two houses on the
Buergergasse in 1615 to 1620 for Sigmund Friedrich von Trauttmansdorff; front made Baroque about 1720; one wing
bombed on 1 November 1944; renovated from 1989, when the south wing and its court were replaced by a new building,
1991 to 1992).

The Kunstverein rents a ground-floor space off the court of the palace (its own site and the steirischer herbst
venue page: "Palais Trauttmansdorff, Burggasse 4"; OpenStreetMap puts its gallery node on the court side of the
south range). It does not have a building of its own, so the building it sits in is drawn: the palace, which fills
the block between the Buergergasse, the Burggasse and the Trauttmansdorffgasse (German Wikipedia), around the
Palais-Trauttmansdorff-Passage that crosses it from street to street. What is drawn: the older east wing on the
Burggasse (number 4: two tall storeys under a hipped, dormered roof, round a small glass-roofed court), the
range along the Trauttmansdorffgasse, the new building of 1991 to 1992 at the corner of the Buergergasse (four
storeys and a set-back roof storey round a light well), the old three-storey palace front on the Buergergasse
(numbers 5 and 5a, two rusticated portals), and the low green-roofed block between them. The houses north of the
open middle court (Burggasse 2, Buergergasse 3 and the two small houses between) are separate and not drawn.

Sources: OpenStreetMap ways 85081260 (named Palais Trauttmannsdorff, Trauttmansdorffgasse 2), 85081212 and 85081249,
and relation 1270080 (Burggasse 4, with the Kunstverein nodes); their outlines match the basemap.at orthophoto and
are used with small notches straightened. Whether the middle stretch of the Trauttmansdorffgasse range is old or
part of the 1991-92 building is not known; it is drawn as its own range. Photographs seen: Wikimedia Commons "Graz, Palais Trauttmansdorff v O, 2.jpeg" (the corner of
Burggasse and Trauttmansdorffgasse, from the east), "Burggasse 4.L1260389a.jpg", "Buergergasse L1260380.jpg" (the
old front with the 1991 building beside it), "Buergergasse 5a L1260381.JPG" and "Trauttmansdorffgasse
L1260385a.jpg". The roofs (hips, dormers, the skylight in the east wing, the rows of roof lights on the south
range, the light well and the green roof) are read from the orthophoto.
Published: three storeys on the Buergergasse, the 1991-92 rebuilding, the plan (OpenStreetMap). Estimated from the
photographs, scaled by window and door sizes: east wing eaves 10.5 m with a 5.5 m roof; south range 12 m with a 4 m
roof and a low strip on the court side (5 m, its height not seen); the new building 15 m with its roof storey set
back about 2 m to 19 m; the old Buergergasse front 15.5 m with a 6 m roof; the green-roofed block 9 m (only seen from
above). The Burggasse rises to the north; all heights are from the corner of Burggasse and Trauttmansdorffgasse.

Frame: h.site(250) at the corner of Burggasse and Trauttmansdorffgasse (47.0711349, 15.4436286): `along` runs
west-south-west along the Trauttmansdorffgasse front to the Buergergasse (98 m), `out` runs north-north-west into the
block, square to it (the Burggasse front runs from out 0 to 25.6), in metres.
"""

CORNER = (47.0711349, 15.4436286)


def draw(h):
    part = h.part
    s = h.site(250, *CORNER)
    R = s.ring

    outline = R([(-0.1, 0.0), (11.2, -1.8), (35.2, -1.8), (74.3, -1.9), (95.6, -1.3), (96.9, 15.5), (98.0, 25.5),
                 (98.6, 32.7), (99.2, 39.3), (75.1, 38.3), (53.0, 37.0), (51.9, 24.1),
                 (64.8, 23.8), (64.8, 15.4), (64.6, 10.8), (50.7, 10.4), (35.7, 10.1), (35.9, 13.4), (35.5, 24.5),
                 (31.3, 24.6), (7.9, 25.4), (3.9, 25.6), (1.6, 18.4), (1.2, 11.6)])

    east = R([(35.5, 24.5), (31.3, 24.6), (7.9, 25.4), (3.9, 25.6), (1.6, 18.4), (1.2, 11.6), (-0.1, 0.0),
              (11.2, -1.8), (35.2, -1.8), (35.7, 10.1), (35.9, 13.4)])   # relation 1270080, Burggasse 4
    EAVE, RIDGE = 10.5, 16.0
    p = [
        # the east wing on the Burggasse: one body at the eaves, four hipped ranges round the glass-roofed court
        part(east, 0, EAVE),
        part(R([(-0.1, 0.0), (12.0, -1.8), (14.5, 25.3), (3.9, 25.6)]), EAVE, RIDGE, 5.5, 'hipped'),
        part(R([(11.2, -1.8), (35.2, -1.8), (35.6, 9.0), (11.5, 9.0)]), EAVE, RIDGE, 5.5, 'hipped'),
        part(R([(12.0, 15.0), (35.9, 15.0), (35.5, 24.5), (14.5, 25.3)]), EAVE, RIDGE, 5.5, 'hipped'),
        part(R([(24.0, -1.8), (35.2, -1.8), (35.6, 24.5), (24.0, 24.9)]), EAVE, RIDGE, 5.5, 'hipped'),
        part(s.box(13.5, 20.5, 9.5, 14.5), EAVE, EAVE + 0.8),                       # skylight over the small court

        # the range along the Trauttmansdorffgasse, with a low strip on the court side
        part(R([(35.2, -1.8), (64.7, -1.9), (64.7, 7.0), (35.5, 7.0)]), 0, 12.0),
        part(R([(35.2, -1.8), (64.7, -1.9), (64.7, 7.0), (35.5, 7.0)]), 12.0, 16.0, 4.0, 'gabled'),
        part(R([(35.5, 7.0), (64.7, 7.0), (64.6, 10.8), (50.7, 10.4), (35.7, 10.1)]), 0, 5.0),

        # the new building of 1991-92 at the Buergergasse corner, round its light well
        part(R([(64.7, -1.9), (74.3, -1.9), (95.6, -1.3), (96.3, 11.2), (64.6, 11.2)]), 0, 15.0),
        part(R([(85.4, 11.2), (96.3, 11.2), (96.9, 15.5), (98.0, 25.5), (86.0, 26.1)]), 0, 15.0),
        part(R([(64.6, 11.2), (77.4, 11.2), (77.5, 30.1), (64.6, 29.9)]), 0, 15.0),
        part(R([(66.5, 0.3), (93.6, 0.8), (94.2, 11.2), (66.5, 11.2)]), 15.0, 19.0, 3.5, 'hipped'),
        part(R([(85.4, 11.2), (94.2, 11.2), (95.9, 25.6), (86.0, 25.9)]), 15.0, 19.0, 3.5, 'hipped'),
        part(R([(66.5, 11.2), (77.4, 11.2), (77.5, 29.0), (66.5, 28.8)]), 15.0, 19.0, 3.5, 'hipped'),

        # the old palace front on the Buergergasse, numbers 5 and 5a (way 85081212)
        part(R([(98.0, 25.5), (98.6, 32.7), (99.2, 39.3), (75.1, 38.3), (75.2, 33.0), (75.3, 30.2), (77.5, 30.1),
                (77.4, 25.6), (86.0, 26.1)]), 0, 15.5),
        part(R([(98.0, 25.5), (99.2, 39.3), (75.1, 38.3), (75.3, 25.6)]), 15.5, 21.5, 6.0, 'hipped'),

        # the low block with the green roof between the old front and the middle court (way 85081249)
        part(R([(75.3, 30.2), (75.1, 38.3), (53.0, 37.0), (51.9, 24.1), (64.8, 23.8), (64.6, 29.9)]), 0, 9.0),
    ]
    # the Burggasse 4 front: hipped roof with dormers, two tall storeys, the round-arched portal
    g = [
        '..#..#..#..',
        '.#########.',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.#.....#',
        '#.....###.#',
        '#.#.#.#.#.#',
        '#.....#.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 290, 'g': g}
