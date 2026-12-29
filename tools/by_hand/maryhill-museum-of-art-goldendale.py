"""Maryhill Museum of Art, on its bluff over the Columbia River near Goldendale, Washington.

The mansion: three storeys of concrete under a flat roof, with a low house on the roof near each end, each carrying a
square turret, and a third between them. On either side a one-storey wing with cut corners carries a terrace with a round
drum on it, and a ramp built for cars climbs to each terrace from the end. South of it, on the plaza towards the
river, stands the low glass Mary and Bruce Stevenson Wing under a flat roof on posts.

Everything but one figure is measured, on the federal laser survey of 2018 (WA_FEMAHQ_B2B_2018, about 5 points a square metre),
above the plaza at the mansion's south wall: roof 12.4 m (its balustrade reaches 13.6), roof houses 15.1, turrets 17.8,
terraces 3.5, drums 4.6, ramps down to 1.2; new wing 3.7 and 4.1, its upper box 5.2. OpenStreetMap's outline (ways 27460532
and 684686854) agrees with it to about 1 m. Photographs: maryhillmuseum.org's own from the air and others of every side.
Estimated: how far the new wing's glass stands back under its roof, 1.5.
Left out: balustrades, cornice and balconies, the two chimneys between the turrets, and the storey under the edge of the
plaza that opens on the slope below it, since it lies under the level the drawing stands on.

`along` runs east-north-east (bearing 62.1) with the long fronts, from the record's pin; `out` runs to the river, south-south-east.
"""


def draw(h):
    s = h.site(62.1, 45.677730202, -120.864740546)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    M = -12.4                                   # the mansion's middle: the wings mirror each other
    wing = [(-25.4, 13.6), (-30, 13.6), (-32.5, 12.6), (-40.5, 12.6), (-44.5, 13.9), (-48.6, 19.3), (-48.6, 25.5),
            (-43.5, 31.6), (-39.5, 33.3), (-31.5, 33.3), (-29.5, 31.6), (-25.4, 31.6)]
    east = [(2 * M - a, o) for a, o in wing]
    ramp_w = h.part(s.box(-72, -48.6, 19.6, 24.9), 0, 3.4, 2.2, 'skillion')
    ramp_w[5] = 242.1                           # the way it falls
    ramp_e = h.part(s.box(23.8, 49.5, 21.2, 26.2), 0, 3.4, 2.2, 'skillion')
    ramp_e[5] = 62.1
    p = [
        B(-25.4, 0.6, 14.2, 31.6, 0, 12.4),
        B(-24.4, -19.7, 17.5, 23.5, 12.4, 15.1),
        B(-24.4, -21.6, 17.5, 21.3, 15.1, 17.8),
        B(-5.6, -0.6, 17.5, 23.6, 12.4, 15.1),
        B(-4.0, -1.2, 17.5, 21.3, 15.1, 17.8),
        B(-18.2, -7.8, 19.8, 23.4, 12.4, 15.1),
        h.part(s.ring(wing), 0, 3.5), h.part(s.ring(east), 0, 3.5),
        h.part(s.circle(-36.2, 22.9, 5.1), 3.5, 4.6), h.part(s.circle(10.4, 23.0, 5.1), 3.5, 4.6),
        ramp_w, ramp_e,
        # the stair down from the east terrace to the plaza
        B(8.5, 12.5, 33.3, 35.5, 0, 3.5), B(6, 8.5, 33.3, 35.5, 0, 2.5), B(3.5, 6, 33.3, 35.5, 0, 1.4),
        # the Stevenson Wing
        B(-18.5, -12.0, 31.6, 56.0, 0, 3.1), B(-18.5, -10.4, 31.6, 57.5, 3.1, 3.7),
        B(-26.6, -18.5, 43.6, 53.5, 0, 4.1), B(-19.4, -14.5, 48.7, 53.6, 3.7, 5.2),
    ]
    o = [s.ring(wing[:0:-1] + [(-25.4, 13.6), (-25.4, 14.2), (0.6, 14.2), (0.6, 13.6)] + east[1:] + [
        (0.6, 31.6), (-10.4, 31.6), (-10.4, 57.5), (-18.5, 57.5), (-18.5, 53.5), (-26.6, 53.5), (-26.6, 43.6), (-18.5, 43.6), (-18.5, 31.6)])]
    return {'o': o, 'p': p, 'v': 287, 'g': [
        '..##...##..',
        '..##.#.##..',
        '..#######..',
        '..#.#.#.#..',
        '..#######..',
        '..#.#.#.#..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########']}
