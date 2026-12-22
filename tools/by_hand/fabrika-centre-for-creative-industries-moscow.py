"""Fabrika Centre for Creative Industries (ЦТИ «Фабрика»), Perevedenovsky pereulok 18, Basmanny district, Moscow.

The record is an arts centre founded in 2005 on the working site of the Oktyabr technical paper factory (from the 1920s);
by the organisation rule it is drawn as the buildings it occupies. The factory is a run of Soviet industrial blocks
of different dates, built into one another, with no single architect on record. OpenStreetMap maps the centre itself
(relation 7333922, amenity=arts_centre, name ЦТИ "Фабрика", start_date 2005) as one area of 4707 m2. That area is
exactly the union of five mapped buildings, so these five are drawn, with their mapped rings:
  18     (relation 7333932, 2 levels)  the grey two-storey street front on the lane
  18 с2  (relation 7333931, 3 levels)  the tall yellow-brick block behind it, painted "2" on the courtyard side
  18 с4  (relation 7333930, 3 levels)  the large middle block, painted "4" (a green front on the courtyard)
  18 с5  (relation 7333927, 3 levels)  the small block between с4 and с6
  18 с6  (relation 7333926, 3 levels)  the red block painted "6" on the courtyard, which holds the Aktovy Zal
The other factory buildings on the site (с1, с3, с7 to с16) are outside the mapped centre and are not drawn.
The city has slated the site for demolition under the renovation programme (announced 2025); Wikimedia Commons
photographs of 27 May 2026 show it still standing and in use.

Sources: OpenStreetMap (API map call, December 2026) for the rings, names and level counts; the centre's own page
(fabrikacci.com, the main hall named after the Olivier paper company, the address); The Blueprint and ArtFocus Now
(February 2026) on the halls and the demolition plan; Wikimedia Commons, category "Fabrika creative center": the
street front from the north-east gate (2026-05-27 "уличный фасад 01" and "02"), the courtyard with blocks 2, 4 and 6
and the Aktovy Zal door (2023-04, "Moscow Perevedenovsky lane 18 s2"), the courtyard side of block 6 ("внутренние
корпуса 01", "03"). No heights are published: all are estimates from storeys counted in those photographs
(industrial storeys of about 4.5 m). The street front is two storeys, about 9.5 m to the cornice, with a taller end
block at its north-east end whose gable faces the lane; the yellow-brick block 2 rises above both, about four
storeys; the red block 6 is three tall storeys; block 4 stands a little above it.

`along` runs north-east along the street front of house 18 (bearing 51.6, the mapped wall), from its west corner on
the lane; `out` runs south-east, square to the lane, into the site.
"""

B18 = [[37.689468, 55.77945], [37.690016, 55.779694], [37.68986, 55.779805], [37.689312, 55.779561], [37.689468, 55.77945]]
S2 = [[37.690227, 55.779544], [37.690268, 55.779515], [37.68972, 55.779271], [37.689666, 55.77931], [37.68952, 55.779413],
      [37.689468, 55.77945], [37.690016, 55.779694], [37.690023, 55.77969], [37.690034, 55.779682], [37.690227, 55.779544]]
S4 = [[37.690524, 55.779334], [37.690328, 55.779473], [37.690268, 55.779515], [37.68972, 55.779271], [37.689675, 55.779251],
      [37.689613, 55.779224], [37.689627, 55.779213], [37.689805, 55.779087], [37.689674, 55.779028], [37.689722, 55.778994],
      [37.689855, 55.779053], [37.689895, 55.779025], [37.689979, 55.779063], [37.689966, 55.779072], [37.690042, 55.779106],
      [37.690082, 55.779123], [37.690112, 55.779102], [37.690184, 55.779134], [37.690154, 55.779155], [37.690237, 55.779193],
      [37.690264, 55.779174], [37.690351, 55.779213], [37.690325, 55.779232], [37.69048, 55.779301], [37.690507, 55.779282],
      [37.690563, 55.779306], [37.690524, 55.779334]]
S5 = [[37.689627, 55.779213], [37.689805, 55.779087], [37.689674, 55.779028], [37.689496, 55.779155], [37.689627, 55.779213]]
S6 = [[37.689674, 55.779028], [37.689722, 55.778994], [37.689592, 55.778936], [37.689644, 55.7789], [37.689577, 55.778851],
      [37.689406, 55.778775], [37.689423, 55.778763], [37.689258, 55.77869], [37.689043, 55.778842], [37.6891, 55.778867],
      [37.689059, 55.778896], [37.68922, 55.778967], [37.689209, 55.778975], [37.689303, 55.779017], [37.689356, 55.77898],
      [37.689301, 55.778955], [37.689328, 55.778936], [37.689448, 55.77899], [37.689138, 55.779209], [37.689261, 55.779264],
      [37.689446, 55.779132], [37.68947, 55.779143], [37.689496, 55.779155], [37.689674, 55.779028]]
CENTRE = [[37.690042, 55.779106], [37.690082, 55.779123], [37.690112, 55.779102], [37.690184, 55.779134], [37.690154, 55.779155],
          [37.690237, 55.779193], [37.690264, 55.779174], [37.690351, 55.779213], [37.690325, 55.779232], [37.69048, 55.779301],
          [37.690507, 55.779282], [37.690563, 55.779306], [37.690524, 55.779334], [37.690328, 55.779473], [37.690268, 55.779515],
          [37.690227, 55.779544], [37.690034, 55.779682], [37.690023, 55.77969], [37.690016, 55.779694], [37.68986, 55.779805],
          [37.689312, 55.779561], [37.689468, 55.77945], [37.68952, 55.779413], [37.689666, 55.77931], [37.68972, 55.779271],
          [37.689675, 55.779251], [37.689613, 55.779224], [37.689627, 55.779213], [37.689496, 55.779155], [37.68947, 55.779143],
          [37.689446, 55.779132], [37.689261, 55.779264], [37.689138, 55.779209], [37.689448, 55.77899], [37.689328, 55.778936],
          [37.689301, 55.778955], [37.689356, 55.77898], [37.689303, 55.779017], [37.689209, 55.778975], [37.68922, 55.778967],
          [37.689059, 55.778896], [37.6891, 55.778867], [37.689043, 55.778842], [37.689258, 55.77869], [37.689423, 55.778763],
          [37.689406, 55.778775], [37.689577, 55.778851], [37.689644, 55.7789], [37.689592, 55.778936], [37.689722, 55.778994],
          [37.689855, 55.779053], [37.689895, 55.779025], [37.689979, 55.779063], [37.689966, 55.779072], [37.690042, 55.779106]]


def draw(h):
    s = h.site(51.6, 55.779561, 37.689312)   # west corner of house 18 on the lane
    P = h.part
    parts = []

    # House 18, the street front: 43.8 m along the lane, 15.7 m deep.
    parts.append(P(s.box(0, 31, 0, 15.7), 0, 9.5))                 # two storeys, flat roof behind a cornice
    end = P(s.box(31, 43.8, 0, 15.7), 0, 14.5, 3.5, 'gabled')      # the north-east end block, gable to the lane
    end[5] = 51.6                                                  # slopes fall NE and SW: the ridge runs square to the lane
    parts.append(end)

    # The courtyard blocks, as mapped.
    parts.append(P(S2, 0, 17))     # с2, yellow brick, about four storeys
    parts.append(P(S4, 0, 15))     # с4, the middle block
    parts.append(P(S5, 0, 14))     # с5
    parts.append(P(S6, 0, 13))     # с6, the red block with the Aktovy Zal

    return {
        'o': [CENTRE],
        'p': parts,
        'v': 322,      # looking north-west from the courtyard, at blocks 4 and 6
        'g': [
            '...........',
            '.###.......',
            '.###.......',
            '.#.#.......',
            '.###.######',
            '.#.#.#.##.#',
            '.###.######',
            '.#.#.#.##.#',
            '.###.######',
            '.#.#.##.###',
            '###########',
        ],
    }
