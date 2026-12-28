"""Museum of Fine Arts, St. Petersburg, Florida: the columned entrance block with curving colonnades on Beach Drive, and the tall later wing to the north.

Measured: plan and heights come from the open USGS laser survey of 2018 (FL_Peninsular_Pinellas_2018), read in this frame: entrance
block 10.4 m, galleries 10.3 m, front rooms 6.6 m, colonnade roofs 7.1 m falling to 6.2 m, end pavilions 8.3 m, glass hall 12.5 m,
north wing 10.3 m at its edge and 14.7 m in the middle. Photographs show the same roofs today. The plan was not compared with
OpenStreetMap or an aerial picture, so it may sit about a metre off the map.
Estimated from photographs: the depth of the entrance porch, the size and number of the columns, the underside of the colonnade roofs. Whether the end pavilions are open or walled was not seen; they are drawn walled.

`along` runs down Beach Drive (bearing 197, south-south-west), `out` runs to the street in front (west-north-west). The zero is
27.77443, -82.63185. Heights are above the street in front.
"""
import math


def draw(h):
    s = h.site(197, 27.77443, -82.63185)
    p = []
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))
    box = lambda a0, a1, o0, o1, base, top: p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the north wing: a lower edge round a taller middle, with an open well for machinery
    outer = [(-72.2, -20.3), (-36.5, -20.3), (-25.5, 17.3), (-61.8, 17.3)]
    add(outer, 0, 10.3)
    r = h.part(s.ring([(-68.8, -17.4), (-38, -17.4), (-29.2, 13.6), (-59.8, 13.6)]), 10.3, 14.7)
    r[0].append(s.ring([(-46.6, 4), (-44, 12.8), (-30.6, 12.8), (-33, 4)]))
    p.append(r)
    # the glass hall between old and new
    add([(-36.5, -20.3), (-17.2, -20.3), (-17.2, 18), (-25.3, 18)], 0, 12.6)

    # the first museum: galleries round two open courts, either side of the entrance block
    add([(-17.2, -20.3), (-7.6, -20.3), (-7.6, -1), (6.7, -1), (6.7, 12.4), (-17.2, 12.4)], 0, 10.3)
    add([(24.2, -0.6), (39.4, -0.6), (39.4, -19.4), (49.2, -19.4), (49.2, 12.8), (24.2, 12.8)], 0, 10.3)
    add([(2.8, -15), (6.7, -15), (6.7, -1), (-1, -1), (-1, -4.6), (2.8, -4.6)], 0, 6.1)
    for a, e, w in ((-10.5, -26.5, -20.3), (42.6, -25.4, -19.4)):
        q = h.part(s.ring([(a - 4, w), (a - 4, e), (a + 4, e), (a + 4, w)]), 0, 9.7, 1.2, 'gabled')
        q[5] = 197.0
        p.append(q)
        box(a - 5.8, a - 4, e + 1, w, 0, 6.3)
        box(a + 4, a + 5.8, e + 1, w, 0, 6.3)

    # the entrance block and its porch of four columns
    m = 15.4
    box(m - 8.7, m + 8.8, -23.2, 21.4, 0, 10.4)
    box(m - 8.7, m - 5.8, 21.4, 25, 0, 10.4)
    box(m + 5.8, m + 8.8, 21.4, 25, 0, 10.4)
    box(m - 5.8, m + 5.8, 21.4, 25.8, 0, 1)
    box(m - 5.8, m + 5.8, 21.4, 25.8, 7.9, 10.4)
    for d in (-5.2, -2, 2, 5.2):
        p.append(h.part(s.circle(m + d, 25.1, .55, 12), 1, 7.9))
    for k in range(3):
        box(m - 5.8, m + 5.8, 25.8 + .6 * k, 26.4 + .6 * k, 0, .75 - .25 * k)

    # the front rooms and the colonnades that curve out to the end pavilions: ridge line, eaves line
    north = ([(6.7, 20.9), (-4, 20.9), (-8, 21.3), (-11, 22.4), (-13.6, 24), (-16.6, 25.4)],
             [(6.7, 24.4), (-4, 24.4), (-8.6, 24.9), (-11.2, 26.1), (-13.4, 28.2), (-16.6, 28.6)], -16.6, 12.4)
    south = ([(24.2, 21), (34, 21), (38.5, 21.7), (42, 23.2), (45, 25.3), (47.2, 26.4)],
             [(24.2, 24.5), (34, 24.5), (39, 25.2), (42, 27), (44.4, 29.8), (47.2, 30)], 47.2, 12.8)
    for ridge, eaves, end, back in (north, south):
        add([(ridge[0][0], back)] + ridge + [(end, back)], 0, 6.7)
        for i in range(5):
            quad = [ridge[i], ridge[i + 1], eaves[i + 1], eaves[i]]
            q = h.part(s.ring(quad), 5.3, 7.1, .8, 'skillion')
            da = (eaves[i][0] + eaves[i + 1][0] - ridge[i][0] - ridge[i + 1][0]) / 2
            do = (eaves[i][1] + eaves[i + 1][1] - ridge[i][1] - ridge[i + 1][1]) / 2
            q[5] = round((197 + math.degrees(math.atan2(do, da))) % 360, 1)
            p.append(q)
        # columns every 2.65 m along the eaves, half a metre in
        run, due = 0, 2.9
        for (a0, o0), (a1, o1) in zip(eaves, eaves[1:]):
            d = math.hypot(a1 - a0, o1 - o0)
            while due < run + d:
                t = (due - run) / d
                p.append(h.part(s.circle(a0 + (a1 - a0) * t, o0 + (o1 - o0) * t - .6, .35, 8), .6, 5.3))
                due += 2.65
            run += d
    for a0, a1, o0, o1 in ((-25.6, -16.6, 18.2, 28.7), (47.2, 56, 18.4, 30.2)):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, 8.4, 1.4, 'hipped'))

    o = s.ring([outer[0], outer[1], (-17.2, -20.3), (-14.5, -26.5), (-6.5, -26.5), (-6.5, -15), (6.7, -15), (6.7, -23.2), (24.2, -23.2),
                (24.2, -0.6), (39.4, -0.6), (38.6, -25.4), (46.6, -25.4), (49.2, 18.4), (56, 18.4), (56, 30.2), (47.2, 30.2),
                (39, 25.2), (24.2, 24.5), (24.2, 27.6), (6.7, 27.6), (6.7, 24.4), (-8.6, 24.9), (-16.6, 28.7), (-25.6, 28.7),
                (-25.5, 17.3), outer[3]])
    return {'o': [o], 'p': p, 'v': 107, 'g': [
        '..#######..',
        '..#######..',
        '..#.#.#.#..',
        '###.#.#.###',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
