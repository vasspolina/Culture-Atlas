"""Abegg-Stiftung, Riggisberg: the textile museum and its research building on a lawn at the foot of a wooded slope.

A broad block with an overhanging upper floor and a tiled roof cut off flat at the top, its lawn front gently curved; a low
curved link with a colonnade to a smaller hipped building; and to the north a newer flat-roofed extension set into the slope
in three levels. The museum opened in 1967 (Swiss museums association). The villa across the road is a separate house and is
left out.

Measured: plan and all roof heights from swisstopo's lidar surface and terrain models (2023 and 2025), read against the
swisstopo aerial photograph and OpenStreetMap's outline, which agrees. Heights are above the lawn; the slope behind rises
about six metres, so the back walls show less than this drawing gives them. Seen in a photograph (Flickr): the lawn front
from the south-east. The extension and the back were seen only from above.
Estimated from the photograph: the height and depth of the open ground floor under the main block, and its columns.

`along` is east and `out` south, in metres from a point under the main roof.
"""


def draw(h):
    s = h.site(90, 46.81542, 7.49459)
    part = h.part

    def ring(pts):      # points as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    def slope(pts, base, low, high, falls):
        q = part(ring(pts), base, high, high - low, 'skillion')
        q[5] = falls
        return q

    def rim(outer, inner, base, top):
        return [[ring(outer), ring(inner)], base, top, 0, '', None, 0]

    p = []
    # The main block: a ground floor set back under the upper one on the lawn side, columns, the upper floor.
    NW, SW, SE, NE = (-12, 15), (-13.3, -11.8), (13.9, -19), (15.9, 19.4)
    front = [(15.5, -11), (16.6, -3), (17, 4), (16.7, 11)]
    p.append(part(ring([(-12, 14.6), (-12.8, -11.3), (11, -17.4), (12.6, -11), (13.6, -3), (14, 4), (13.7, 11), (13, 18.4)]), 0, 4.2))
    p.append(part(ring([(-12, 14.6), (-12.8, -11.3), (13.2, -18.2), (14.8, -11), (15.9, -3), (16.3, 4), (16, 11), (15.2, 18.7)]), 4.2, 8.8))
    for e, n in ((12.9, -17.4), (13.8, -13), (14.7, -8.4), (15.3, -3.8), (15.7, .8), (15.8, 5.4), (15.6, 10), (15, 14.4), (14.7, 18.1)):
        p.append(part(s.circle(e, -n, .3, 8), 0, 4.2))
    # Its roof: four slopes up to a ridge, and the flat metal top a little lower inside.
    a, b, c, d = (-3.4, 8.3), (-4.4, -5.5), (6.4, -8), (7.2, 9.6)
    p.append(slope([NW, SW, b, a], 8.8, 8.9, 13.6, 273))
    p.append(slope([SW, SE, c, b], 8.8, 8.9, 13.6, 194))
    p.append(slope([SE] + front + [NE, d, (7.9, 1), c], 8.8, 8.9, 13.6, 90))
    p.append(slope([NE, NW, a, d], 8.8, 8.9, 13.6, 351))
    p.append(part(ring([a, b, c, (7.9, 1), d]), 8.8, 13.1))
    # The flat strip along the back.
    p.append(part(ring([(-15.6, 14.5), (-16.9, -10.2), (-12.6, -11.3), (-11.8, 14.6)]), 0, 8.6))
    # The curved link: a slope to the lawn over the colonnade, one to the back, and a flat piece against the hill.
    ridge = [(4, -15.8), (2.2, -20.5), (-.4, -25), (-3, -28.4)]
    p.append(slope(ridge + [(.8, -32.2), (4.6, -27), (7.4, -22), (9, -17.2)], 0, 3.1, 5.3, 118))
    p.append(slope(ridge + [(-12, -21.5), (-9, -13)], 0, 3, 5.3, 298))
    p.append(part(ring([(-16.9, -10.2), (-9, -12.6), (-12, -21.5), (-17.8, -27.6), (-19.5, -28.1), (-24, -22.9)]), 0, 6.6))
    # The smaller building at the south end.
    p.append(part(ring([(-18, -32.2), (-10.6, -22.9), (5, -37.2), (-5.6, -47.4)]), 0, 7.3))
    p.append(part(ring([(-19, -32.2), (-10.6, -21.7), (6.3, -37.2), (-5.6, -48.7)]), 7.3, 10.8, 3.5, 'hipped'))
    # The extension: the upper level, the northern hall, the lower glazed front between them and the lawn.
    up = [(-23, 34.2), (-8.4, 40.7), (-5.8, 36), (-3.6, 30), (-1.7, 23.5), (-.5, 16.6), (-15.5, 14.6)]
    p.append(part(ring(up), 0, 9.8))
    p.append(rim(up, [(-21.8, 33.9), (-8.8, 39.7), (-6.8, 35.8), (-4.6, 29.7), (-2.7, 23.3), (-1.6, 17.4), (-15.1, 15.6)], 9.8, 10.2))
    p.append(part(ring([(-13.6, 28.8), (-9.9, 29.9), (-8.2, 23.8), (-11.9, 22.7)]), 9.8, 10.4))
    p.append(part(ring([(-19.8, 28), (-16.6, 29.6), (-15.6, 25.6), (-18.6, 24.3)]), 9.8, 10.3))
    hall = [(-27.9, 44), (-4.1, 62.8), (3, 52.5), (5.9, 47.1), (-23.4, 34)]
    p.append(part(ring(hall), 0, 6.8))
    p.append(rim(hall, [(-26.5, 43.8), (-4.4, 61.2), (2.2, 51.9), (4.3, 47.6), (-22.8, 35.5)], 6.8, 7.8))
    p.append(part(ring([(-8.4, 40.7), (1.1, 44.9), (3.9, 38.3), (6.3, 31.8), (8.1, 25), (9.6, 18), (-.5, 16.6), (-1.7, 23.5), (-3.6, 30), (-5.8, 36)]), 0, 5.8))

    outline = ring([(-27.9, 44), (-4.1, 62.8), (3, 52.5), (5.9, 47.1), (1.1, 44.9), (3.9, 38.3), (6.3, 31.8), (8.1, 25), (9.5, 18.6),
                    (15.2, 18.7), (16, 11), (16.3, 4), (15.9, -3), (14.8, -11), (13.2, -18.2), (9, -17.2), (7.4, -22), (4.6, -27),
                    (.8, -32.2), (5, -37.2), (-5.6, -47.4), (-18, -32.2), (-15.7, -29.4), (-17.8, -27.6), (-19.5, -28.1), (-24, -22.9),
                    (-16.9, -10.2), (-15.5, 14.6)])
    # Its mark: the smaller roofed house, the low link, and the broad block raised on columns.
    mark = ['......###..',
            '.....#####.',
            '.#..#######',
            '###.#######',
            '###.##.#.##',
            '###########',
            '#.##.#.#.#.',
            '####.#.#.#.']
    # From the lawn, looking west-north-west.
    return {'o': [outline], 'p': p, 'v': 298, 'g': mark}
