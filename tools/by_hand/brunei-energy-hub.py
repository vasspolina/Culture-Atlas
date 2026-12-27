"""Brunei Energy Hub Dermaga Diraja, Bandar Seri Begawan: the old Royal Customs building on the wharf.

A long two-storey building with a flat roof, from the 1950s, reopened as the hub in 2022 (Wikipedia). From a
photograph of the river front at night in December 2022 (Wikimedia Commons) and Esri World Imagery from above. The
outline, 94.4 x 12.4 m, is OpenStreetMap's (tagged two storeys, historic) and agrees with the aerial view, which also gives
the raised middle bay, the entrance block on the wharf and the glass canopy on the street side.
No height is published. The wings (7.4 m), the middle bay (9.0 m) and the entrance block (5.1 m, its glass room to 8.4 m) are
estimates, scaled from the doorway in the photograph taken as 2.7 m. The canopy to the street (3.6 m) is seen only from
above. Left out: the tents on the wharf, and the café and other small buildings east of it.
`along` runs east with the river front and `out` south towards the river, from the middle of the building.
"""


def draw(h):
    s = h.site(90.8, h.pin[0] + 13.2 / 111320, h.pin[1] - 11.4 / 110920)
    part = h.part
    L, D = 47.2, 6.2
    m0, m1 = -7.8, 6.8                 # the middle bay
    p = []
    for a0, a1 in ((-L, m0), (m1, L)):
        p.append(part(s.box(a0 + 0.6, a1, -D + 0.6, D - 0.8), 0, 7.1))
        p.append(part(s.box(a0, a1, -D, D), 7.1, 7.4))                       # the thin roof standing out
        p.append(part(s.box(a0 + 0.6, a1, D - 0.8, D - 0.5), 3.5, 4.4))      # the band between the storeys
        n = 8
        p += [part(s.box(a0 + 0.6 + (a1 - a0 - 1.0) * i / n, a0 + 1.0 + (a1 - a0 - 1.0) * i / n, D - 0.8, D - 0.3), 0, 7.1)
              for i in range(n + 1)]                                          # its piers
    p += [part(s.box(m0, m1, -D, D - 0.3), 0, 8.7), part(s.box(m0 - 0.4, m1 + 0.4, -D - 0.3, D + 0.2), 8.7, 9.0)]
    # The entrance block on the wharf: a wide slab over the doors, a glass room and its roof.
    b0, b1, e = -6.8, 6.2, D + 6.4
    p += [part(s.box(b0, b1, D - 0.3, e - 0.8), 0, 4.6),
          part(s.box(b0 - 0.6, b1 + 0.6, D - 0.3, e), 4.6, 5.1),
          part(s.box(b0 + 0.8, b1 - 0.6, D - 0.3, e - 1.4), 5.1, 8.1),
          part(s.box(b0, b1, D - 0.3, e - 0.3), 8.1, 8.4),
          part(s.box(b0 + 3.4, b1 - 0.2, e - 0.8, e + 0.3), 0, 4.2)]          # the lit frame round the door
    # The canopy on the street side.
    p.append(part(s.box(-12.4, 14.6, -D - 2.6, -D), 3.3, 3.6))
    o = [s.ring([(-L, -D), (L, -D), (L, D), (b1, D), (b1, e), (b0, e), (b0, D), (-L, D)])]
    # Its mark: the long two-storey front with the entrance block in the middle.
    mark = ['...#####...',
            '...#...#...',
            '####...####',
            '#.#.....#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#']
    # Seen from the wharf: the camera looks north, a little to the east.
    return {'o': o, 'p': p, 'v': 20, 'g': mark}
