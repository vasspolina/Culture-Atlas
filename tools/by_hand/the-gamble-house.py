"""The Gamble House, 4 Westmoreland Place, Pasadena, California (Charles and Henry Greene, Greene & Greene, built
1908-09 for David and Mary Gamble; National Historic Landmark; museum since 1966).

A two-storey Craftsman house of shingle and timber under low-pitched gabled roofs with deep overhangs. Seen from the
front lawn on Westmoreland Place: a front gable wing on the left (south-south-west), the recessed centre with the
Tree of Life entry and a small third-storey attic (the planned billiard room) with its own low gable and a brick
chimney behind it, and on the right (north-north-east) the open sleeping-porch wing, a railed upper porch on posts
under a broad roof. Behind, towards the Arroyo Seco, the rear wing and terrace.

Sources: OpenStreetMap way 386045870 "The Gamble House" (outline traced from Bing, no heights; kept as the outline,
and its offsets give the wings' positions); Wikipedia (third floor billiard room used as an attic, sleeping porches off
three second-floor bedrooms, ceiling heights 8 ft 10 in and 8 ft 8 in); photographs seen: Wikimedia Commons
"Gamble House 2016-1" (the front, straight on) and "Gamble House" (the porch wing from the side, chimney above).
Published: the ceiling heights only. Estimated from the photographs: eaves about 6.4 m, the wings' ridges about 8.8 m,
the attic ridge about 11.2 m, the chimney about 12.5 m, overhangs about 0.9 m, the one-storey bay at the south end.
The rear sleeping porch is placed from the side photograph and is the least sure part.

Frame: h.site(25) at the pin (6 m from the middle of the mapped outline): `along` runs north-north-east with the front,
`out` runs east-south-east towards Westmoreland Place (the front is at out = 13.6), in metres.
"""

OV = 0.9            # roof overhang
EAVE, RIDGE = 6.4, 8.8


def draw(h):
    s = h.site(25)
    part = h.part

    def roof(a0, a1, o0, o1, base, top, rise, shape='gabled'):
        # ridge runs with the longer side of the box
        return part(s.box(a0 - OV, a1 + OV, o0 - OV, o1 + OV), base, top, rise, shape)

    p = [
        # walls
        part(s.box(-9.8, 1.2, -0.5, 13.6), 0, EAVE),        # front gable wing (south-south-west)
        part(s.box(-13.1, -9.7, -0.5, 9.4), 0, 3.4),        # one-storey bay at the south end
        part(s.box(-9.6, 7.6, -11.0, -0.5), 0, EAVE),       # rear wing towards the arroyo
        part(s.box(1.2, 10.2, -6.6, 11.0), 0, EAVE),        # centre, the entry hall
        part(s.box(10.2, 15.8, -6.6, 3.4), 0, EAVE),        # north part behind the porches
        part(s.box(15.8, 19.3, -3.6, 3.4), 0, 3.4),         # ground-floor room under the side porch
        # roofs
        roof(-9.8, 1.2, -0.5, 13.6, EAVE - 0.3, RIDGE, RIDGE - EAVE + 0.3),   # front gable, gable end to the street
        roof(-13.1, -9.7, -0.5, 9.4, 3.2, 4.4, 1.2),
        roof(-9.6, 7.6, -11.0, -0.5, EAVE - 0.3, RIDGE, RIDGE - EAVE + 0.3),
        roof(1.2, 15.8, -6.6, 7.0, EAVE - 0.3, RIDGE, RIDGE - EAVE + 0.3),    # centre roof, ridge with the front
        # attic (billiard room) and chimney
        part(s.box(3.5, 11.5, -2.0, 3.5), EAVE, 9.8),
        roof(3.5, 11.5, -2.0, 3.5, 9.6, 11.2, 1.6),
        part(s.box(9.0, 10.4, -4.4, -3.0), EAVE, 12.5),
        part(s.box(-7.0, -5.8, -11.6, -10.4), EAVE, 10.0),  # rear chimney
        # front and side sleeping-porch wing: floor deck, rail, roof on posts
        part(s.box(10.2, 19.3, 3.4, 13.6), 3.0, 3.4),
        part(s.box(10.2, 19.3, 3.4, 13.6), 0, 0.6),         # terrace plinth
        roof(10.2, 19.3, 3.4, 13.6, 6.1, 7.4, 1.3, 'hipped'),
        part(s.box(15.8, 19.3, -3.6, 3.4), 3.4, 3.6),       # deck of the side porch
        roof(15.8, 19.3, -6.6, 3.4, 6.1, 7.2, 1.1, 'hipped'),
        # rear sleeping porch over the terrace
        part(s.box(7.6, 15.8, -10.0, -6.6), 3.0, 3.4),
        roof(7.6, 15.8, -10.0, -6.6, 6.1, 7.2, 1.1, 'hipped'),
    ]
    for a, o in [(10.4, 13.2), (14.7, 13.2), (19.0, 13.2), (19.0, 8.4), (19.0, 3.6), (19.0, -1.0),
                 (19.0, -3.4), (7.8, -9.8), (11.7, -9.8), (15.6, -9.8)]:
        p.append(part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0, 6.1))
    o_ring = s.ring([(19.3, 13.6), (10.2, 13.7), (10.1, 10.9), (1.3, 11.0), (1.3, 13.5), (-9.8, 13.6), (-9.8, 9.4),
                     (-13.0, 9.5), (-13.1, -0.5), (-9.6, -0.5), (-9.6, -10.8), (1.1, -10.9), (1.1, -11.3),
                     (8.2, -11.3), (7.1, -6.6), (15.9, -6.5), (15.9, -3.6), (15.8, 3.4), (19.3, 3.3)])
    # Its mark: the front, left gable, the attic and chimney in the middle, the porch wing on posts on the right.
    mark = ['......#....',
            '..#..###...',
            '.###.###...',
            '###########',
            '.#########.',
            '.####.##.#.',
            '.####.##.#.']
    # From the front lawn, looking west-north-west at the entry front.
    return {'o': [o_ring], 'p': p, 'v': 295, 'g': mark}
