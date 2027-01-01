"""Dockyard Museum, Nelson's Dockyard, English Harbour, Antigua. The Naval Officer's House of 1855, often called the
Admiral's House, a timber house in the Georgian naval dockyard (a World Heritage Site since 2016); the museum of the
dockyard is kept here by the National Parks Authority.

A two-storey timber house, 21.7 m long and 13.4 m wide, with a two-tier verandah across its front and down both
long sides, under two shingled hipped roofs that run side by side down its length. The front, with the sign, is the
narrow north-east end, which looks over a garden with cannon to the dockyard road. Sources: OpenStreetMap way
220179650 (named "Dockyard Museum", tourism=museum, used as the outline), Esri aerial imagery (the two roofs side by
side), and photographs of the front with the sign DOCKYARD MUSEUM on the verandah and of one long side
(beachhousesantigua.com, copperandlumberhotel.com, alamy.com, paradise-islands.org, saltertonartsreview.com).

Published: none of the dimensions. From the mapped outline: the plan, verandah included. Read from the photographs
by counting storeys against the doors (about 2.1 m): the verandah's roof 6.4 m (two storeys on a low base), the
house's eaves 7 m, the two roofs to 9.2 m; the verandah about 2.4 m deep. The front is taken to be the north-east
end because the dockyard road bends round that end on the map, as it does in the photographs, and the sail loft seen
behind the house's right side in one photograph is mapped to the west. Whether the verandah also crosses the back
is not shown by the photographs; the house is drawn flush there.

`along` runs east and `out` south from the record's pin, which is about 20 m north of the house; the house stands at
17.00789, -61.76535.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    a, b, c, d = (-19.8, 21.6), (-4.0, 6.7), (5.1, 16.5), (-10.7, 31.3)     # west, north, east, south corners
    u, n = (-0.7275, 0.686), (0.681, 0.733)                                # back from the front, across the front

    def at(t, w):
        return (b[0] + u[0] * t + n[0] * w, b[1] + u[1] * t + n[1] * w)
    p = []
    # The two-tier verandah, as one low box round the house.
    p.append(part(s.ring([a, b, c, d]), 0, 6.4))
    # The house inside it, under its two hipped roofs side by side.
    p.append(part(s.ring([at(2.4, 2.4), at(2.4, 6.69), at(21.72, 6.69), at(21.72, 2.4)]), 0, 9.2, 2.2, 'hipped'))
    p.append(part(s.ring([at(2.4, 6.69), at(2.4, 10.97), at(21.72, 10.97), at(21.72, 6.69)]), 0, 9.2, 2.2, 'hipped'))
    g = [
        '...........',
        '...........',
        '..##...##..',
        '.####.####.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [s.ring([a, b, c, d])], 'p': p, 'v': 227, 'g': g}
