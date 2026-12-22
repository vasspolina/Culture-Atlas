"""Fondation CAB, Rue Borrens 32-34, 1050 Ixelles, Brussels (1930s Art Deco building of the coal trade; converted into an
800 m2 exhibition space by Olivier Dwek, opened 2012).

The record stands for the foundation, which has a second space at Saint-Paul-de-Vence; the Brussels record is drawn as
its Brussels building, the one its OpenStreetMap node 11195632145 stands on. That building is two volumes: an Art
Deco street front in pale render with red brick panels, two oriel bays and a carriage gate between the doors of
numbers 32 and 34, and behind it the former coal warehouse, a long hall under a segmental barrel roof on steel
trusses with skylight strips down both sides.

Sources: OpenStreetMap ways 132703050 (the street house, 9.5 m wide, 16.1 m deep) and 1208246823 (the hall behind it,
16.6 m wide, 34 m deep, with a notch at its front-west corner), both without heights; Esri World Imagery, which shows
the hall's long dark roof behind the street row and matches these outlines; the foundation's own photographs
(fondationcab.com "IMG_8009": the whole street front; "cab-6": its ground floor and gate; "cab-4" and "IMG_7990": the
hall's arched trusses and side skylights inside). Published: 800 m2 of space (the foundation; Brussels Museums).
Estimated: every height. The street front shows a tall ground floor, four floors and a row of dormers, so about
17.5 m to the cornice and 20.5 m to the roof ridge; the rear of the house is drawn lower, as is usual in a Brussels
row house but not seen. The hall's wall height (6.5 m) and vault rise (2.5 m) are read from the interior photographs.

Frame: h.site(60.7) at the front-west corner of number 32-34 on the street line: `along` runs north-east along Rue
Borrens, `out` runs toward the street (south-south-east), so the house and hall lie at negative `out`.
"""

LAT, LON = 50.8262382, 4.3773274


def draw(h):
    s = h.site(60.7, LAT, LON)
    part = h.part
    p = []
    # Street house: front block to the cornice, a mansard with dormers, a lower rear wing.
    p.append(part(s.box(0, 9.5, -12.0, 0), 0, 17.5))
    p.append(part(s.box(0, 9.5, -12.0, 0), 17.5, 20.5, 3.0, 'mansard'))
    p.append(part(s.box(0, 9.5, -16.1, -12.0), 0, 11.0))
    # The two oriel bays, first to fourth floor, standing out over the pavement.
    for a0, a1 in ((0.3, 2.7), (6.8, 9.2)):
        p.append(part(s.box(a0, a1, 0, 0.7), 4.5, 16.5))
    # The carriage gate's canopy balcony between them.
    p.append(part(s.box(2.9, 6.6, 0, 0.5), 4.3, 5.2))
    # The warehouse hall behind: walls, then a segmental barrel roof running its length.
    hall = s.ring([(-2.4, -16.1), (9.5, -16.1), (9.7, -50.0), (-6.9, -50.0), (-6.8, -21.9), (-2.5, -21.9)])
    p.append(part(hall, 0, 6.5))
    p.append(part(s.box(-6.9, 9.7, -50.0, -21.9), 6.5, 9.0, 2.5, 'round'))
    p.append(part(s.box(-2.4, 9.5, -21.9, -16.1), 6.5, 8.0))
    o = [s.box(0, 9.5, -16.1, 0), hall]
    # Its mark: the Art Deco front with two bays and the carriage gate.
    mark = ['.#########.',
            '.#.......#.',
            '###.#.#.###',
            '###.....###',
            '###.#.#.###',
            '###.....###',
            '###.#.#.###',
            '.#########.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#########.']
    # The street front faces south-south-east (out); the camera looks north-north-west at it.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
