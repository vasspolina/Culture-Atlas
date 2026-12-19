"""O-Overgaden Institut for Samtidskunst, Overgaden Neden Vandet 17, Christianshavn, Copenhagen: the former dining and
coffee house of a charitable society, built 1887 to designs by Frederik Boettger, a printing works (C. Ferslew & Co.,
Centraltrykkeriet) from 1893, an art centre since 1986. Listed in 1989 together with Wildersgade 20.

The art centre holds the front house on the canal. It is not a building on its own: a side wing runs back from it along
a small courtyard and joins the large funkis rear wing that Ferslew built in 1936 (not listed), which reaches towards
Wildersgade. The whole property is drawn: front house, side wing and rear wing. Wildersgade 20, the listed house on the
other street, is a separate building and is left out.

Sources: the English Wikipedia article "Overgaden" (red brick on a granite base, two storeys over a walk-out basement,
seven bays, a black slate roof with four large dormers to the street, the 1936 rear wing and the side wing on the
courtyard); three photographs of the canal front on Wikimedia Commons ("Overgaden Neden Vandet 17 (Copenhagen) 01, 02,
03.jpg"); one of the courtyard ("Overgaden Neden Vandet 17 - baghus 02.jpg": the rear wing white, with steel factory
windows, rising well above the front house's eave); Esri aerial imagery; OpenStreetMap ways 89721699 (front house and
side wing, it holds the address point of No. 17 and the museum node) and 151130260 (the block directly behind, between
No. 17 and the Wildersgade 20/22 houses, taken as the 1936 wing), whose rings are used as mapped.

Published: none of the heights. Measured from the photographs against the 18 m mapped front: the eave at 11.3 m
(including the raised basement), the four dormers about 2.5 m wide and 2.7 m high, centred 2.7, 7.3, 11.8 and 15.5 m
from the south-west corner. Estimated: the slate roof as a gable 5 m high over the 13 m deep house (ridge 16.3 m); the
side wing 11 m with a flat roof; the 1936 rear wing 17 m with a flat roof (four to five storeys of factory windows in
the courtyard view). The three chimneys and the facade ornament are left out.

`along` runs north-east along the canal front (bearing 42.5) from the south-west front corner of the house; `out` runs
south-east, towards the canal, so the front is at out = 0, the back of the front house at out = -13, the side wing to
-22 and the rear wing to about -39. The pin (the address point of No. 17) stands inside the front house.
"""

FRONT = [[12.5900793, 55.67235], [12.5902722, 55.6724696]]    # south-west and north-east front corners (OSM)
SIDE_WING = [
    [12.5900793, 55.67235], [12.5899742, 55.6724114], [12.5898867, 55.6724625], [12.589927, 55.6724829],
    [12.5898721, 55.6725155], [12.5899551, 55.6725653], [12.5900616, 55.6725096], [12.5901198, 55.6725479],
    [12.5902722, 55.6724696], [12.5900793, 55.67235],
]   # OSM way 89721699: front house and side wing

EAVE = 11.3
RIDGE = 16.3


def draw(h):
    s = h.site(42.5, FRONT[0][1], FRONT[0][0])
    p = []
    # front house: 18 m on the canal, 13 m deep, slate gable roof with the ridge along the front
    p.append(h.part(s.box(0, 18, -13, 0), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # four dormers on the front slope, gables to the street
    for c in (2.7, 7.3, 11.8, 15.5):
        p.append(h.part(s.box(c - 1.2, c + 1.2, -3.4, -0.6), EAVE - 0.3, EAVE + 2.7, 1.0, 'gabled'))
    # side wing behind the house, on the south-west side of the small courtyard (OSM outline, less the front house)
    side = s.ring([(0.6, -13), (1.1, -17.4), (4.4, -17.0), (4.8, -22.0), (12.4, -21.9), (12.3, -13)])
    p.append(h.part(side, 0, 11.0))
    # the 1936 funkis rear wing (OSM way 151130260, in the frame)
    rear = s.ring([(14.1, -35.3), (2.0, -35.3), (2.1, -31.5), (1.9, -22.1), (4.8, -22.0), (12.4, -21.9), (18.3, -22.0),
                   (18.4, -28.3), (21.7, -28.4), (21.4, -37.9), (18.2, -38.0), (18.3, -38.8), (14.3, -38.8)])
    p.append(h.part(rear, 0, 17.0))
    mark = [
        '.#..#.#..#.',
        '.#########.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#########.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [SIDE_WING, rear], 'p': p, 'v': 312.5, 'g': mark}
