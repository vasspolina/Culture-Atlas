"""Kunstnernes Hus, Wergelandsveien 17, Oslo (Gudolf Blakstad and Herman Munthe-Kaas, competition 1928, built 1929-30).

From the front views on Wikimedia Commons ("KH utvendig web.jpg", "Oslo, Kunstnernes Hus (2).JPG" and "(3).JPG",
"2019-08-23 Oslo 81 - Kunstnernes Hus.jpg", two 1930s postcards from the National Library), the corner view
"Artists house oslo.jpg", the architects' longitudinal and cross sections and the Wergelandsveien elevation (1:100 and
1:50, Nasjonalmuseet NMK.2006.0129.001-.003, read off by scale) and an Esri aerial: a closed brick box over a glazed
band and a cantilevered canopy, raised on a terrace with a central flight of steps, and two long glass roof lanterns
running from front to back. The footprint is OpenStreetMap's (way 116409744), which agrees with the sections: the
gallery block 23.3 m wide and about 33 m deep, a lower rear wing to 43.6 m with a stair bump. Heights read from the
sections and checked against the front photographs (estimates within about half a metre): parapet 15.4 m, canopy
4.6-5.0 m projecting 4 m, terrace 1.7 m; the lanterns about 5.9 m wide at the base, inset 1.9 m from the sides, from
1.8 m behind the facade to about 30 m, about 2 m above the parapet (the sections draw them taller; the photographs show
about 2 m); the rear wing about 13.7 m and the stair penthouse about 17.6 m. The middle roof structure drawn between
the lanterns in the cross section ("later built out") is not visible in any photograph and is left out.
`along` runs along the Wergelandsveien front from its southeast corner to its northwest corner (0 to 23.3); `out` runs
from the front into the building (the facade at out = 0, the rear at 42-43.6).
"""


def draw(h):
    s = h.site(309.495, 59.9193641, 10.7307622)
    part = h.part
    W = 23.3
    p = []
    # The gallery block: one closed box, glazed band and brick above alike, to the parapet.
    p.append(part(s.ring([(0, 0), (W, 0), (W, 34.1), (0, 32.7)]), 0, 15.4))
    # The two glass lanterns, front to back, their sides sloping in.
    for a0, a1 in ((1.9, 7.8), (15.5, 21.4)):
        p.append(part(s.box(a0, a1, 1.8, 30.0), 15.4, 16.9))
        p.append(part(s.box(a0 + 0.4, a1 - 0.4, 2.2, 29.6), 16.9, 17.4, 0.4, 'hipped'))
    # The lower rear wing, as OpenStreetMap outlines it, and the stair penthouse where it meets the block.
    p.append(part(s.ring([(1.9, 32.8), (W, 34.0), (24.3, 34.1), (24.3, 37.5), (21.3, 37.5), (21.3, 42.1), (13.6, 42.1),
                          (13.6, 43.6), (9.4, 43.6), (9.4, 42.0), (1.9, 42.0)]), 0, 13.7))
    p.append(part(s.box(9.4, 13.6, 31.8, 34.8), 13.7, 17.6))
    # The canopy over the ground floor, a thin slab a little wider than the box.
    p.append(part(s.box(-1.2, W + 1.2, -4.0, 0), 4.6, 5.0))
    # The terrace in front, on either side of the steps, and the steps down to the forecourt.
    st0, st1 = 8.4, 14.9
    p.append(part(s.box(-0.9, st0, -5.0, 0), 0, 1.7))
    p.append(part(s.box(st1, W + 0.9, -5.0, 0), 0, 1.7))
    for i, (o0, z) in enumerate(((-5.4, 0.45), (-4.3, 0.9), (-3.2, 1.3), (-2.1, 1.7))):
        p.append(part(s.box(st0 + 0.2 * i, st1 - 0.2 * i, o0, 0), 0, z))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = s.ring([(0, 0), (0, 32.7), (1.9, 32.7), (1.9, 42.0), (9.4, 42.0), (9.4, 43.6), (13.6, 43.6), (13.6, 42.1),
                (21.3, 42.1), (21.3, 37.5), (24.3, 37.5), (24.3, 34.1), (W, 34.1), (W, 0)])
    # Its mark: the Wergelandsveien front, the brick box with its tall window, the lanterns' ends above, the glazed band,
    # the canopy, and the terrace parted by the steps.
    mark = ['..##...##..',
            '.#########.',
            '.#########.',
            '.###...###.',
            '.###...###.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '..#.#.#.#..',
            '####...####',
            '###.....###']
    # Seen from the forecourt on Wergelandsveien: the front faces southwest, so the camera looks northeast.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
