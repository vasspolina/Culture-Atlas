"""State Russian Museum, St Petersburg: the Mikhailovsky Palace (Carlo Rossi, 1819 to 1825), its west wing (Rossi wing)
and the Benois wing (Leonty Benois and Sergei Ovsyannikov, built 1914 to 1919).

The plan is OpenStreetMap's, read off in metres to about 1 m: one multipolygon ("Русский музей", relation 2614475) of
three buildings that join: the palace (relation 1502547, with two light wells), the west wing that closes the
forecourt (relation 54363, round a court), and the Benois wing on the Griboyedov Canal (relation 2614477, round four
courts). A satellite picture agrees with it, but shows that what the map adds along the middle of the garden front is
the terrace with its steps: the palace itself is straight there, a loggia between two pedimented ends. The forms of the
roofs come from that picture and from an oblique aerial photograph over the garden.
No height is published. All are estimated from photographs, scaled by the mapped plan, to about 1 or 2 m, above the
forecourt: the palace's cornice 23.5 m, its balustrade 24.5 m, the portico's pediment 29 m, the attic behind it 27.5 m, the
west wing 11.5 m to its parapet, the Benois wing 13 m to the cornice and 17.5 m to its attic. The tops of the roofs
(palace 30.5 m and its lantern 32 m, Benois glass roofs 20.5 m) are rougher.

`along` runs north-north-east (bearing 12.9), from the Arts Square facade (along = -13 to -5) to the garden facade
(along = 39); `out` runs east-south-east, so the west wing and the Benois wing lie at negative `out`.
"""


def draw(h):
    s = h.site(12.9, 59.9386, 30.3322)

    def r(pts):
        return s.ring(pts[:-1] if pts[0] == pts[-1] else pts)

    palace = [(-13, -53), (8, -52), (40, -52), (40, -20), (39, 29), (39, 59),
              (-13, 59), (-13, 40), (-5, 40), (-5, 18), (-12, 18), (-12, -12), (-5, -12), (-5, -33), (-13, -33)]
    palace_wells = [[(15, 28), (8, 28), (8, 40), (15, 40)], [(18, -38), (11, -38), (10, -26), (18, -26)]]
    wing = [(-8, -119), (-75, -119), (-75, -104), (-73, -104), (-73, -70), (-76, -70), (-76, -57), (-74, -57),
            (-74, -53), (-13, -53), (8, -52), (8, -60), (11, -60), (11, -111), (8, -111), (8, -119)]
    wing_court = [(-56, -69), (-56, -103), (-12, -103), (-12, -68)]
    benois = [(-8, -119), (-8, -138), (-57, -138), (-57, -132), (-68, -132), (-68, -138), (-75, -138), (-74, -220),
              (-32, -221), (8, -222), (8, -143), (3, -143), (3, -138), (1, -138), (1, -119)]
    benois_courts = [[(-9, -161), (-22, -161), (-22, -151), (-9, -151)], [(-40, -162), (-56, -161), (-56, -152), (-40, -152)],
                     [(-56, -206), (-56, -176), (-51, -176), (-51, -206)], [(-15, -206), (-15, -177), (-10, -177), (-9, -206)]]

    def body(outer, holes, top, base=0):
        return [[r(outer)] + [r(x) for x in holes], base, top, 0, '', None, 0]

    def roof(a0, a1, o0, o1, base, top, shape='hipped', across=0):
        return [[s.box(a0, a1, o0, o1)], base, top, round(top - base, 1), shape, None, across]

    p = [body(palace, palace_wells, 24.5), body(wing, [wing_court], 11.5), body(benois, benois_courts, 13.0)]
    # The terrace before the loggia on the garden side.
    p.append(h.part(s.box(40, 48, -20, 29), 0, 2.0))
    # The south portico's pediment, and the attic behind it.
    p.append(roof(-13, -5, -13, 19, 23.5, 29.0, 'gabled', 1))
    p.append(h.part(s.box(-7, -2, -12, 18), 24.5, 27.5))
    # The smaller pediments at the two ends of the garden front.
    for o0, o1 in ((-48, -27), (33, 54)):
        p.append(roof(36, 41, o0, o1, 23.5, 27.5, 'gabled', 1))
    # The raised roof over the middle of the palace, and its glazed lantern.
    p.append(roof(-2, 36, -11, 17, 24.5, 30.5, 'mansard'))
    p.append(h.part(s.box(9, 21, -4, 10), 30.5, 32.0, 1.0, 'hipped'))
    # The roofs over the two ends, and those between them and the middle, round the light wells.
    p.append(roof(-11, 37, -51, -39, 24.5, 28.0))
    p.append(roof(-11, 37, 41, 57, 24.5, 28.0))
    for o0, o1 in ((-45, -11), (17, 49)):
        p.append(roof(-4, 7.5, o0, o1, 24.5, 26.5))
        p.append(roof(19, 36, o0, o1, 24.5, 26.5))
    # The west wing's low roofs, four runs round its court.
    for a0, a1, o0, o1 in ((-73, 8, -67.5, -54), (-73, 7, -118, -103.5), (-73, -57, -118, -54), (-11.5, 8, -118, -54)):
        p.append(roof(a0, a1, o0, o1, 11.5, 12.8))
    # The Benois wing's attic, set back from the cornice, over the four outer ranges, and the lower roofs inside them.
    for a0, a1, o0, o1 in ((-73, 7, -220, -207), (-73, 7, -150, -140), (-73, -57, -220, -140), (-8, 7, -220, -140)):
        p.append(h.part(s.box(a0, a1, o0, o1), 13.0, 17.5))
        # The glass roofs over the ranges.
        p.append(roof(a0 + 1, a1 - 1, o0 + 1, o1 - 1, 17.5, 20.5))
    p.append(body([(-57, -207), (-57, -150), (-8, -150), (-8, -207)], benois_courts, 16.0, 13.0))
    # The hall in the middle, under five ridges of glass.
    for k in range(5):
        p.append(roof(-46, -18, -203 + 5 * k, -198 + 5 * k, 16.0, 18.5, 'gabled'))

    museum = [(-8, -119), (-75, -119), (-75, -104), (-73, -104), (-73, -70), (-76, -70), (-76, -57), (-74, -57),
              (-74, -53), (-13, -53), (-13, -33), (-5, -33), (-5, -12), (-12, -12), (-12, 18), (-5, 18), (-5, 40),
              (-13, 40), (-13, 59), (39, 59), (39, 29), (47, 29), (48, 4), (48, -20), (40, -20), (40, -52), (8, -52),
              (8, -60), (11, -60), (11, -111), (8, -111), (8, -119), (1, -119), (1, -138), (3, -138), (3, -143),
              (8, -143), (8, -222), (-32, -221), (-74, -220), (-75, -138), (-68, -138), (-68, -132), (-57, -132),
              (-57, -138), (-8, -138)]
    outline = [r(museum)] + [r(x) for x in palace_wells + [wing_court] + benois_courts]
    # Its mark: the palace front with the pedimented portico on its arcade.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '###.#.#.###']
    # Seen from Arts Square, looking north-north-east at the portico.
    return {'o': outline, 'p': p, 'v': 13, 'g': mark}
