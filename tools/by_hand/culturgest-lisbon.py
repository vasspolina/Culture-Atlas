"""Culturgest, in the head office of Caixa Geral de Depósitos, Avenida João XXI 63 / Rua do Arco do Cego 50, Lisbon
(Arsénio Raposo Cordeiro with Lusotecna; competition 1984, first stone 1987, opened 1993).

Culturgest has no building of its own: it occupies the west end of the CGD head office, behind the half-round terrace
on Rua do Arco do Cego where the pin (OpenStreetMap's Culturgest node) stands. So the whole CGD block is drawn, as
OpenStreetMap outlines it (relation 5742899, "Campus XXI", architect Arsénio Cordeiro: the block, its two courts, the
dome as a building part). No other drawing in tools/by_hand covers it.

Sources: CGD's own pages (three blocks; floors -6 to 9, so ten storeys above the street), Esri World Imagery at
zoom 18 and 19, and photographs on Wikimedia Commons: from the corner of Avenida João XXI and Rua do Arco do Cego
("Lisboa Lisbon headquarter Caixa Geral dos Depositos.jpg": the dome before the colonnade, the fluted tower behind
the curved podium), from across Avenida João XXI ("Bankgebäude (45497733782).jpg"), from the south-west ("Lisbon,
Portugal - panoramio (86).jpg"), the south front with the old chimney, and the dome pavilion close up. The aerial
shows a slate mansard around two square courts, and at each end of it a pair of fluted towers with crowns of fins,
a glazed vault between each pair, and terraces stepping down to Rua do Arco do Cego.

Published: the outline, the courts and the dome's place and width (OpenStreetMap); ten storeys above ground (CGD).
Estimated from the photographs and the aerial: the arcaded base to 8 m, the colonnade block to its cornice at 31 m
and its mansard to 40 m (storeys of about 4 m), the towers to 45 m with a crown of fins to 47.5 m, the vaults to
24 m, the dome pavilion to 22 m, the slate block's extent (along 27 to 174, out -31 to 32.5, measured on the aerial
and set between the courts) and the towers' places (from their crowns on the aerial, corrected for the image's lean,
and the notch of the outline at out 30.4).

`along` runs east-north-east (bearing 70) along Avenida João XXI and Rua Brito Aranha, from Rua do Arco do Cego
(the west end, along about -20) to Rua Cidade de Bucareste (along about 200); `out` runs south-south-east, from the
north front on Avenida João XXI (out -40.5) to the south front on Rua Brito Aranha (out 41). The pin is at 0, 0.
"""


def draw(h):
    s = h.site(70, 38.740949, -9.142605)
    part = h.part
    # The ground the block covers, as OpenStreetMap outlines it, in metres along and out; and its two courts.
    outline = s.ring([
        (29.6, -68.7), (33.0, -68.2), (35.8, -67.1), (37.3, -68.8), (42.1, -68.8), (42.2, -63.8), (40.6, -62.2),
        (41.5, -60.0), (42.2, -56.7), (42.1, -54.1), (40.5, -49.7), (42.1, -48.4), (42.1, -43.3), (37.4, -43.4),
        (36.1, -45.1), (33.0, -43.8), (29.4, -43.3), (29.4, -40.6), (183.6, -40.5), (183.7, -29.3), (201.1, -29.4),
        (201.2, -15.5), (199.7, -15.3), (199.8, 16.1), (201.6, 16.1), (201.5, 29.7), (184.6, 29.9), (184.4, 41.4),
        (112.4, 40.9), (112.4, 46.8), (107.2, 47.0), (107.2, 55.6), (111.7, 55.7), (111.7, 62.2), (89.6, 62.0),
        (89.7, 55.5), (93.7, 55.5), (93.7, 46.9), (88.9, 46.9), (88.8, 41.0), (17.1, 41.5), (17.2, 30.4), (3.4, 30.4),
        (3.5, 41.3), (-17.8, 41.4), (-19.5, 12.8), (-13.8, 9.9), (-10.6, 5.4), (-9.6, -0.9), (-11.6, -6.8),
        (-15.7, -10.3), (-21.3, -11.6), (-26.0, -70.2), (-25.9, -74.1), (-25.0, -76.6), (-23.7, -78.0),
        (-21.7, -79.1), (-19.5, -79.5), (29.6, -79.8)])
    court_w = s.box(46.2, 69.2, -10.6, 12.3)
    court_e = s.box(131.0, 154.0, -10.5, 12.2)
    p = []
    # The arcaded base and the podium with its gardens and terraces: the whole outline, open at the courts.
    p.append([[outline, court_w, court_e], 0, 8.0, 0, '', None, 0])
    # The colonnade block, set back from the base on the south front, to its cornice, around the courts.
    body = s.box(27, 174, -31, 32.5)
    p.append([[body, court_w, court_e], 8.0, 31.0, 0, '', None, 0])
    # Its slate mansard, in strips around the two courts; between the courts a lower glazed roof.
    for a0, a1, o0, o1 in ((27, 174, -31, -10.6), (27, 174, 12.3, 32.5), (27, 46.2, -10.6, 12.3), (154, 174, -10.6, 12.3)):
        p.append(part(s.box(a0, a1, o0, o1), 31.0, 40.0, 9.0, 'mansard'))
    p.append(part(s.box(69.2, 131.0, -10.6, 12.3), 31.0, 37.0, 6.0, 'gabled'))
    # The four fluted towers, a pair at each end, each with its crown of fins.
    for a0, a1, o0, o1 in ((-1, 21, -31, -12), (-1, 21, 12, 30.4), (180, 201, -29.3, -10), (180, 201, 10, 29.7)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 45.0))
        p.append(part(s.box(a0 + 1.5, a1 - 1.5, o0 + 1.5, o1 - 1.5), 45.0, 47.5))
    # Between each pair, the glazed vault over the passage into the building.
    p.append(part(s.box(-1, 27, -12, 12), 0, 24.0, 6.0, 'round'))
    p.append(part(s.box(174, 201, -10, 10), 0, 24.0, 6.0, 'round'))
    # In front of the west towers, the fluted blocks that step down to Rua do Arco do Cego.
    for o0, o1 in ((-31, -12), (12, 30.4)):
        p.append(part(s.box(-10, -1, o0, o1), 0, 20.0))
        p.append(part(s.box(-17, -10, o0 + 1, o1 - 1), 0, 13.0))
    # The dome pavilion before the north front: a drum on the podium and its bronze dome.
    p.append(part(s.circle(29.5, -56.0, 12.6), 0, 12.0))
    p.append(part(s.circle(29.5, -56.0, 11.8), 12.0, 22.0, 10.0, 'dome'))
    # Its mark: the colonnade on its arcaded base between two fluted towers.
    mark = ['##.......##',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Avenida João XXI and Rua do Arco do Cego, as in the photograph most used of it: the
    # camera looks south-east at the dome, the north colonnade and the west towers that hold Culturgest.
    return {'o': [outline, court_w, court_e], 'p': p, 'v': 125, 'g': mark}
