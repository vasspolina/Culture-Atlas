"""The Hunt Museum, Limerick: the old Custom House on the Shannon (Davis Ducart, 1765-69; a museum since 1997).

Sources: the National Inventory of Architectural Heritage, no. 21513013 (architect, dates, description and photographs of
the river front, the Rutland Street front, both arcades and the 1996 block); OpenStreetMap's outline of the house with its
south wing and of the north wing; Esri's aerial view for the roofs.
Measured: the plan (OpenStreetMap, 23.9 m of river front, 16.6 m deep). No height is published. Read off the square-on
photograph of the river front, scaled by that width: the string course and arcades 5.2 m, the main cornice 13 m, the
cornice of the three middle bays 13.8 m, chimneys about 18 m. Estimated: the height of the roof, and the heights and roofs of
the range behind the south arcade and the 1996 block on the street (two storeys, 8.2 m).
`along` runs up the river front from south to north (bearing 13); `out` runs from the river front back to Rutland Street.
"""


def draw(h):
    s = h.site(13.05, h.pin[0] - 4.1 / 111320, h.pin[1] - 5.1 / 67527.0)     # the south-west corner of the house
    part = h.part
    L, W = 23.9, 16.6
    m = L / 2
    p = []
    bay = 6.3                                                                 # half the three middle bays
    arch = (-4.0, 0, 4.0)
    p.append(part(s.box(0, L, 2.6, W), 0, 5.2))                               # the ground floor, rusticated
    p.append(part(s.box(0, m - bay, 0, 2.6), 0, 5.2))
    p.append(part(s.box(m + bay, L, 0, 2.6), 0, 5.2))
    e = [m - bay] + [m + a + d for a in arch for d in (-1.3, 1.3)] + [m + bay]
    for i in range(0, 8, 2):
        p.append(part(s.box(e[i], e[i + 1], -0.6, 2.6), 0, 4.3))              # the piers of its three arches
    p.append(part(s.box(m - bay, m + bay, -0.6, 2.6), 4.3, 5.2))
    p.append(part(s.box(0, L, 0, W), 5.2, 12.4))                              # the two upper floors
    p.append(part(s.box(m - bay, m + bay, -0.5, 0), 5.2, 12.6))
    for a in (-5.8, -2.0, 2.0, 5.8):
        p.append(part(s.box(m + a - 0.45, m + a + 0.45, -0.9, -0.5), 5.2, 12.6))   # the four pilasters
    p.append(part(s.box(-0.4, L + 0.4, -0.4, W + 0.4), 12.4, 13.0))           # the cornice
    p.append(part(s.box(m - bay - 0.4, m + bay + 0.4, -1.3, 1.2), 12.6, 13.8))
    p.append(part(s.box(0.5, L - 0.5, 0.6, W - 0.5), 13.0, 15.4, 2.4, 'mansard'))  # hipped slates round a flat middle
    for a in (-3.0, 3.0):
        for o in (6.2, 10.4):
            p.append(part(s.box(m + a - 0.6, m + a + 0.6, o - 0.9, o + 0.9), 15.4, 18.0))
    # the arcades, five arches each, either side of the river front
    def arcade(a0, a1, o):
        w = (a1 - a0) / 5
        for i in range(6):
            p.append(part(s.box(max(a0, a0 + i * w - 0.4), min(a1, a0 + i * w + 0.4), o, o + 1.0), 0, 4.4))
        p.append(part(s.box(a0, a1, o, o + 1.0), 4.4, 5.2))
        p.append(part(s.box(a0, a1, o + 1.0, o + 4.6), 0, 4.8))
    arcade(-12.8, 0, 0.6)
    arcade(L, L + 15.6, 1.6)
    p.append(part(s.box(-12.8, 0, 3.6, 11.4), 0, 8.4, 2.6, 'hipped'))         # the range behind the south arcade
    sb = s.box(-17.8, -0.2, 11.4, 26.2)
    p.append(part(sb, 0, 8.2))                                                # the 1996 block on Rutland Street
    p.append(part(s.box(-17.2, -0.8, 12.0, 25.6), 8.2, 10.0, 1.8, 'hipped'))
    p.append(part(s.box(L, L + 15.6, 4.2, 10.6), 0, 7.2, 2.6, 'hipped'))      # the range behind the north arcade
    p.append(part(s.box(L + 9.6, L + 14.9, 10.6, 15.4), 0, 6.2, 1.8, 'hipped'))
    p.append(part(s.box(L + 9.0, L + 10.2, 7.2, 9.6), 6.0, 9.0))
    house = [(0, 0), (L, 0), (L, 1.6), (L + 15.6, 1.6), (L + 15.6, 10.0), (L + 14.9, 15.4), (L + 9.6, 15.4), (L + 9.6, 10.6), (L, 10.6), (L, W), (-0.2, W), (-0.2, 26.2), (-17.8, 26.2), (-17.8, 11.4), (-12.8, 11.4), (-12.8, 0.6), (0, 0.6)]
    mark = ['...#...#...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(house)], 'p': p, 'v': 103, 'g': mark}
