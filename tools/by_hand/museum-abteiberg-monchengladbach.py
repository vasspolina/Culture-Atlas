"""Museum Abteiberg, Abteistrasse 27, Moenchengladbach (Hans Hollein, designed from 1972, built 1977-1982).

A museum laid into the south slope of the abbey hill: a stone-paved roof platform (the Plattenebene) over the lower
galleries, a small white marble entrance pavilion on the platform, square gallery rooms under zinc sawtooth roofs to
the east, zinc service blocks on the street to the north, and the administration tower of sandstone and bowed glass at
the west end, which is seen from the sculpture garden below. Sources: OpenStreetMap's outline (way 30312293, tagged
architect Hans Hollein, and way 1160408978, the round glass-roofed room at the south-east corner, both in the site
relation "Museum Abteiberg"); Esri World Imagery laid over that outline (the tower's square roof, about 15 m a side and
turned some 16 degrees off the gallery grid; the sawtooth cells; the entrance pavilion; the platform); Wikimedia
Commons photographs "Moenchengladbach museum mit skulpturengarten" (from the garden), "Moenchengladbach museum
seitenansicht" and 2016-01-15 C and D (from the lawn and street to the north-east), 2016-01-15 A, "Moenchengladbach
museum" and "Eingang Museum Abteiberg" (on the platform).
No heights are published that I could find; all are estimates from the photographs. The ground (0) is the level of
the street and lawn north-east of the museum; the platform about 5.5 m above it (the gallery walls stand some 10 m
over the lawn but only about 4.5 m over the platform); the sawtooth peaks about 3 m above the gallery walls; the
entrance pavilion one storey on the platform; the tower about twice as tall as it is wide in the street views, so its
roof at 30 m and the rooftop drum to 33 m. The garden to the south lies lower still, so from there the building stands
taller than drawn. The sawtooth ridges are drawn running north-south; on the building they run diagonally across each
square room.
`along` runs east along the gallery grid (bearing 80) from the pin; `out` runs south, toward the garden.
"""
import math

OUTLINE = [[6.4337032, 51.1926601], [6.4336928, 51.1926549], [6.433683, 51.1926468], [6.4336757, 51.1926332],
           [6.4336774, 51.1926184], [6.4336862, 51.1926066], [6.4336974, 51.1925992], [6.4337085, 51.1925947],
           [6.4337006, 51.1925897], [6.433708, 51.192581], [6.4335902, 51.1926037], [6.4334552, 51.1926293],
           [6.4334529, 51.1926447], [6.4334518, 51.1926558], [6.4332915, 51.1926354], [6.433274, 51.1926868],
           [6.4333303, 51.1926951], [6.4332785, 51.192717], [6.4332274, 51.1927381], [6.4331843, 51.1927568],
           [6.4331842, 51.1927751], [6.4331336, 51.1927986], [6.4330721, 51.1927903], [6.4330735, 51.1927832],
           [6.4330696, 51.192774], [6.4330355, 51.1927776], [6.4330295, 51.1927618], [6.4329862, 51.1927646],
           [6.432961, 51.1927911], [6.4328437, 51.1927973], [6.4328067, 51.1928397], [6.432788, 51.1928257],
           [6.4327876, 51.192817], [6.4327807, 51.1928098], [6.432764, 51.1928014], [6.4327557, 51.1927976],
           [6.4327452, 51.1927967], [6.4327377, 51.192793], [6.4327287, 51.1927888], [6.4327102, 51.1927894],
           [6.4326995, 51.1927858], [6.4326867, 51.1927877], [6.4326826, 51.1927946], [6.4326779, 51.1928018],
           [6.4326772, 51.1928128], [6.4326873, 51.1928219], [6.4326902, 51.1928271], [6.4326907, 51.1928404],
           [6.4326962, 51.1928452], [6.4327033, 51.1928495], [6.4327256, 51.1928634], [6.4327435, 51.1929614],
           [6.4327806, 51.1929794], [6.4327872, 51.1929908], [6.4327897, 51.193003], [6.4327941, 51.1930159],
           [6.43281, 51.1930366], [6.4328313, 51.1930513], [6.4328603, 51.1930624], [6.4328848, 51.1930678],
           [6.4329012, 51.19307], [6.4329217, 51.1930727], [6.4330052, 51.1930838], [6.4331421, 51.1931019],
           [6.4331607, 51.1930965], [6.4331712, 51.1931067], [6.4332136, 51.1931108], [6.4332167, 51.1931016],
           [6.4332411, 51.193104], [6.4332345, 51.193111], [6.4335533, 51.1931488], [6.4335808, 51.1930647],
           [6.433524, 51.1930588], [6.4335319, 51.1930318], [6.4335854, 51.193039], [6.4336032, 51.1929914],
           [6.4336158, 51.1929914], [6.433643, 51.192888], [6.4338117, 51.1929082], [6.4338392, 51.1928217],
           [6.4338829, 51.1928267], [6.4339053, 51.1928243], [6.4339159, 51.1928156], [6.4339173, 51.192805],
           [6.4339074, 51.1927962], [6.4338978, 51.1927917], [6.4338763, 51.1927946], [6.4338703, 51.1927992],
           [6.4338678, 51.192803], [6.433844, 51.1928004], [6.4338699, 51.1927138], [6.4337291, 51.1926982],
           [6.4337344, 51.1926762], [6.4337375, 51.1926643], [6.4337032, 51.1926601]]


def draw(h):
    s = h.site(80, 51.19306, 6.432999)
    part = h.part
    p = []
    # The platform: the whole ground of the museum as OpenStreetMap outlines it, its paved roof 5.5 m over the street.
    p.append(part([list(c) for c in OUTLINE], 0, 5.5))
    # The administration tower at the west end: a square of about 15 m, turned off the grid, its roof at 30 m,
    # with a set-back rooftop drum and the glazed stair shaft standing above it.
    ca, co, half, turn = -9.4, 15.4, 7.6, math.radians(16)
    def sq(r):
        return s.ring([(ca + r * (x * math.cos(turn) - y * math.sin(turn)), co + r * (x * math.sin(turn) + y * math.cos(turn)))
                       for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    p.append(part(sq(half), 0, 30.0))
    p.append(part(sq(half * 0.72), 30.0, 33.0))
    shaft = (ca + half * math.cos(turn), co + half * math.sin(turn))     # the middle of the face toward the galleries
    p.append(part(s.ring([(shaft[0] - 1.2, shaft[1] - 1.6), (shaft[0] + 1.4, shaft[1] - 1.6),
                          (shaft[0] + 1.4, shaft[1] + 1.6), (shaft[0] - 1.2, shaft[1] + 1.6)]), 0, 34.0))
    # The white marble entrance pavilion on the platform, one storey.
    p.append(part(s.ring([(10.5, 4.0), (22.0, 4.5), (22.0, 9.5), (20.5, 10.5), (21.5, 16.0), (15.5, 16.0),
                          (15.0, 11.5), (10.5, 11.0)]), 5.5, 9.5))
    # The zinc blocks on the street to the north: the low hall with its glazed upper floor and canopy, the skylit
    # room, the taller block beside the galleries and its louvred plant stack.
    p.append(part(s.box(18.0, 40.0, -2.8, 4.0), 0, 8.5))
    p.append(part(s.box(25.0, 40.0, 4.0, 9.0), 0, 9.5))
    p.append(part(s.box(22.0, 40.5, 9.0, 17.0), 0, 12.0))
    p.append(part(s.box(22.0, 27.0, 9.5, 14.0), 12.0, 14.5))
    # The galleries: square rooms on a grid of about 11 m, walls 4.5 m over the platform, each under two sawtooth bays.
    cells = [(22.0, 33.0, 17.0, 28.0), (33.0, 40.8, 17.0, 28.0),
             (22.0, 33.0, 28.0, 38.0), (33.0, 44.0, 28.0, 38.0), (44.0, 53.0, 28.0, 38.0),
             (33.0, 44.0, 38.0, 48.5), (44.0, 53.0, 38.0, 48.5)]
    for a0, a1, o0, o1 in cells:
        p.append(part(s.box(a0, a1, o0, o1), 0, 10.0))
        m = (a0 + a1) / 2
        for b0, b1 in ((a0, m), (m, a1)):
            p.append(part(s.box(b0, b1, o0, o1), 10.0, 13.0, 3.0, 'gabled'))
    # The round room at the south-east corner under its low glass dome.
    da, do = s.of([6.433735, 51.192627])
    p.append(part(s.circle(da, do, 4.0, 24), 0, 4.0))
    p.append(part(s.circle(da, do, 3.6, 24), 4.0, 6.0, 2.0, 'dome'))
    dome_ring = [list(c) for c in [[6.4337375, 51.1926643], [6.4337567, 51.1926618], [6.4337747, 51.192655],
                                   [6.4337904, 51.1926406], [6.4337945, 51.1926328], [6.4337943, 51.1926231],
                                   [6.4337854, 51.192608], [6.4337683, 51.1925971], [6.4337448, 51.1925913],
                                   [6.4337085, 51.1925947], [6.4336974, 51.1925992], [6.4336862, 51.1926066],
                                   [6.4336774, 51.1926184], [6.4336757, 51.1926332], [6.433683, 51.1926468],
                                   [6.4336928, 51.1926549], [6.4337032, 51.1926601], [6.4337375, 51.1926643]]]
    # Its mark: the tower beside the row of sawtooth roofs, as seen from the garden.
    mark = ['###........',
            '###........',
            '###........',
            '###........',
            '###...#...#',
            '###..##..##',
            '###.###.###',
            '###########',
            '###########']
    # Seen from the sculpture garden to the south: the camera looks north, up the slope at the tower and galleries.
    return {'o': [[list(c) for c in OUTLINE], dome_ring], 'p': p, 'v': 350, 'g': mark}
