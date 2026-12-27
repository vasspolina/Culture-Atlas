"""Skissernas Museum, Lund: a cluster of buildings joined into one museum over a century.

West to east: the bent weathering-steel entrance and restaurant by Elding Oscarson (2017), the tall concrete hall with its
rooflights and its glazed end toward the park, the old gymnasium on Finngatan behind a long wall, two flat top-lit halls,
and on Sölvegatan the 1988 extension and the gabled corner house (Carl Andrén, 1921).

Plan: the architects' ground plan and site plan (urbanNext), scaled and placed on OpenStreetMap's outline, which leaves the
corner house as a separate building. Forms: their drawn bird's-eye view, and photographs of the west, north and east sides
(ArchDaily, urbanNext, Wikimedia Commons). Heights are estimated from the photographs against the plan's widths: steel 8 m
and 4.6 m, hall 11.5 m, corner house 8.7 m to the eaves and 13.9 m to the ridge. The south side of the east half was not seen.

`along` runs south-east with Finngatan, from the park to Sölvegatan; `out` south-west, away from Finngatan.
"""


def draw(h):
    b = 121.5
    s = h.site(b, 55.707777, 13.198333)
    part, box = h.part, s.box
    outer = s.ring([(-34.8, -17), (-30.2, -18), (-24, -18.4), (31.7, -18.4), (31.7, 11.8), (-18.6, 11.8), (-25, 12), (-29.6, 12.9),
                    (-34.8, 14.8), (-38.1, 8.6), (-34.4, 6.6), (-38.6, -4.3), (-31.6, -6.4)])
    p = []
    # The steel entrance hall, two storeys, and the low restaurant bent away from it.
    p.append(part(s.ring([(-34.8, -17), (-32.6, -17.6), (-30.2, -18), (-27.2, -18.3), (-24, -18.4), (-24, -7.4), (-28, -7.1), (-31.6, -6.3)]), 0, 8.0))
    p.append(part(s.ring([(-38.6, -4.3), (-35, -5.5), (-31.6, -6.3), (-28, -7.1), (-24, -7.4), (-18.6, -7.5), (-18.6, 4.9), (-24.2, 4.8), (-28.4, 5.1),
                          (-31.5, 5.7), (-34.4, 6.6)]), 0, 4.6))
    # The low glazed shop between the steel and the concrete, the door canopy, and the terrace.
    p.append(part(box(-24, -18.6, -18.3, -7.5), 0, 3.4))
    p.append(part(s.ring([(-34.6, -9.6), (-32.4, -10.1), (-31.7, -6.6), (-33.7, -6)]), 2.7, 3.2))
    p.append(part(s.ring([(-34.4, 6.6), (-28.4, 5.1), (-18.6, 4.9), (-18.6, 11.8), (-25, 12), (-29.6, 12.9), (-34.8, 14.8), (-38.1, 8.6)]), 0, .5))
    # The tall concrete hall, its glazed end hung over the door, and two rows of rooflights.
    p.append(part(box(-18.6, -8.1, -18.4, 4.9), 0, 11.5))
    p.append(part(box(-18.6, -8.1, 4.9, 11.8), 0, 5.4))
    p.append(part(box(-18.3, -8.1, 4.9, 11.5), 5.4, 11.0))
    p.append(part(box(-18.6, -8.1, 4.9, 11.8), 11.0, 11.5))
    for a in (-17.8, -11.2):
        for o in (-17, -10, -3):
            p.append(part(box(a, a + 2.2, o, o + 4.8), 11.5, 12.3))
    # The old gymnasium along Finngatan.
    gym = part(box(-8.1, 20.8, -18.4, -7.4), 0, 10.2, 3.0, 'gabled')
    gym[5] = b + 90
    p.append(gym)
    p.append(part(box(16, 19.5, -11, -8.5), 8.5, 11.2))
    # The flat halls behind it: the middle one a little higher, the front strip.
    p.append(part(box(-8.1, 20.8, -7.4, 4.9), 0, 11.0))
    p.append(part(box(-8.1, 20.8, 4.9, 11.8), 0, 10.4))
    # Sölvegatan: the flat 1988 extension, and the corner house with its stepped gable on Finngatan.
    p.append(part(box(20.8, 31.7, 1.2, 11.8), 0, 9.6))
    p.append(part(box(22.5, 26.5, 2, 6.5), 9.6, 11.4))
    house = part(box(20.8, 31.7, -18.4, 1.2), 0, 13.9, 5.2, 'gabled')
    house[5] = b
    p.append(house)
    for half, z in ((5.45, 9.6), (.95, 14.9)):
        p.append(part(box(26.25 - half, 26.25 + half, -18.5, -17.9), 0, z))

    # Its mark: the tall steel cube with its scattered windows, the low bent wing, the concrete hall behind.
    mark = ['.....######',
            '######....#',
            '#.##.#....#',
            '####.######',
            '#.#########',
            '#.##.#.##.#',
            '####.#.##.#',
            '####.######']
    # From the park, looking east along Finngatan.
    return {'o': [outer], 'p': p, 'v': 98, 'g': mark}
