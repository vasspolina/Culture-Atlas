"""South Hamgyong Sci-Tech Library, Hamhung (built 2016 on the site of the provincial Cultural Exhibition House;
opened December 2018; architect not published).

Which building: OpenStreetMap names way 390129822 "Hamhung Science and Technology Library" 30 m south of the pin, and
Wikipedia's coordinates (39.91361, 127.52500) fall on it. The mapped outline is a loose dumbbell, so the plan here is
measured from Esri World Imagery (zoom 18, 0.46 m a pixel): an H, a middle block between two wings that run back from
the front, about 86 m across and 45 m deep, with a round tower at each wing corner and half way down each outer wall.
The two larger towers stand where the wings meet the front. The one ground photograph seen (Radio Free Asia, 31 March
2018, taken November 2016) shows the front from the south-west: a big tower of projecting rings carrying a ringed
saucer (the "hydrogen atoms" of the Wikipedia article), a thinner domed tower at the outer corner, the wall between
them and a canopy along the middle of the front. Nothing is published: every plan figure is read from the aerial view,
and every height is an estimate from the photograph, scaled on the big tower's width (7.4 m in the aerial view): walls
about 11 m, the saucers' tops about 15 m. The roofs are drawn flat; the aerial view does not tell their steps apart.
`along` runs with the front, from south-west to north-east, zero midway between the two big towers; `out` runs towards
the forecourt and the road to the south-east, the big towers' centres at out = 0, the back at out = -47.5.
"""


def draw(h):
    s = h.site(61.2, 39.913542, 127.525198)
    part = h.part
    wall = 11.0
    p = []
    # The middle block, and the canopy that runs along its front between the big towers.
    p.append(part(s.box(-24.5, 24.5, -35.0, -2.5), 0, wall))
    p.append(part(s.box(-17.0, 17.0, -2.5, 2.0), 3.8, 4.6))
    for side in (-1, 1):
        # A wing: from the front back past the middle block.
        a0, a1 = sorted((side * 24.5, side * 41.5))
        p.append(part(s.box(a0, a1, -47.5, -2.5), 0, wall))
        # The thin towers: at the outer front corner, the two back corners and half way down the outer wall.
        for a, o in ((41.5, -2.5), (41.5, -47.5), (24.5, -47.5), (42.0, -27.5)):
            p.append(part(s.circle(side * a, o, 2.3, 20), 0, wall + 1.8, 1.2, 'dome'))
        # The big tower where wing and front meet: a shaft with five projecting rings, then the saucer on a neck.
        ta = side * 21.4
        p.append(part(s.circle(ta, 0, 2.8, 24), 0, 12.2))
        for z in (3.4, 5.2, 7.0, 8.8, 10.6):
            p.append(part(s.circle(ta, 0, 3.7, 24), z, z + 1.2))
        p.append(part(s.circle(ta, 0, 1.5, 20), 12.2, 13.0))
        p.append(part(s.circle(ta, 0, 2.7, 24), 13.0, 13.5))
        p.append(part(s.circle(ta, 0, 1.6, 20), 13.5, 15.0, 1.3, 'dome'))
    o = s.ring([(-41.5, -47.5), (-24.5, -47.5), (-24.5, -35.0), (24.5, -35.0), (24.5, -47.5), (41.5, -47.5),
                (41.5, -2.5), (24.5, -2.5), (24.5, 2.0), (-24.5, 2.0), (-24.5, -2.5), (-41.5, -2.5)])
    # Its mark: the front, a saucer on each ringed tower, the long wall between them.
    mark = ['.###...###.',
            '..#.....#..',
            '.###...###.',
            '###########',
            '.###...###.',
            '###########',
            '.###...###.',
            '###########',
            '####.#.####']
    # The front faces south-east, to the forecourt: the camera looks north-west.
    return {'o': [o], 'p': p, 'v': 331, 'g': mark}
