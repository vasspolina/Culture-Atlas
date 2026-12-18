"""Kimilsungia and Kimjongilia Exhibition Hall, Juchetap Street, east bank of the Taedong, Pyongyang (opened 2002).

No architect and no dimensions are published. The shape is read from two photographs taken from the Juche Tower, which
stands 1.4 km to the south-south-west and looks down the building's long axis (Wikimedia Commons, "Kimilsungia and
Kimjongilia Exhibition Hall view from Juche Tower 08-2014.jpg" and "Стадион - panoramio (10).jpg", 2009), and from the
wider "Pyongyang aerial view (15124608601).jpg". Only the south front, the roofs and the west side were seen; the north
and east sides were not. They show a two-storey glazed front with an entrance canopy, and over it a glass roof built
as a blunt pyramid: a steep band above the eaves all round, then one long slope that climbs away from the front, with
a shallow glass dome low in the middle of it, to a flat top that carries a green barrel vault with a fan window to the
south. Behind stands a taller block: a glazed portal between two piers on the east, a lower wing on the west.

The plan is OpenStreetMap's (way 231215079, named for the hall, 44 m across the front and 135 m deep), kept as the
outline and as the ground storey. Every height is an estimate, worked out from the photographs with the tower's
viewing platform taken as 150 m up: eaves 7 m, top of the band 11 m, flat top 19.5 m, vault 24 m, rear wing 20 m,
portal 27 m. The depths of the slope, the flat top and the rear block come from the same reckoning and are good to a
few metres at best.

`along` runs with the front, from its west corner to its east; `out` runs out of the front toward the square, so the
building's depth is negative `out`. The frame's origin is the middle of the front, 52 m south-south-west of the pin.
"""


def draw(h):
    s = h.site(103.7, 39.030067, 125.767941)
    part = h.part

    def box(x0, x1, d0, d1):          # across the front, and depth back from it
        return s.box(x0, x1, -d1, -d0)

    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[125.7676948, 39.0301145], [125.767876, 39.0306885], [125.7678415, 39.030695], [125.7679209, 39.0309465],
         [125.7679509, 39.0309407], [125.7680612, 39.0312901], [125.7685996, 39.0311875], [125.7683338, 39.0303457],
         [125.7682936, 39.0303533], [125.7681885, 39.0300204], [125.7676948, 39.0301145]]
    o = [[round(x, 6), round(y, 6)] for x, y in o]

    p = []
    back = 86.0                       # where the glass roof ends and the rear block's link begins
    # The two glazed storeys, to the eaves: the whole mapped plan.
    p.append(part(o, 0, 7.0))
    # The entrance canopy on two piers, in the middle of the front.
    p.append(part(box(-8, 8, -5.5, 0), 3.8, 4.8))
    p.append(part(box(-7, -6, -5, -4), 0, 3.8))
    p.append(part(box(6, 7, -5, -4), 0, 3.8))
    # The steep band above the eaves: 4 m up in 5 m, on the front and both sides.
    for i in range(2):
        z0, z1 = 7.0 + 2 * i, 9.0 + 2 * i
        t = (z0 - 7.0) / 4.0
        p.append(part(box(-22 + 5 * t, 22 - 5 * t, 5 * t, back), z0, z1))
    # The long slope: from the band's top, 5 m back, to the flat top's edge 34 m back; the sides stay steep.
    n = 6
    for i in range(n):
        t = i / n
        z0, z1 = 11.0 + 8.5 * t, 11.0 + 8.5 * (i + 1) / n
        half = 17.0 - 2.5 * t
        p.append(part(box(-half, half, 5 + 29 * (t + 0.5 / n), back), z0, z1))
    # The shallow glass dome that swells out of the slope behind the band.
    p.append(part(s.circle(0, -15.5, 10.0), 11.0, 15.0, 4.0, 'dome'))
    # The flat top's rim.
    p.append(part(box(-14.5, 14.5, 34, back), 19.5, 20.1))
    p.append(part(box(-13.7, 13.7, 34.8, back - 0.8), 19.5, 20.1))
    # The barrel vault on the flat top, its fan window to the front: 18.5 m across, 4.5 m of rise, as five bands.
    for half, z0, z1 in ((9.25, 19.5, 21.0), (8.2, 21.0, 22.2), (6.8, 22.2, 23.1), (5.0, 23.1, 23.7), (2.8, 23.7, 24.0)):
        p.append(part(box(-half, half, 36, 72), z0, z1))
    # Behind: the link, the west wing, and the glazed portal between its two piers, which stand a little above it.
    p.append(part(box(-16, 25, back, 92), 7.0, 12.0))
    p.append(part(box(-16, 2, 92, 116), 7.0, 20.0))
    p.append(part(box(4.5, 22.5, 93, 112), 7.0, 26.0))
    p.append(part(box(2, 4.5, 92, 112), 7.0, 27.0))
    p.append(part(box(22.5, 25, 92, 112), 7.0, 27.0))
    p.append(part(box(2, 25, 92.6, 112), 24.2, 26.4))

    # Its mark: the front as the Juche Tower sees it, the vault and the portal over the glass slope and the dome.
    mark = ['......#####',
            '......#...#',
            '...###....#',
            '..#####...#',
            '.#########.',
            '.#.......#.',
            '.#..###..#.',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '####...####']
    # The front faces south-south-west, to the square and the Juche Tower: the camera looks north-north-east.
    return {'o': [o], 'p': p, 'v': 14, 'g': mark}
