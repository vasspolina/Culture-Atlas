"""Tacoma Art Museum, 1701 Pacific Avenue (Antoine Predock, 2003; Haub Family Galleries, Olson Kundig, 2014).

From OpenStreetMap's footprint (way 24656997, which takes in both buildings), Bing aerial imagery of the roofs, an
aerial photograph from the west (Wikimedia Commons, "The Tacoma Art Museum, Tacoma, Washington.jpg"), photographs of
the Pacific Avenue front (Bluffton University's Sullivan pages, with the museum's floor plan) and of the Kundig wing
(Dezeen, 2015). Predock's building is a long stainless-steel bar along the old Prairie Line rail cut, with a
trapezoid of galleries to its east round an open stone garden. Its short south end, a two-storey box with a glass wall
and a terrace over the loggia, is the old front to Pacific Avenue. Kundig's low dark wing runs south from it along
Pacific Avenue under a canopy that straddles the two.
Published: the Kundig canopy 34 ft (10.4 m) high; the wing's sliding screens 17 ft; 50,000 sq ft (Predock) and
16,000 sq ft (Kundig). Estimated from the photographs: the front box 12.5 m, the bar 13.5 m, the tall block at its
north end 17.5 m, the north wing 14.5 m with its glass box at 4.5 to 10 m, the galleries 12 m, the Kundig wing 6.5 m.
The court is placed from the aerial imagery.
`along` runs up the bar's west face, NNE (bearing 18.5), from its south-west corner; `out` runs east-south-east into
the building. The Kundig wing is laid out in a second frame `w` along Pacific Avenue (bearing 351).
"""


def draw(h):
    s = h.site(18.5, 47.247382, -122.437027)
    part = h.part
    p = []
    # Predock's front box to Pacific Avenue: the glass half full height; over the loggia a terrace and a cantilevered roof.
    p.append(part(s.box(0, 14, 0, 12), 0, 12.5))
    p.append(part(s.box(0, 14, 12, 22), 0, 5.5))
    p.append(part(s.box(6, 14, 12, 22), 5.5, 11.6))
    p.append(part(s.box(0, 14, 12, 22), 11.6, 12.5))
    # The long bar along the rail cut, with a lower strip on its east side as far as the galleries.
    p.append(part(s.box(14, 52, 0, 13), 0, 13.5))
    p.append(part(s.box(14, 30.6, 13, 22.3), 0, 11.0))
    # The tall block at the bar's north end and the north wing beyond it, with its glass box hung on the west face.
    p.append(part(s.box(52, 83, 0, 14), 0, 17.5))
    p.append(part(s.ring([(83, 0), (101.8, 0), (101.7, 19.7), (83, 31.7)]), 0, 14.5))
    p.append(part(s.box(86, 102.5, -2.5, 0), 4.5, 10.0))
    # The galleries east of the bar, round the open stone garden (along 43 to 59, out 23 to 37).
    p.append(part(s.ring([(30.6, 13), (43, 13), (43, 46.6), (30.6, 22.5)]), 0, 12.0))
    p.append(part(s.box(43, 59, 14, 23), 0, 12.0))
    p.append(part(s.ring([(43, 37), (59, 37), (59, 47.0), (47.1, 54.6), (43, 46.6)]), 0, 12.0))
    p.append(part(s.ring([(59, 14), (83, 14), (83, 31.7), (59, 47.0)]), 0, 12.0))
    p.append(part(s.box(43, 59, 23, 37), 0, 0.6))
    # The Kundig wing along Pacific Avenue, from the junction south: one low box with a covered walk on its street side.
    sw, ne = s.at(-37.3, 25.8), s.at(15.3, 22.1)
    w = h.site(351, sw[1], sw[0])
    a1, o1 = w.of(ne)
    p.append(part(w.box(0, a1, -0.5, o1), 0, 6.5))
    p.append(part(w.box(0, a1 - 12, -3.5, -0.5), 3.2, 3.6))
    # The canopy at the entrance: a stainless roof plate at 34 ft on slim posts, its screen hung on the street sides.
    p.append(part(s.box(-9, 5, -5, 10), 9.4, 10.4))
    p.append(part(s.box(-9, 5, -5, -4.4), 5.6, 9.4))
    p.append(part(s.box(-9, -8.4, -4.4, 10), 5.6, 9.4))
    for a, o in ((-8.7, -4.7), (4.7, -4.7), (-8.7, 9.7)):
        p.append(part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0, 9.4))
    # The ground both buildings cover, as OpenStreetMap outlines it.
    o = s.ring([(0, 0), (101.8, 0), (101.7, 19.7), (47.1, 54.6), (30.6, 22.5), (15.3, 22.1),
                (-27.2, 44.8), (-37.3, 25.8), (-0.7, 6.4)])
    # Its mark: seen from Pacific Avenue, the tall block over the bar, the canopy's frame, the low wing running south.
    mark = ['..###......',
            '#####......',
            '#####.####.',
            '#####.#..#.',
            '#####.#####',
            '###########']
    # The camera looks east from Pacific Avenue at the front, the canopy and the Kundig wing, the bar receding left.
    return {'o': [o], 'p': p, 'v': 80, 'g': mark}
