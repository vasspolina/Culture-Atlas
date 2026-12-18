"""Albertina, Albertinaplatz, Vienna (Palais Tarouca, 1742 to 1745, on the Augustinerbastei; enlarged by Louis Montoyer,
1801 to 1805; interiors by Joseph Kornhauesel after 1822; refurbished 1998 to 2003; Soravia Wing by Hans Hollein, 2003).

The record's file in assets/buildings held most of the Hofburg, 400 m of it, so this one is drawn afresh from the
OpenStreetMap parts that are the Albertina itself (fetched from the OSM API): the palace, way 293340844 "Palais
Erzherzog Albrecht", 29 m; the Augustinerbastei in front, relation 8075617 (outer way 91858419), 8 m; the bastion
terrace on the Burggarten side, way 1039289519; the escalator along Augustinerstrasse, way 1039289518 (a skillion
falling to the north-north-west); and the Soravia Wing, way 227023529. The rings are kept as OSM draws them; the
satellite view (Esri World Imagery) matches them.

From the satellite view and the photographs (Wikimedia Commons: "Albertina view from opera 20150112.jpg", from the
Opera roof; "Wien, Innenstadt, die Albertina.JPG" and "Wien - Albertinaplatz - Helmut Zilk Platz - View NNW on the
Augustinian Bastion ...", from Albertinaplatz): the main block at the south-east end is a ring of wings round a glazed
court, under red hipped roofs on its south-east and east wings, with copper roofs on the west wing and on the long
wing that tapers north-west along the Burggarten to the Augustinian friary. A one-storey pavilion stands on the
terrace against the west side.

Published: the bastion about 9 to 10 m above the street (de.wikipedia; the lift was built for an 8 m rise); the
palace 29 m (OSM, from ViennaGIS); the Soravia Wing 53 m long and up to 12 m wide (Werner Sobek), OSM top 15 m.
Estimated from the photographs: the cornice and balustrade at 27.5 m, the red roofs 5.5 m high, the copper roofs 3 m,
the glazed court at 24 m, the pavilion at 13 m, the Archduke Albrecht monument on the bastion (pedestal to 13.5 m,
rider to 18.5 m), and the wing's rise from 12.8 m by the palace to 15.8 m at its tip over the street.

`along` runs north-north-west (bearing 340) up Augustinerstrasse from the palace's south-east corner; `out` runs
east-north-east, so the east front is out = 0, the south-east front (facing the Opera) is along = 0, and the west
side, on the Burggarten, lies at negative out.
"""

PALACE = [[16.3672408, 48.2052933], [16.3676156, 48.2049617], [16.3676062, 48.2049569], [16.3676069, 48.2049516],
          [16.3675713, 48.2049308], [16.3675626, 48.2049317], [16.3675561, 48.2049259], [16.3677533, 48.2047556],
          [16.3677662, 48.2047597], [16.3677622, 48.2047627], [16.3677989, 48.2047809], [16.3678049, 48.2047769],
          [16.3678148, 48.2047821], [16.3678329, 48.2047666], [16.3678986, 48.2047058], [16.368138, 48.2045195],
          [16.368136, 48.2045148], [16.3681894, 48.2044772], [16.3681894, 48.2044739], [16.3681988, 48.2044654],
          [16.3682111, 48.2044637], [16.3682442, 48.2044743], [16.368258, 48.2044758], [16.368282, 48.2044831],
          [16.3682972, 48.2044831], [16.3683435, 48.2044973], [16.3683475, 48.2044903], [16.3683638, 48.2044937],
          [16.3683814, 48.2044973], [16.368377, 48.2045041], [16.3685144, 48.2045411], [16.3684067, 48.2047143],
          [16.3683832, 48.2047575], [16.3682792, 48.204949], [16.3682728, 48.2049472], [16.3681588, 48.2049007],
          [16.3680731, 48.2048649], [16.3680306, 48.2049041], [16.3678939, 48.2050254], [16.3676821, 48.2052033],
          [16.367467, 48.2051658], [16.3672973, 48.2053194], [16.3672408, 48.2052933]]
BASTION = [[16.3681069, 48.2044251], [16.3680939, 48.2044162], [16.3680244, 48.2043779], [16.3682004, 48.2042471],
           [16.3682136, 48.2042562], [16.3682761, 48.2042118], [16.3682955, 48.2042211], [16.3684636, 48.2042177],
           [16.3684731, 48.2042079], [16.3685128, 48.2042263], [16.3685337, 48.2042062], [16.3685455, 48.204212],
           [16.368596, 48.2042366], [16.3686098, 48.204243], [16.3685913, 48.2042601], [16.3686305, 48.204277],
           [16.3686181, 48.2042883], [16.3686715, 48.2043997], [16.3686921, 48.2044034], [16.3686705, 48.2044416],
           [16.3686137, 48.2045409], [16.3685722, 48.2045306], [16.3685263, 48.2045189], [16.3685144, 48.2045411],
           [16.368377, 48.2045041], [16.3683814, 48.2044973], [16.3683638, 48.2044937], [16.3683475, 48.2044903],
           [16.3683435, 48.2044973], [16.3682972, 48.2044831], [16.368282, 48.2044831], [16.368258, 48.2044758],
           [16.3682442, 48.2044743], [16.3682111, 48.2044637], [16.3681069, 48.2044251]]
TERRACE = [[16.3676692, 48.2046906], [16.3678329, 48.2047666], [16.3678986, 48.2047058], [16.368138, 48.2045195],
           [16.368136, 48.2045148], [16.3681894, 48.2044772], [16.3681894, 48.2044739], [16.3681988, 48.2044654],
           [16.3682111, 48.2044637], [16.3681069, 48.2044251], [16.3680939, 48.2044162], [16.3680244, 48.2043779],
           [16.3678636, 48.2045007], [16.3678877, 48.2045123], [16.3676692, 48.2046906]]
ESCALATOR = [[16.3685033, 48.2047379], [16.3686137, 48.2045409], [16.3685722, 48.2045306], [16.3685263, 48.2045189],
             [16.3685144, 48.2045411], [16.3684067, 48.2047143], [16.3684611, 48.2047274], [16.3685033, 48.2047379]]


def draw(h):
    s = h.site(340, 48.204541, 16.368514)   # the palace's south-east corner, on Augustinerstrasse
    part = h.part
    p = []
    # The palace: four wings round the glazed court, with the red roofs on the south-east and east wings.
    p.append(part(s.ring([(-0.4, -24.1), (-0.1, -21.3), (-0.6, -17.3), (-1.1, -12.3), (0, 0), (12, -0.5),
                          (12, -28.8), (6.9, -27.4)]), 0, 33.0, 5.5, 'hipped'))
    p.append(part(s.ring([(12, -0.5), (48.6, -0.8), (48.6, -1.4), (46.6, -11.1), (12, -12)]), 0, 33.0, 5.5, 'hipped'))
    p.append(part(s.box(12, 32, -24, -12), 0, 24.0))
    p.append(part(s.ring([(12, -24), (32, -24), (32, -36.3), (12, -28.8)]), 0, 30.5, 3.0, 'hipped'))
    # North of the court, up to the friary, and the long tapering wing along the Burggarten.
    p.append(part(s.ring([(32, -36.3), (32, -12), (46.6, -11.1), (45.1, -18.4), (50.2, -19.9), (66.4, -24.8),
                          (66.8, -46.6), (40.9, -38.9)]), 0, 27.5))
    p.append(part(s.ring([(33, -35.5), (33, -13.5), (65.5, -25.5), (65.5, -45.5)]), 27.5, 30.5, 3.0, 'hipped'))
    p.append(part(s.ring([(66.4, -24.8), (90.4, -32.8), (91.9, -49.2), (112.3, -55.2), (111.0, -60.1),
                          (66.8, -46.6)]), 0, 27.5))
    p.append(part(s.ring([(67, -26), (90, -33.5), (90, -53.5), (67, -46.5)]), 27.5, 30.5, 3.0, 'hipped'))
    p.append(part(s.ring([(91.5, -50), (111.5, -55.8), (110.5, -59.3), (91, -53.8)]), 27.5, 29.5, 2.0, 'hipped'))
    # The one-storey pavilion on the terrace against the west side.
    p.append(part(s.ring([(40.9, -38.9), (41.8, -44.9), (64.6, -52.1), (66.8, -46.6)]), 0, 13.0))
    # The Augustinerbastei in front and the terrace on the Burggarten side.
    p.append([[BASTION], 0, 9.0, 0, '', None, 0])
    p.append([[TERRACE], 0, 9.0, 0, '', None, 0])
    # The escalator up Augustinerstrasse, rising to the bastion, in three steps.
    for a0, a1, top in ((-2.5, 7, 8.0), (7, 14, 5.5), (14, 20.9, 3.0)):
        p.append(part(s.box(a0, a1, -0.6, 6.9), 0, top))
    # The Archduke Albrecht monument on the bastion.
    p.append(part(s.circle(-21.5, -11.5, 3.2, 16), 9.0, 13.5))
    p.append(part(s.box(-23.3, -19.7, -12.3, -10.7), 13.5, 18.5))
    # The Soravia Wing: a blade over the entrance, thin by the palace's west corner, widening and rising to the east.
    def south(o):
        return -1.3 + (o + 32.6) * (-19.8 / 44.6)

    def north(o):
        return -1.0 if o < -18.3 else -1.0 + (o + 18.3) * (-10.0 / 33.5)
    cuts = [-32.6, -20.0, -7.0, 4.0, 15.2]
    for i in range(4):
        o0, o1 = cuts[i], cuts[i + 1]
        base = 12.8 + 0.6 * i
        p.append(part(s.ring([(north(o0), o0), (north(o1), o1), (south(o1), o1), (south(o0), o0)]), base, base + 1.2))
    # Its mark: the palace with its roof and balustrade, the wing, and the bastion with its niches and fountain.
    mark = ['....######.',
            '...########',
            '...#.#.#.##',
            '.#.########',
            '###########',
            '.#.#.#.#.#.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Albertinaplatz by the Opera, looking north-north-west at the bastion and the palace's south-east front.
    return {'o': [PALACE, BASTION, TERRACE, ESCALATOR], 'p': p, 'v': 340, 'g': mark}
