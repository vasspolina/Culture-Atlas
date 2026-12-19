"""Rahmi M. Koç Museum, Hasköy, on the north shore of the Golden Horn (opened 1994; dockyard section 2001).

The museum fills two historic sites on either side of Hasköy Caddesi. Inland of the road stands the Lengerhane, the
anchor and chain foundry of Ahmed III (1703-1730), built on Byzantine foundations, restored under Selim III, gutted
by a roof fire (1984 in one account, 1990 in another) and restored by the Koç Foundation before the museum opened in
1994 (now the Mustafa V. Koç Building). On the shore across the
road is the Hasköy dockyard, which Şirket-i Hayriye founded in 1861 to repair its ferries: long tiled sheds round a
court that is now roofed with a white membrane, with tent-roofed halls beside it on the quay.

Sources: the dates in the museum's Wikipedia articles (English and Turkish); the Lengerhane from Wikimedia Commons
("RMK Lengerhane - panoramio.jpg", "Istanbul Rahmi M. Koç Museum MVK Building Bus stop is in front 2015 6183.jpg",
"Lengerhane 2022-06-05 13.31.37 1792998878.jpg"): a brick-and-stone block of two tall storeys, four bays to the road,
a plain cornice, square drums with small domes at its corners; Esri satellite imagery for its roof of twelve small
domes in four rows of three, and for the dockyard's layout; photographs from the water ("Istanbul asv2021-11
img14-17 Rahmi Koç Museum.jpg"), in which the dockyard sheds stay lower than the moored ferry's upper deck.
OpenStreetMap's outlines of the dockyard sheds and the court (ways 227308545 and 988346544) and of the tent hall
(227308549, 227308558) fit the imagery and are kept; its outline of the Lengerhane (way 321515438) is a tangle of
strips, so the block is placed from the imagery (about 25.5 by 21.5 m). No heights are published: the Lengerhane's
cornice (13 m) is measured against its door and the cars in the 2022 photograph, the drums and domes from the
panoramio photograph; the dockyard heights are estimates from the photographs from the water and the shadows in the imagery.

`along` runs south-east down Hasköy Caddesi, `out` square to it towards the water; the frame's origin is the record's
pin, which stands in the dockyard's car park by the airliner, between the tent hall and the quay. The Lengerhane lies
at out -126 to -104 (its road front at -104), the dockyard from out -88 (on the road) to 64 (on the water).
"""


def draw(h):
    s = h.site(135)
    part = h.part
    p = []

    # The Lengerhane: the block, its cornice at 13 m.
    a0, a1, o0, o1 = -7.0, 18.5, -125.8, -104.3
    p.append(part(s.box(a0, a1, o0, o1), 0, 13.0))
    # Its roof of small domes, four along the road and three deep; at the corners they stand on square drums.
    ba, bo = (a1 - a0) / 4, (o1 - o0) / 3
    for i in range(4):
        for j in range(3):
            ca, co = a0 + ba * (i + 0.5), o0 + bo * (j + 0.5)
            if i in (0, 3) and j in (0, 2):
                p.append(part(s.box(ca - 2.6, ca + 2.6, co - 2.6, co + 2.6), 13.0, 15.8))
                p.append(part(s.circle(ca, co, 2.3, 24), 15.8, 18.2, 2.4, 'dome'))
            else:
                p.append(part(s.circle(ca, co, 2.8, 24), 13.0, 13.8))
                p.append(part(s.circle(ca, co, 2.8, 24), 13.8, 16.4, 2.6, 'dome'))

    # The dockyard. The court, roofed with a white membrane in long pitched bays, over the sheds round it.
    court = [(47.6, 16.0), (92.4, 17.2), (92.1, -46.9), (39.5, -48.6), (43.1, -21.5), (45.7, -21.2), (47.1, -2.9), (46.3, 3.2)]
    p.append(part(s.ring(court), 0, 12.5, 3.0, 'gabled'))
    # The tiled shed on its north-west side, running from the road to the quay.
    p.append(part(s.ring([(29.6, -72.0), (40.0, -72.0), (48.4, 26.0), (37.1, 27.6)]), 0, 10.5, 3.5, 'gabled'))
    # On the road: a tiled range along Hasköy Caddesi and the flat-roofed hall behind it, against the court.
    p.append(part(s.ring([(38.2, -76.5), (42.3, -87.7), (102.2, -71.3), (101.0, -62.0), (40.0, -70.0)]), 0, 11.0, 3.5, 'gabled'))
    p.append(part(s.ring([(40.0, -70.0), (101.0, -62.0), (92.1, -46.9), (39.5, -48.6)]), 0, 9.0))
    # The long shed on its south-east side, tiled as far as the court's end, then flat-roofed down to the water.
    p.append(part(s.ring([(92.1, -62.0), (101.0, -62.0), (104.6, 27.0), (92.4, 27.0)]), 0, 10.5, 3.5, 'gabled'))
    p.append(part(s.ring([(92.4, 27.0), (104.6, 27.0), (105.9, 64.1), (92.7, 64.2)]), 0, 7.0))

    # On the quay north-west of the court: the hall under a grid of white tent roofs, and a small one beside it.
    tent = [(3.3, -51.6), (25.2, -54.0), (30.7, -4.0), (8.8, -1.6)]
    p.append(part(s.ring(tent), 0, 7.5, 2.0, 'hipped'))
    p.append(part(s.ring([(-30.3, -22.6), (-11.8, -21.3), (-13.0, -4.0), (-31.5, -5.2)]), 0, 6.5, 2.0, 'pyramidal'))

    dock = [(38.2, -76.5), (42.3, -87.7), (102.2, -71.3), (105.9, 64.1), (92.7, 64.2), (92.4, 17.2), (47.6, 16.0),
            (48.6, 26.2), (37.1, 27.6), (30.1, -54.3), (29.3, -60.6), (32.3, -69.7), (34.3, -69.0)]
    outline = [s.box(a0, a1, o0, o1), s.ring(dock), s.ring(tent),
               s.ring([(-30.3, -22.6), (-11.8, -21.3), (-13.0, -4.0), (-31.5, -5.2)])]
    # Its mark: the Lengerhane's road front, the domes on their corner drums above the cornice and arched windows.
    mark = ['..#.....#..',
            '.###.#.###.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Golden Horn: the camera looks north-east over the dockyard to the Lengerhane's front.
    return {'o': outline, 'p': p, 'v': 45, 'g': mark}
