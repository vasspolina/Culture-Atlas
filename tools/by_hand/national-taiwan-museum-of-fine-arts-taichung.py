"""National Taiwan Museum of Fine Arts (國立臺灣美術館), No. 2, Section 1, Wuquan West Road, Taichung (competition won in
1981 by Taiyue Architects, Kuo Chi-yi; opened 26 June 1988; damaged in the 1999 earthquake and reworked by Chang
Che-fu Architects from 2001; reopened 3 July 2004).

A long east-west building, two floors below ground and three above (Chinese Wikipedia; 49,604 m2 of floor), clad in
grey-buff split stone. The west block is the big closed stone box known from the entrance plaza: its south face
carries the museum's name over a glass-canopied colonnade, with a sunken garden in front and an elevated walkway
running south from its east end to the plaza. East of it the building breaks into lower volumes round a sunken
court with a broad flight of steps, a teal glass block, a round glass drum and a stone-walled block to the north-east.

Sources: OpenStreetMap way 240137720 (name tag 國立臺灣美術館, wikidata Q10927014; outline only, no heights), which
matches the Esri World Imagery aerial to within about 7 m (the aerial sits east of it); positions are taken from
that outline. Roof layout from the aerial (z18 and z19 tiles): the west block's two skylit roof volumes, the lower
north strip in its shadow, the light lower roofs and skylight strips of the east half, the narrow tall shaft beside
the north-east block. Photographs seen on Wikimedia Commons: "National Taiwan Museum of Fine Arts 20150510",
"20170122", "國立台灣美術館外觀 20091115", "國立台灣美術館正面廣場全景" (from the walkway, along the south face),
"Ntmofa.JPG" (from the south-west lawn), "NTMoFA-1" (the sunken court, steps, drum and glass block), "國立台灣美術館
雕塑園區全景" and "國美館空中走廊". Published: floors, floor area, dates. Estimated: every height (no figure found):
the west block at 20 m from counting the facade against its colonnade bays, its skylit roof volumes 4 m higher, the
rest from the photographs relative to it. The drum's place is read from a round roof on the aerial beside the
walkway; the sunken court's level change is not drawn.

Frame: h.site(0) at the record's pin (inside the west block): `along` runs north, `out` runs east, in metres.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    def ring(pts):            # (east, north) pairs
        return s.ring([(n, e) for e, n in pts])

    p = []
    # West block: the stone box of the entrance front, and the lower strip on its north side.
    p.append(part(box(-88.9, 18.5, -47.0, 20.7), 0, 20))
    p.append(part(box(-61.7, 13.7, 20.7, 48.2), 0, 11))
    # Its two raised skylit roof volumes, and the paved light-well roof between them.
    p.append(part(box(-86.0, -55.0, -27.0, 11.0), 20, 24))
    p.append(part(box(-27.0, 4.0, -22.0, 19.0), 20, 24))
    p.append(part(box(-50.0, -28.0, -19.0, 8.0), 20, 21.5))
    # The link east of it and the elevated walkway that runs south over the sunken garden to the plaza.
    p.append(part(box(18.5, 30.9, -47.0, -12.9), 0, 9))
    p.append(part(box(18.5, 30.9, -62.8, -47.0), 5.5, 8))
    for n in (-61.5, -54.5):
        p.append(part(box(23.5, 25.9, n, n + 1.2), 0, 5.5))
    # East half: lower volumes round the sunken court.
    p.append(part(ring([(13.7, -12.9), (30.2, -12.9), (60.3, -3.7), (60.3, 31.6), (13.7, 31.6)]), 0, 14))
    p.append(part(ring([(35.8, 31.6), (64.9, 31.6), (64.9, 48.9), (48.8, 48.8), (48.9, 41.8), (35.7, 41.8)]), 0, 14))
    p.append(part(box(60.3, 88.7, -3.7, 48.9), 0, 12))
    p.append(part(box(83.0, 92.0, -3.3, 30.0), 0, 13.5))          # the teal glass block
    p.append(part(s.circle(-38.0, 34.0, 5.5, 28), 0, 8))           # the round glass drum by the steps
    # The stone-walled block to the north-east, and the tall shaft at its west end.
    p.append(part(ring([(64.8, 48.9), (88.7, 48.9), (88.7, 13.7), (119.9, 14.1), (120.0, 30.4), (141.0, 30.3),
                        (140.8, 51.0), (117.1, 50.8), (117.0, 65.6), (64.8, 65.2)]), 0, 17))
    p.append(part(box(65.5, 71.0, 44.0, 62.0), 0, 22))
    # Low skylit wing to the south-east.
    p.append(part(ring([(120.0, 3.4), (147.6, 3.8), (147.3, 30.4), (120.0, 30.4)]), 0, 10))

    outline = ring([(-88.9, -46.9), (-88.9, 20.7), (-61.7, 20.6), (-61.7, 48.2), (13.7, 48.2), (13.7, 31.5),
                    (35.8, 31.6), (35.7, 41.8), (48.9, 41.8), (48.8, 48.8), (64.9, 48.9), (64.8, 65.2),
                    (117.0, 65.6), (117.1, 50.8), (140.8, 51.0), (141.0, 30.3), (147.3, 30.4), (147.6, 3.8),
                    (120.0, 3.4), (119.9, 14.1), (88.7, 13.7), (89.0, -3.3), (60.3, -3.7), (30.2, -12.9),
                    (30.9, -62.7), (18.5, -62.8), (18.5, -47.0)])
    # Its mark: the long stone front, a window, the canopy over the colonnade, the walkway going off to the right.
    mark = ['#########..',
            '#########..',
            '#########..',
            '######..#..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the entrance plaza to the south-south-west, looking at the named south front.
    return {'o': [outline], 'p': p, 'v': 15, 'g': mark}
