"""ARoS Aarhus Kunstmuseum, Aros Alle 2 (schmidt hammer lassen, 2004; Your rainbow panorama, Olafur Eliasson, 2011).

From four Wikimedia Commons photographs: two aerial views from the south-west by Aarhus Kommune ("ARoS Aarhus Art Museum
photographed from air.jpg" and "...from air2.jpg"), the entrance front across its plaza ("ARoS Aarhus Kunstmuseum,
Aarhus, 2017-04-12.jpg"), and the figures in the museum's and Wikipedia's pages. The building is a brick cube of ten
storeys, about 52.5 m square, cut through from the north-west face to the south-east face by the curved, glazed
"museum street", which shows on both faces as a full-height glass slot and on the roof as a sunken glass skylight.
On the roof stand two round stair drums, a glazed roof room and, on slender columns 3.5 m above the roof, the rainbow
walkway: 52 m across (published), about 3 m wide (published), glazed walls about 3.5 m high (estimated). The plan,
the slot's curve and the drums are OpenStreetMap's (its parts give the cube 41 m to the roof, which is kept; the
skylight's depth and the walkway's wall height are estimated from the photographs).
`along` runs north-east along the north-west face, from the west corner to the north corner; `out` runs south-east.
The pin sits at the middle of the cube, under the middle of the ring.
"""
import math


def draw(h):
    s = h.site(59.0)
    part = h.part

    def en(pts):
        """A ring from metres east and north of the pin."""
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    top = 41.0
    # The two brick halves either side of the museum street, and the glazed street itself (OpenStreetMap's rings).
    west = en([(-15.4, 19.6), (-36.7, 7.0), (-10.0, -37.7), (2.3, -30.4), (-6.8, -22.0), (-10.1, -18.1), (-11.9, -14.5),
               (-13.1, -8.7), (-16.1, 12.5)])
    east = en([(-4.3, 26.3), (8.4, 33.8), (35.0, -10.9), (13.5, -23.7), (2.6, -16.7), (-1.0, -13.0), (-2.8, -9.0),
               (-3.6, -3.7)])
    street = en([(-4.3, 26.0), (-3.6, -3.7), (-2.8, -9.0), (-1.0, -13.0), (2.6, -16.7), (13.3, -23.5), (2.3, -30.3),
                 (-6.8, -22.0), (-10.1, -18.1), (-11.9, -14.5), (-13.1, -8.7), (-16.1, 12.5), (-15.4, 19.6)])
    p = [part(west, 0, top), part(east, 0, top)]
    # The street stands a little lower than the brick, so the slot reads on the faces and the skylight on the roof.
    p.append(part(street, 0, 38.0))
    # A stair tower on the north-west face and the glazed roof room on the west half.
    p.append(part(en([(-28.2, 11.4), (-25.7, 7.3), (-16.6, 13.0), (-18.8, 16.7)]), top, 44.0))
    p.append(part(en([(-16.6, 9.9), (-29.8, 2.0), (-10.9, -29.3), (-4.7, -24.9), (-9.4, -19.7), (-12.0, -15.0),
                      (-13.0, -11.8)]), top, 44.0))
    # The two round stair drums, one by the north corner, one on the east half.
    for e, n in ((1.1, 25.4), (16.4, -19.0)):
        a, o = s.of(en([(e, n)])[0])
        p.append(part(s.circle(a, o, 2.6, 20), top, 44.0))
    # Your rainbow panorama: a glass ring 52 m across, 3 m wide, on columns 3.5 m above the roof.
    ce, cn = 0.0, -0.4
    ca, co = s.of(en([(ce, cn)])[0])
    for deg in range(0, 360, 45):
        p.append(part(s.arc(ca, co, 23.0, 26.0, deg, deg + 45, 8), 44.5, 48.0))
    for deg in range(0, 360, 45):
        a, o = ca + 24.5 * math.cos(math.radians(deg + 22.5)), co + 24.5 * math.sin(math.radians(deg + 22.5))
        p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), top, 44.5))
    o = en([(8.4, 33.8), (35.0, -10.9), (-10.0, -37.7), (-36.7, 7.0)])
    # Its mark: the rainbow ring floating over the brick cube with its glass slot.
    mark = ['.#########.',
            '#.........#',
            '.#########.',
            '.#..#.#..#.',
            '###########',
            '####..#####',
            '####..#####',
            '####..#####',
            '####..#####',
            '####..#####']
    # Seen from the south-east, as from the plaza: the camera looks north-west at the face with the slot.
    return {'o': [o], 'p': p, 'v': 329, 'g': mark}
