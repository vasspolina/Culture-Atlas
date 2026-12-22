"""State Russian Museum, St Petersburg: the Mikhailovsky Palace (Carlo Rossi, 1819 to 1825), its west wing (Rossi wing)
and the Benois wing (Leonty Benois and Sergei Ovsyannikov, designed 1910 to 1912, built 1914 to 1919).

OpenStreetMap has no heights here beyond "2 levels". It maps the museum as one multipolygon ("Русский музей",
relation 2614475) made of three buildings that join: the palace (relation 1502547, with two light wells), the west
wing that closes the forecourt on its west side (relation 54363, round a court), and the Benois wing beyond it toward
the Griboyedov Canal (relation 2614477, round four courts). Those outlines are kept here, read off the map in metres
to about 1 m. Published (Russian Wikipedia): the main facade faces south on Arts Square, about 105 m long, set back
behind a forecourt closed by a cast-iron railing, with an eight-column Corinthian portico on an arcade under a
pediment; the garden facade to the north has a central loggia and no strong corner projections. Estimated from the
facade proportions (rusticated ground floor and a two-storey order): palace cornice 20 m, portico pediment to 25.5 m,
low hipped roof over the main block to 23.5 m; west wing 15 m; Benois wing 21 m.

`along` runs north-north-east (bearing 12.9), from the Arts Square facade (along = -13 to -5) to the garden facade
(along = 40 to 48); `out` runs east-south-east, so the west wing and the Benois wing lie at negative `out`.
"""


def draw(h):
    s = h.site(12.9, 59.9386, 30.3322)

    def r(pts):
        return s.ring(pts[:-1] if pts[0] == pts[-1] else pts)

    palace = [(-13, -53), (8, -52), (40, -52), (40, -20), (48, -20), (48, 4), (47, 29), (39, 29), (39, 59),
              (-13, 59), (-13, 40), (-5, 40), (-5, 18), (-12, 18), (-12, -12), (-5, -12), (-5, -33), (-13, -33)]
    palace_wells = [[(15, 28), (8, 28), (8, 40), (15, 40)], [(18, -38), (11, -38), (10, -26), (18, -26)]]
    wing = [(-8, -119), (-75, -119), (-75, -104), (-73, -104), (-73, -70), (-76, -70), (-76, -57), (-74, -57),
            (-74, -53), (-13, -53), (8, -52), (8, -60), (11, -60), (11, -111), (8, -111), (8, -119)]
    wing_court = [(-56, -69), (-56, -103), (-12, -103), (-12, -68)]
    benois = [(-8, -119), (-8, -138), (-57, -138), (-57, -132), (-68, -132), (-68, -138), (-75, -138), (-74, -220),
              (-32, -221), (8, -222), (8, -143), (3, -143), (3, -138), (1, -138), (1, -119)]
    benois_courts = [[(-9, -161), (-22, -161), (-22, -151), (-9, -151)], [(-40, -162), (-56, -161), (-56, -152), (-40, -152)],
                     [(-56, -206), (-56, -176), (-51, -176), (-51, -206)], [(-15, -206), (-15, -177), (-10, -177), (-9, -206)]]

    def body(outer, holes, top):
        return [[r(outer)] + [r(x) for x in holes], 0, top, 0, '', None, 0]

    p = [body(palace, palace_wells, 20.0), body(wing, [wing_court], 15.0), body(benois, benois_courts, 21.0)]
    # The palace's low hipped roof over the main block, between the corner projections.
    p.append(h.part(s.box(-5, 39, -33, 40), 20.0, 23.5, 3.5, 'hipped'))
    # The south portico: its pediment, the ridge running back into the building so the gable faces Arts Square.
    p.append(h.part(s.box(-12, 24, -11, 17), 20.0, 25.5, 5.5, 'gabled'))
    # The corner projections of the south front, a little higher at the attic.
    for o0, o1 in ((-53, -33), (40, 59)):
        p.append(h.part(s.box(-13, 6, o0, o1), 20.0, 22.0, 2.0, 'hipped'))
    # The Benois wing's roof, low and hipped over its canal block and its block on the palace side.
    p.append(h.part(s.box(-74, 8, -221, -207), 21.0, 23.0, 2.0, 'hipped'))
    p.append(h.part(s.box(-74, 8, -150, -139), 21.0, 23.0, 2.0, 'hipped'))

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
