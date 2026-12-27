"""MagnifiScience Centre, Railway Quarters, Karachi (Madiha Ghani of Shahab Ghani and Associates, begun 2019, opened 2021).

From two drone views from the northwest, a night view of the entrance front and a view from Karachi City railway station
(Wikimedia Commons, "MagnifiScience Centre Karachi.jpg", "MSC Karachi.jpg", "MSC building night.jpg", "MSC from Karachi
City Railway Station.jpg") and the Esri aerial. The plan is measured on the aerial: a roof of 35 by 52 m, brought back to
the ground by the lean of its walls there (OpenStreetMap's outline is some 8 m too long). The heights are estimated: the
centre has a ground floor and three more (Wikipedia), set here at 21 m, with the portal at 12.5 m from its share of the
front in the photographs. The slanting columns under the south end are drawn as steps, their number a guess.
`along` runs north up the entrance front from its south end, `out` runs east into the building; the front is at out = 0.
"""


def draw(h):
    s = h.site(353.8, h.pin[0] - 31.7 / 111320, h.pin[1] - 6.0 / 101020)
    part = h.part
    p = []
    top, eave = 21.0, 18.6
    # The north block, blank to the front, a glazed slot and a blue fin beside the entrance.
    p.append(part(s.box(39.5, 51.4, 0.5, 34.5), 0, eave))
    p.append(part(s.box(37.3, 39.5, 2.6, 34.5), 0, eave))
    p.append(part(s.box(36.5, 37.3, 0.5, 34.5), 0, eave))
    # The middle, set back: the hall behind the portal, a planted terrace above it, a glazed gallery at the top.
    p.append(part(s.box(24.2, 36.5, 2.8, 34.5), 0, 10.8))
    p.append(part(s.box(24.2, 36.5, 7.5, 34.5), 10.8, 15.0))
    p.append(part(s.box(24.2, 36.5, 2.8, 34.5), 14.0, eave))
    # The south wall-piers.
    p.append(part(s.box(21.5, 24.2, 0.5, 34.5), 0, eave))
    p.append(part(s.box(18.0, 21.5, 2.6, 34.5), 0, eave))
    p.append(part(s.box(14.5, 18.0, 0.5, 34.5), 0, eave))
    # The portal: a deep square frame standing 4 m in front, its glass set back in it.
    p.append(part(s.box(35.0, 36.6, -4.0, 2.8), 0, 12.5))
    p.append(part(s.box(24.1, 25.7, -4.0, 2.8), 0, 12.5))
    p.append(part(s.box(25.7, 35.0, -4.0, 2.8), 10.9, 12.5))
    p.append(part(s.box(25.7, 35.0, -2.2, 2.8), 0, 10.9))
    # The roof: one deep band all round, notched over the entrance and carried far out over the garden to the south.
    p.append(part(s.ring([(0, 0), (24.2, 0), (24.2, 2.3), (36.5, 2.3), (36.5, 0), (51.9, 0), (51.9, 35), (0, 35)]), eave, top))
    for o in (3.0, 12.5, 22.0, 31.5):
        for k in range(3):
            a = 6.5 - 2.0 * k
            p.append(part(s.box(a - 1.2, a + 1.2, o - 0.4, o + 0.4), 6.2 * k, 6.2 * (k + 1)))
    # The plant enclosure on the roof.
    p.append(part(s.box(15.5, 38.0, 14.5, 26.5), top, top + 3.0))
    o = [s.ring([(0, 0), (24.1, 0), (24.1, -4), (36.6, -4), (36.6, 0), (51.9, 0), (51.9, 35), (0, 35)])]
    # The front as in the photographs: the band over everything, the square portal, the overhang on its slanting columns.
    mark = ['###########',
            '###########',
            '###.....#..',
            '###.....#.#',
            '###.....#.#',
            '###.#####.#',
            '###.#...#.#',
            '###.#...##.',
            '###.#...##.']
    return {'o': o, 'p': p, 'v': 125, 'g': mark}
