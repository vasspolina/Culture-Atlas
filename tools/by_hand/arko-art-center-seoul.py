"""Arko Art Center, 3 Dongsung-gil, Daehangno, Seoul (Kim Swoo-geun, 1979), on the east side of Marronnier Park.

Sources: OpenStreetMap way 750371348 (아르코미술관, building:levels 3), whose outline matches the roof in Esri World
Imagery; the Korea Tourism Organization's photographs (the park front with the entrance stairs, the brick reveals at
the doors); published total floor area 2,969.58 m2, which three storeys over the 1,000 m2 footprint fit. The building
is a long red-brick block running north-south: a wider southern block (about 18 m) holding the entrance, and a narrower
northern wing (about 12 m), both three storeys. On the park (west) front the ground and first floors of the southern
block are cut back under the cantilevered top floor, a deep loggia over the entrance stairs, with a solid brick mass
at the south corner. Heights are estimates from the photographs (three storeys of about 4.5 to 5 m, so 14.5 m to the
parapet); the small plant room on the northern roof is from the aerial view. `along` runs north, `out` runs east,
from the middle of the building's west front.
"""


def draw(h):
    s = h.site(0, 37.58042, 127.00325)
    part = h.part
    p = []
    top = 14.5
    # Southern block: the solid brick corner to the south, full height.
    p.append(part(s.ring([(-26.0, -10.2), (-28.0, -9.4), (-28.5, 6.0), (-12.0, 6.6), (-12.0, -10.0)]), 0, top))
    # The loggia: ground and first floor set back from the park front, the top floor carried over it.
    p.append(part(s.box(-12.0, 6.5, -4.0, 7.5), 0, 9.0))
    p.append(part(s.box(-12.0, 6.5, -9.6, 7.5), 9.0, top))
    # East side of the southern block where it widens past the wing.
    p.append(part(s.box(-25.2, 8.4, 6.0, 9.2), 0, top))
    # Northern wing, three storeys, set back from the park front.
    p.append(part(s.ring([(6.5, -5.0), (45.0, -3.7), (44.8, 7.9), (8.4, 6.7), (8.3, 9.4), (6.5, 9.3)]), 0, top))
    # A plant room on the wing's roof.
    p.append(part(s.box(24.0, 40.0, 0.0, 5.0), top, top + 2.2))
    # The entrance stairs up from the park, in front of the loggia.
    p.append(part(s.box(-10.0, 4.0, -13.5, -9.6), 0, 1.2))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[127.0032084, 37.5808255], [127.0031937, 37.5804785], [127.0031467, 37.5804798], [127.0031343, 37.580187],
         [127.0031663, 37.5801862], [127.003144, 37.5801685], [127.0033175, 37.5801639], [127.0033187, 37.580194],
         [127.0033434, 37.5801933], [127.0033561, 37.580495], [127.0033258, 37.5804958], [127.0033396, 37.580822],
         [127.0032084, 37.5808255]]
    o = [[round(x, 6), round(y, 6)] for x, y in o]
    # Its mark: the park front, a brick wall with punched windows, the deep loggia, the solid corner to the right.
    mark = ['###########',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###',
            '###########',
            '#......####',
            '#......####',
            '#.#.#..####',
            '###########']
    # Seen from the park, as in the photographs: the camera looks east-northeast at the entrance front.
    return {'o': [o], 'p': p, 'v': 70, 'g': mark}
