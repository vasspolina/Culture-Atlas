"""Kaysone Phomvihane Museum, Kaysone Phomvihane Avenue, Vientiane (opened 13 December 1995).

A memorial hall in the Lao temple manner: a two-storey white block on a podium, ringed by a tall colonnade under a
gold frieze, a wide low hipped roof all round, and over it a stepped red upper roof: a long hall with gabled ends that
steps down at each end, crossed in the middle by a taller gable that faces the forecourt and the statue of Kaysone.

Sources: the frontal photograph on the English Wikipedia article ("MuseeKaysone.jpg", 2010, taken from the forecourt
axis), Esri World Imagery of the roof from above, and OpenStreetMap's footprint (way 40545553, named Kaysone Phomvihane
Museum, 79 m along the front by 58 m deep), which fits the roof seen from above and is kept as the outline. The building
faces east-southeast across its forecourt toward Kaysone Phomvihane Avenue. No dimensions are published: the widths
of the roof tiers, the column spacing and every height are estimated from the photograph, scaled by the footprint
(podium 2 m, frieze top about 17 m, hall ridge about 30 m, the cross gable about 33 m).

`along` runs with the front, from south-southwest to north-northeast (bearing 16.2); `out` runs toward the forecourt
(east-southeast), the colonnade's front row at out = 26.5; the frame's origin is the middle of the footprint.
"""

FOOT = [(102.6444296, 18.0063327), (102.6439075, 18.0064949), (102.6441197, 18.0071781), (102.6446418, 18.0070451)]


def draw(h):
    s = h.site(16.2, 18.0067627, 102.6442746)
    part = h.part
    ring = [[lon, lat] for lon, lat in FOOT] + [[FOOT[0][0], FOOT[0][1]]]
    p = []
    # The podium under the whole building, and the front steps that run up to the entrance.
    p.append(part(ring, 0, 2.0))
    p.append(part(s.box(-9, 9, 28.5, 33.5), 0, 1.2))
    # The white two-storey block behind the colonnade.
    p.append(part(s.box(-30, 30, -24, 23.5), 2.0, 15.2))
    # The colonnade: the front row, symmetric about the entrance, and the rows down each side.
    for a in (6.6, 10.0, 12.8, 19.0, 25.5, 32.0):
        for sgn in (-1, 1):
            p.append(part(s.circle(sgn * a, 26.5, 0.55, 8), 2.0, 15.2))
    for o in (20.0, 13.5, 7.0, 0.5, -6.0, -12.5, -19.0):
        for sgn in (-1, 1):
            p.append(part(s.circle(sgn * 32.0, o, 0.55, 8), 2.0, 15.2))
    # The gold frieze and the low hipped roof over the colonnade, out to the eaves all round.
    p.append(part(s.box(-39.5, 39.5, -28.3, 28.3), 15.2, 21.8, 4.5, 'hipped'))
    # The porch roof that steps down in front of the cross gable, over the entrance.
    p.append(part(s.box(-11, 11, 21.5, 29.5), 15.2, 20.5, 3.0, 'hipped'))
    # The upper roof: the long hall with gables at both ends, its middle raised a tier, and the cross gable over the
    # entrance that runs through to the back.
    p.append(part(s.box(-29.5, 29.5, -18, 18), 17.3, 29.8, 8.0, 'gabled'))
    p.append(part(s.box(-19.5, 19.5, -18.5, 18.5), 17.3, 32.0, 10.0, 'gabled'))
    p.append(part(s.box(-9.5, 9.5, -26, 26.5), 17.3, 33.0, 11.0, 'gabled'))
    # Its mark: the stepped red roof over the colonnade, as seen from the forecourt.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#...#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the forecourt: the front faces east-southeast, so the camera looks west-northwest.
    return {'o': [ring], 'p': p, 'v': 286, 'g': mark}
