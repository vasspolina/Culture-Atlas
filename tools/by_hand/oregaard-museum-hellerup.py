"""Oeregaard Museum, Hellerup: the whitewashed country house Joseph-Jacques Ramee designed for the merchant Johannes Soebotker,
1806-08, rebuilt as a museum in 1920-21 (Wikipedia; a local history booklet, slaegtsbibliotek.dk/2023/938341.pdf).

Seen in photographs: the garden front straight on across the lake (guidedanmark.org) and from the south-east (oregaard.dk); dated Esri
pictures of 2019 to 2026 for the roofs. A gabled middle of three storeys runs through the house from garden to forecourt; a lower wing
on each side, its copper roof rising from three sides to the middle's wall; an iron veranda on the garden; a small hipped side house to the north.
Measured: the plan, OpenStreetMap's outline. Estimated: heights, scaled on the garden front by its mapped length (wings 7.9 m at the eaves,
9.8 at the wall; middle 10.9 and 13.0; side house 5.2 and 7.0). No photograph of the forecourt side was found: its recess is from
the map, and any porch or steps there are missing.
Left out: chimneys, shutters, window heads, the ironwork of the veranda, the cafe terrace.

`along` runs south with the garden front (bearing 190.8); `out` runs west, away from the garden, to the forecourt.
"""


def draw(h):
    B = 190.8
    s = h.site(B, 55.7388, 12.5729)
    b, part = s.box, h.part
    a0, a1, m0, m1 = -9.2, 10.6, -3.6, 5.0
    f, w, r = -6.9, 6.4, 4.7                 # garden front, forecourt front, the recess in it
    EAVE, TOP, APEX = 7.9, 9.8, (f + r) / 2

    def slope(pts, fall):
        q = part(s.ring(pts), EAVE, TOP, TOP - EAVE, 'skillion')
        q[5] = round(fall % 360, 1)
        return q

    # The gabled middle.
    p = [part(b(m0, m1, f, r), 0, 13.0, 2.1, 'gabled')]
    # The wings: walls, and a roof of three slopes leaning on the middle.
    for x, wall, side in ((a0, m0, 180), (a1, m1, 0)):
        c = (f + w) / 2
        p += [part(b(min(x, wall), max(x, wall), f, w), 0, EAVE),
              slope([(x, f), (wall, f), (wall, c)], B - 90), slope([(x, w), (wall, w), (wall, c)], B + 90), slope([(x, f), (x, w), (wall, c)], B + side)]
    # The veranda on the garden.
    v0, v1 = -2.8, 4.9
    p += [part(b(v0, v1, f - 2, f), 0, .6), part(b(v0, v1, f - 2, f), 4.1, 4.8, .5, 'skillion')]
    p[-1][5] = B - 90
    p += [part(b(a - .1, a + .1, f - 1.95, f - 1.75), .6, 4.1) for a in (-2.7, -.15, 2.3, 4.8)]
    p += [part(b(.1, 2.1, f - 2.4, f - 2), 0, .4), part(b(.1, 2.1, f - 2.8, f - 2.4), 0, .2)]
    # The side house to the north.
    p += [part(b(-17.2, -9.9, 1.4, 11.9), 0, 7.0, 1.8, 'hipped'), part(b(-9.9, a0, 1.4, 5.9), 0, 5.0)]
    o = [s.ring([(v0, f - 2), (v1, f - 2), (v1, f), (a1, f), (a1, w), (m1, w), (m1, r), (m0, r), (m0, w), (a0, w), (a0, 5.9), (-9.9, 5.9), (-9.9, 11.9),
                 (-17.2, 11.9), (-17.2, 1.4), (a0, 1.4), (a0, f), (v0, f)])]
    mark = ['.....#.....',
            '...#####...',
            '...#.#.#...',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the lake, a little to the south.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
