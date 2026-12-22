"""Museum of Contemporary Art, Skopje, on the Kale hill (Wacław Kłyszewski, Jerzy Mokrzyński, Eugeniusz Wierzbicki,
the Polish "Tigers" group; built April 1969 to November 1970, a gift of the Polish state after the 1963 earthquake).

Sources: the museum's own page (msu.mk/building: three connected wings, about 5,000 m2); OpenStreetMap way 32887087
(the outline, kept as it is); Esri satellite imagery of the roof; Wikimedia Commons photographs ("Muzej na sovremenata
umetnost - Skopje (59)", the building seen low and white on the hilltop from below; "(10)", the glazed ground floor
set back under the upper band on round columns; "Contemporary Art Museum (North Macedonia) 2022 October" and "Museum
of Contemporary Art Skopje 1/2", the open court and the sloping glazed roof lights over the double-height hall).

The roof seen from above: a square southern block about 43 by 46 m (the published plan is not to hand; the size is the
mapped outline's) with an open court in the middle, a raised ring of sloping glazing round the court and a band of
roof lights near the outer edge; a narrower northern wing (offices, library, cinema) joined to it by a link. Every
height is estimated from the photographs (no figure is published): the southern block's upper band to about 10 m over
a glazed ground floor about 4 m high, the ring round the court to about 12.5 m, the northern wing about 9 m.

`along` runs east-north-east (bearing 79) with the south front, from the southern block's south-west corner; `out`
runs south-south-east, so the building lies at negative `out`: the southern block from out = -46 to 0, the northern
wing from about -81 to -55.
"""


def draw(h):
    s = h.site(79, 42.0035966, 21.4326883)
    part = h.part
    p = []
    A, O = 43.0, -46.0            # the southern block: along 0..43, out -46..0
    # Round columns carrying the band along the south front and down the sides.
    for a in (2.0, 10.0, 18.0, 26.0, 34.0, 41.0):
        p.append(part(s.circle(a, -1.0, 0.45, 12), 0, 4.2))
    for o in (-10.0, -20.0, -30.0, -40.0):
        p.append(part(s.circle(1.0, o, 0.45, 12), 0, 4.2))
        p.append(part(s.circle(A - 1.0, o, 0.45, 12), 0, 4.2))
    # The upper band: the white closed storey that reads as one long horizontal from the city.
    # Built as four sides round the court so the court stays open to the sky.
    c0, c1, d0, d1 = 17.0, 27.0, -28.0, -18.5     # the open court
    p.append(part(s.box(0, A, d1, 0), 4.2, 10.0))
    p.append(part(s.box(0, A, O, d0), 4.2, 10.0))
    p.append(part(s.box(0, c0, d0, d1), 4.2, 10.0))
    p.append(part(s.box(c1, A, d0, d1), 4.2, 10.0))
    # The glazed ground floor, set back 2 m under the band all round, in four pieces round the court.
    p.append(part(s.box(2.0, c0, O + 2.0, -2.0), 0, 4.2))
    p.append(part(s.box(c1, A - 2.0, O + 2.0, -2.0), 0, 4.2))
    p.append(part(s.box(c0, c1, d1, -2.0), 0, 4.2))
    p.append(part(s.box(c0, c1, O + 2.0, d0), 0, 4.2))
    # The band of roof lights near the outer edge: four low glazed lanterns.
    p.append(part(s.box(4.0, A - 4.0, -6.5, -4.0), 10.0, 11.0))
    p.append(part(s.box(4.0, A - 4.0, O + 4.0, O + 6.5), 10.0, 11.0))
    p.append(part(s.box(4.0, 6.5, O + 6.5, -6.5), 10.0, 11.0))
    p.append(part(s.box(A - 6.5, A - 4.0, O + 6.5, -6.5), 10.0, 11.0))
    # The raised ring round the court, whose sloping glazing lights the double-height hall.
    r0, r1, q0, q1 = 10.0, 33.0, -34.5, -11.5
    p.append(part(s.box(r0, r1, d1, q1), 10.0, 12.5, 1.5, 'skillion'))
    p.append(part(s.box(r0, r1, q0, d0), 10.0, 12.5, 1.5, 'skillion'))
    p.append(part(s.box(r0, c0, d0, d1), 10.0, 12.5, 1.5, 'skillion'))
    p.append(part(s.box(c1, r1, d0, d1), 10.0, 12.5, 1.5, 'skillion'))
    # The link between the blocks, lower than both.
    p.append(part(s.box(16.0, 37.0, -57.0, O), 0, 7.0))
    # The northern wing: offices, library and cinema, with a long roof light and a plant enclosure.
    p.append(part(s.ring([(-2.0, -81.0), (45.0, -78.5), (45.0, -55.0), (0.0, -57.0)]), 0, 9.0))
    p.append(part(s.box(16.0, 37.0, -68.0, -57.0), 0, 9.6))
    p.append(part(s.box(1.0, 20.0, -75.0, -73.5), 9.0, 9.8))
    p.append(part(s.box(29.0, 42.0, -77.0, -71.0), 9.0, 10.6))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[21.4324367, 42.0042803], [21.4330285, 42.0043806], [21.4330832, 42.0042456], [21.4330097, 42.0042325],
         [21.4330514, 42.0041044], [21.4330806, 42.0040765], [21.4331959, 42.0036733], [21.4326883, 42.0035966],
         [21.4325594, 42.0039964], [21.4327367, 42.0040431], [21.4327006, 42.0041665], [21.4324888, 42.0041272],
         [21.4324367, 42.0042803]]
    # Its mark: the long white band over the glazed, columned ground floor, the court's roof lights above.
    mark = ['...........',
            '...#####...',
            '.#########.',
            '###########',
            '###########',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the city side, as in the photographs from below the hill: the camera looks north-north-west at the south front.
    return {'o': [o], 'p': p, 'v': 349, 'g': mark}
