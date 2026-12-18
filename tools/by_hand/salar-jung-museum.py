"""Salar Jung Museum, Dar-ul-Shifa, Hyderabad (Mohammed Fayazuddin; foundation stone 1963, opened here 1968; domes on
the side blocks added in 2014).

Three blocks on the south bank of the Musi: the fan-shaped Central Block, with four open courts and a domed entrance
tower on its river front, and two square side blocks, the Western (Mir Turab Ali Khan Bhavan) and Eastern (Mir Laiq Ali
Khan Bhavan), each with two small domes on its river face. Sources: OpenStreetMap (the Central Block is relation
3373607, outer way 116514769 with its four courts; the side blocks are ways 238284095 and 170187442), Esri World Imagery
at zoom 19 (the courts, the tower and the seven domes), photographs on Wikimedia Commons ("Panorama of Salar Jung
Museum.jpg" and "Musi river and Salar jung Museum.jpg" from across the river, "Hyderabadmuseum.jpg" and "Hyderabad,
salarjung museum, esterno 01.jpg" of the entrance tower, "Courtyard of the Salar Jung Museum.jpg"), and the Hans India
(17 June 2014) on the four domes of the side blocks. No height is published: the Central Block's 18 m (four storeys
of about 4 m and a parapet, as the courtyard photograph shows), the side blocks' 16 m, the tower, its attic and the
13 m dome (to 33 m, finial to 36 m) and the small domes are estimated from the photographs and the aerial view.
`along` runs east-north-east along the river front, square to the axis of the fan; `out` runs south-south-east, from
the entrance tower (out = -35 to -17) into the building; the frame's origin is the middle of the fan, at the round
court.
"""
import math

LAT0, LON0 = 17.37139, 78.48015
K = math.cos(math.radians(LAT0)) * 111320

CENTRAL = [[78.4798317, 17.3714129], [78.4798398, 17.3712849], [78.4798747, 17.3711723], [78.4799149, 17.371052],
           [78.4799659, 17.3709957], [78.4800544, 17.3709214], [78.4801322, 17.3708754], [78.4802287, 17.370837],
           [78.4803199, 17.3707986], [78.4803762, 17.3708677], [78.4804406, 17.3710341], [78.4804621, 17.3711467],
           [78.480513, 17.3711749], [78.4805801, 17.3712338], [78.480631, 17.3712235], [78.4808376, 17.3711109],
           [78.48091, 17.3711774], [78.4809395, 17.3713489], [78.480918, 17.3715435], [78.4808295, 17.371674],
           [78.4807035, 17.3717892], [78.4803923, 17.3715742], [78.4801965, 17.3715], [78.4798317, 17.3714129]]
COURTS = [
    [[78.4799631, 17.3712783], [78.4801911, 17.3713218], [78.4802072, 17.3712706], [78.4800114, 17.3711452],
     [78.4799631, 17.3712783]],
    [[78.4805827, 17.3714908], [78.4807249, 17.3716085], [78.4808, 17.3714985], [78.4806095, 17.3714396],
     [78.4805827, 17.3714908]],
    [[78.480639, 17.3713909], [78.4808214, 17.3714191], [78.4808187, 17.3713269], [78.4807946, 17.3712348],
     [78.4806203, 17.3713013], [78.480639, 17.3713909]],
    # the semicircular court behind the entrance
    [[78.4802716, 17.3713551], [78.4804674, 17.3714396], [78.4805022, 17.3713756], [78.4805022, 17.3713218],
     [78.4804727, 17.3712783], [78.4804325, 17.3712527], [78.4803869, 17.3712476], [78.4803359, 17.3712553],
     [78.4802957, 17.3712937], [78.4802716, 17.3713551]],
]
WEST = [[78.479356, 17.3709012], [78.4791636, 17.3713018], [78.4795756, 17.371482], [78.479768, 17.3710814],
        [78.479356, 17.3709012]]
EAST = [[78.4810722, 17.3715607], [78.4814935, 17.371736], [78.4813124, 17.3721326], [78.4808911, 17.3719573],
        [78.4810722, 17.3715607]]


def draw(h):
    s = h.site(67, LAT0 - 3 / 111320, LON0 + 28 / K)
    part = h.part
    p = []

    def en(e, n):
        """(along, out) of a point given in metres east and north of the pin."""
        return s.of([LON0 + e / K, LAT0 + n / 111320])

    # The Central Block with its four courts, to the parapet.
    p.append([[CENTRAL] + COURTS, 0, 18.0, 0, '', None, 0])
    # The entrance tower on the axis, standing forward of the river front; its arcaded attic, the ribbed dome, the finial.
    p.append(part(s.box(-9, 9, -35, -17), 0, 21.0))
    p.append(part(s.box(-7, 7, -33, -19), 21.0, 24.0))
    p.append(part(s.circle(0, -26, 6.5), 24.0, 33.0, 9.0, 'onion'))
    p.append(part(s.circle(0, -26, 0.6, 12), 33.0, 36.0, 3.0, 'cone'))

    def domed(a, o, side, wall, dome_r):
        p.append(part(s.box(a - side / 2, a + side / 2, o - side / 2, o + side / 2), 0, wall))
        p.append(part(s.circle(a, o, dome_r, 24), wall, wall + dome_r * 2, dome_r * 2, 'onion'))
    # The small domes at the two ends of the Central Block's front.
    domed(-47, -25, 8, 21.0, 3.3)
    domed(48.5, -26, 8, 21.0, 3.3)
    # The side blocks, and the two domes on each one's river face (seen in the aerial view).
    p.append(part(WEST, 0, 16.0))
    p.append(part(EAST, 0, 16.0))
    for e, n in ((-57.3, 1.4), (-95.4, -14.8), (124.3, 78.0), (85.7, 61.5)):
        a, o = en(e, n)
        domed(a, o, 7, 19.0, 3.1)

    tower = s.box(-9, 9, -35, -24)
    outline = [CENTRAL] + COURTS + [tower, WEST, EAST]
    # Its mark: the river front, the big dome on the entrance tower between the two small corner domes.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the river and the gate, looking south-south-east at the entrance tower.
    return {'o': outline, 'p': p, 'v': 157, 'g': mark}
