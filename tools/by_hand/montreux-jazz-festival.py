"""Montreux Jazz Festival: its home, the Montreux Music & Convention Centre (2m2c), Avenue Claude-Nobs 5.

The festival (founded 1967) has no building of its own; the record's address, and the festival's two main stages, the
Auditorium Stravinski and the Miles Davis Hall, are in the 2m2c (opened 1973, enlarged several times, the Auditorium
Stravinski 1993). It was rebuilt inside from July 2023 to May 2026 by CCHE with BG Ingenieurs Conseils and Pragma
Partenaires, and reopened for the festival in July 2026. The press on that work (immobilier.ch) says the building kept
its size and volume (about 165,000 m3) and got new glazed facades; CCHE's rendering of the north view shows the
glass box at the northwest end on the avenue.

Sources: the heights and the plan are measured from swisstopo's surface model swissSURFACE3D (2025 flight, 0.5 m),
less the terrain model swissALTI3D, and checked against the 2018 flight (the same volumes within a metre or two);
the Picswiss photograph from the lakeside garden (the Stravinski's stepped roof) and the CCHE rendering. No heights are
published; every figure here is read from the surface model, rounded. OpenStreetMap now maps the centre only as
a construction site, with two building parts for the halls.

The ground falls about 7 m from Avenue Claude-Nobs (about 381 m) to the quay (about 375 m); heights are taken from the
avenue, so the lower floors that face the lake below the avenue are not drawn. `along` runs down the avenue from the
northwest end (along -86.5) to the southeast end (along 58), bearing 126.5; `out` runs from the avenue (out -27.5)
towards the lake (out 25).
"""


def draw(h):
    s = h.site(126.5, 46.43891, 6.90516)
    part = h.part
    p = []
    # The main block: the northwest end and the long front on the avenue, about 20 m above the street.
    p.append(part(s.box(-86.5, -17, -27.5, 24.5), 0, 20.0))
    # Low galleries on the lake side of the main block.
    p.append(part(s.box(-86.5, -59, 24.5, 27.5), 0, 12.0))
    p.append(part(s.box(-59, -20, 19, 25), 0, 14.0))
    # The Auditorium Stravinski: a hall wide in the middle, narrowing to both ends, rising above the main block,
    # with its top a further two metres up.
    p.append(part(s.ring([(-76, -9.5), (-71, -12.5), (-68, -16), (-64, -20), (-62, -22), (-42, -21.5), (-38, -19),
                          (-32, -16), (-26, -13), (-20, -9.5), (-11, -8.5), (-11, 8.5), (-17, 9.5), (-20, 14.5),
                          (-26, 15.5), (-36, 17), (-41, 20), (-44, 21.5), (-62, 21.5), (-65, 19), (-68, 15.5),
                          (-71, 13.5), (-76, 10)]), 20.0, 23.0))
    p.append(part(s.ring([(-63, -21), (-42, -21), (-38, -18), (-33, -15.5), (-28, -13.5), (-28, 13), (-34, 15),
                          (-38, 18), (-41, 19.5), (-44, 21), (-58, 21), (-61, 18.5), (-63, 15.5)]), 23.0, 25.0))
    # The stepped roof that falls towards the Miles Davis Hall, in tiers of about four metres.
    p.append(part(s.box(-17, -10, -25.5, 16.5), 0, 20.0))
    p.append(part(s.box(-10, -5, -24.5, 15), 0, 17.5))
    p.append(part(s.box(-5, 0, -24.5, 15), 0, 13.5))
    p.append(part(s.box(0, 6, -24, 17), 0, 11.5))
    p.append(part(s.box(-11, -6, -9, 9), 17.5, 22.0))
    p.append(part(s.box(-6, -1, -9, 9), 13.5, 19.0))
    p.append(part(s.box(-1, 4, -9, 9), 11.5, 15.0))
    # The Miles Davis Hall: a long low hall, its floor below the avenue, its flat roof about 7 m above the street.
    p.append(part(s.ring([(6, -21.5), (46, -21), (50, -17), (58, -14.5), (58, 15), (56, 22.5), (40, 22), (30, 19.5),
                          (6, 17.5)]), 0, 7.0))
    # On its roof: a raised band across the hall and a strip along the avenue.
    p.append(part(s.box(23, 27, -17, 17), 7.0, 11.5))
    p.append(part(s.box(28, 46, -22, -15), 7.0, 9.5))
    # The ground the building covers.
    o = s.ring([(-86.5, -27.5), (-17, -27.5), (-16, -25.5), (6, -24), (6, -21.5), (46, -21), (50, -17), (58, -14.5),
                (58, 15), (56, 22.5), (40, 22), (30, 19.5), (6, 17.5), (-11, 15.5), (-17, 17), (-20, 19), (-20, 25),
                (-59, 25), (-59, 27.5), (-86.5, 27.5)])
    # Its mark: the centre seen from the avenue, the Stravinski rising over the main block, the stepped roof falling
    # to the low hall.
    mark = ['...####....',
            '#########..',
            '##########.',
            '#.#.#.#####',
            '###########',
            '#.#.#.#####',
            '###########']
    # The camera stands at the north corner on the avenue, as in CCHE's rendering, looking south-southeast.
    return {'o': [o], 'p': p, 'v': 160, 'g': mark}
