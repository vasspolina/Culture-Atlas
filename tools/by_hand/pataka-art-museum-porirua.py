"""Pataka Art + Museum, 17 Parumoana Street at Norrie Street, Porirua. Opened in 1998; the red upper bar, the new
entrance and the refitted galleries are by Architecture+ (2012 to 2013). The house also holds the city library,
a cafe and a Japanese garden, all under the one name.

From photographs of the Norrie Street side (the name in letters on the dark wall, the red bar on posts over the
entrance), the architects' photographs of both ends of the bar, of the slatted two-storey corner and of the garden
court, and Esri's imagery. A red upper storey, about 75 m long under a low dark hipped roof, runs through the house
on posts: open beneath at the street end, and standing out over the ground floor at the other. North of it a low
wing wraps the garden court, with a two-storey timber-slatted block at its east corner; south of it is the gallery
hall behind the dark wall. The plan is OpenStreetMap's outline (relation 13412647) and its court. Heights are read
from the photographs: the bar is two storeys with a tall ground floor (its top about four doors up), the dark wall
about three doors; the hall's ridge and the low north wing are estimates from the same pictures.
`along` runs east-south-east with the bar, `out` runs south-south-west, from the pin.
"""


def draw(h):
    s = h.site(117)
    part = h.part
    p = []
    # The bar: ground floor, the upper storey over it, its low hipped roof, and the posts at both ends.
    p.append(part(s.box(-60.0, 1.0, 26.4, 36.6), 0, 4.0))
    p.append(part(s.box(-62.0, 6.8, 25.3, 37.7), 4.0, 8.4))
    p.append(part(s.box(-68.5, 7.4, 24.7, 38.3), 8.4, 9.6, 0.9, 'hipped'))
    for a, o in ((-68.0, 25.8), (-68.0, 37.2), (-64.0, 25.8), (-64.0, 37.2)):
        p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 8.4))
    for o in (26.2, 36.8):
        p.append(part(s.box(5.6, 6.2, o - 0.3, o + 0.3), 0, 4.0))
    # The north wing round the garden court.
    p.append(part(s.ring([(-59.5, 25.3), (-59.2, -4.7), (-14.0, -4.4), (-3.2, -4.2), (-2.8, 25.3), (-19.2, 25.3),
                          (-19.1, 11.8), (-34.7, 11.6), (-34.9, 25.3)]), 0, 5.0))
    p.append(part(s.box(-63.0, -25.1, -11.8, -4.7), 0, 4.2))
    p.append(part(s.box(-25.1, -13.9, -11.8, -4.4), 0, 4.2))
    # The timber-slatted block at the east corner, two storeys.
    p.append(part(s.ring([(-3.2, -5.1), (6.1, -5.2), (5.9, 13.2), (-2.7, 13.0)]), 0, 7.5))
    # The gallery hall on the south: the dark wall on the street, a low-pitched roof behind it.
    p.append(part(s.ring([(-60.0, 37.7), (-3.5, 37.7), (-3.5, 67.0), (-60.0, 67.0)]), 0, 7.4, 1.6, 'gabled'))
    p.append(part(s.ring([(-52.0, 67.0), (-3.5, 67.0), (-4.0, 85.3), (-16.0, 89.3), (-15.9, 84.0), (-36.0, 83.8),
                          (-36.1, 81.2), (-44.1, 79.9), (-52.0, 77.7)]), 0, 5.0))
    p.append(part(s.ring([(-3.5, 37.7), (1.2, 37.7), (8.6, 42.7), (9.4, 44.1), (6.5, 49.2), (6.2, 52.7), (-3.5, 52.5)]), 0, 4.2))
    p.append(part(s.ring([(-44.1, 79.9), (-38.9, 81.2), (-37.6, 92.2), (-32.7, 93.1), (-29.1, 91.1), (-26.6, 95.5),
                          (-35.0, 100.3), (-38.3, 100.4), (-42.2, 97.1)]), 0, 3.8))
    o = [s.ring([(-44.1, 79.9), (-52.0, 77.7), (-51.8, 67.2), (-60.0, 67.0), (-59.4, 36.7), (-68.5, 36.3),
                 (-68.2, 25.3), (-59.5, 25.3), (-59.2, 10.9), (-60.9, 10.9), (-60.7, -4.7), (-63.1, -4.9),
                 (-62.9, -11.8), (-25.1, -11.3), (-13.9, -11.6), (-14.0, -4.4), (-3.2, -4.2), (-3.2, -5.1),
                 (6.1, -5.2), (5.9, 13.2), (-2.7, 13.0), (-2.8, 26.4), (6.8, 26.4), (6.7, 37.7), (1.2, 37.7),
                 (8.6, 42.7), (9.4, 44.1), (6.5, 49.2), (6.2, 52.7), (-3.5, 52.5), (-4.0, 85.3), (-10.1, 89.2),
                 (-16.0, 89.3), (-15.9, 84.0), (-36.0, 83.8), (-36.1, 81.2), (-38.9, 81.2), (-37.6, 92.2),
                 (-32.7, 93.1), (-29.1, 91.1), (-26.6, 95.5), (-35.0, 100.3), (-38.3, 100.4), (-42.2, 97.1)]),
         s.ring([(-34.9, 25.7), (-19.3, 26.0), (-19.1, 11.8), (-34.7, 11.6)])]
    mark = ['###########',
            '###########',
            '#.#.#######',
            '#.#.##....#',
            '#.#.##....#',
            '#.#.#######']
    # From Norrie Street, from the south-west: the bar on its posts on the left, the dark wall on the right.
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
