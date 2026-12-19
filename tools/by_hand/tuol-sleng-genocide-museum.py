"""Tuol Sleng Genocide Museum (S-21), Street 113, Phnom Penh: the former Tuol Svay Prey high school, 1960s.

The school compound as a whole: four three-storey classroom blocks round a courtyard (A along the south, B and C along
the west, D along the north, the open side to Street 113 on the east) and, in the middle of the courtyard, the
one-storey red-tiled cross-shaped building the record's pin sits on (OpenStreetMap names it the museum; the ECCC calls
the main building Building E, where prisoners were registered and photographed). Sources: OpenStreetMap ways
91052349/58/59/52 (Buildings A-D, 3 levels) and 222235363 (the middle building) and 222235364 (the low link between B
and C), whose outlines the Esri World Imagery aerial confirms; the aerial also shows the red hipped roofs of the middle
building, the low grey roofs of the blocks and a low white-roofed annex at the east end of A and of D; the museum's and
the ECCC's pages for the names of the blocks. Published: the plan (from the mapped outlines) and three storeys. Estimated:
storeys of about 3.6 m, so eaves at 11 m and ridges at 13 m on the blocks; the middle building's walls at 4 m and
ridges at 6.8-7.6 m; the annexes and the link at 4-4.5 m. `along` runs north up the west side of the compound (B to C);
`out` runs east, towards Street 113; the frame is centred on the pin.
"""


def draw(h):
    s = h.site(358.8)
    part = h.part
    # OpenStreetMap's outlines, as metres east and north of the pin.
    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]
    block_a = ring([(-26.9, -66.8), (20.6, -65.7), (20.9, -76.5), (-26.6, -78.2)])
    block_b = ring([(-29.4, -10.2), (-19.6, -10.0), (-18.6, -58.0), (-28.4, -58.2)])
    block_c = ring([(-31.1, 55.1), (-20.6, 55.4), (-19.3, 7.7), (-29.8, 7.4)])
    block_d = ring([(-30.5, 75.0), (17.3, 76.3), (17.6, 65.7), (-30.2, 64.4)])
    link = ring([(-31.0, 5.7), (-21.4, 6.0), (-21.2, 0.0), (-30.8, -0.2)])
    middle = ring([(-0.9, 7.3), (-3.1, 7.2), (-3.3, 11.6), (5.9, 11.9), (6.1, 4.4), (16.7, 4.7), (20.7, 4.8), (20.9, -4.0),
                   (6.4, -4.4), (6.6, -11.4), (-0.4, -11.6), (-0.6, -1.9), (-1.9, -1.9), (-1.9, -4.6), (-11.4, -4.8),
                   (-20.6, -5.1), (-20.8, 3.7), (-11.5, 3.9), (-2.1, 4.2), (-2.0, 1.9), (-0.7, 1.9)])
    p = []
    # The four classroom blocks: three storeys with open corridors on the courtyard side, low hipped metal roofs.
    for b in (block_a, block_b, block_c, block_d):
        p.append(part(b, 0, 13.0, 2.0, 'hipped'))
    # The low white-roofed annexes at the street ends of A and D, seen on the aerial.
    p.append(part(s.box(-80.0, -68.0, 20.9, 30.0), 0, 4.5))
    p.append(part(s.box(65.0, 79.0, 17.6, 26.0), 0, 4.5))
    # The low link in the gap between B and C, which the middle building's west arm reaches.
    p.append(part(link, 0, 4.0))
    # The middle building: one storey under red tiles, a long north-south arm crossed by a west and an east wing.
    p.append(part(s.box(-11.5, 11.8, -1.5, 6.4), 0, 7.6, 3.6, 'hipped'))
    p.append(part(s.box(-4.9, 3.9, -20.7, -1.5), 0, 6.8, 2.8, 'hipped'))
    p.append(part(s.box(-4.3, 4.7, 6.4, 20.8), 0, 6.8, 2.8, 'hipped'))
    o = [block_a, block_b, block_c, block_d, link, middle,
         s.box(-80.0, -68.0, 20.9, 30.0), s.box(65.0, 79.0, 17.6, 26.0)]
    # Its mark: a block's courtyard front, three tiers of open corridors under a low roof.
    mark = ['...........',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.']
    # Seen from the courtyard, as visitors see it: the camera looks west at the fronts of B and C, the middle building before them.
    return {'o': o, 'p': p, 'v': 269, 'g': mark}
