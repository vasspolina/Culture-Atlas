"""Dalslands konstmuseum, Upperud: the long low museum hall, and the old three-storey house beside it that is its cafe.

The hall is a red timber house under one shingled saddle roof, with a cross gable and a small flat porch over the
entrance towards the east end of its south front. The cafe (Bonaparte, said to be an ironworks inn of 1830) stands
end-on to it: a stone ground floor, two timber floors, a steep gabled roof, an outside stair on the west front, a
glazed veranda to the lake and a small wing at the north end.

Both stand about 125 m south of the record's own point, where OpenStreetMap marks the museum and the cafe by name.
Plan: OpenStreetMap's outlines (hall 23.5 m long, cafe 11.2 x 7.6 m). It maps the hall 11.3 m deep, but the satellite
picture shows about 13, used here. No open height survey was found. Heights are measured in photographs whose cameras
were solved from the plan: the hall (eaves 3.6, ridge 7.0, cross gable 5.7 m) in one of its whole south front, the cafe
(eaves 7.4, ridge 10.2 m) as the mean of two from the south-west that differ by 0.7 m. The veranda and the north wing
are read off one picture from the air and good to about a metre. The ground falls gently to the west and is drawn flat.
Chimneys, roof vents, the open deck and the sculpture park are left out.

First frame: `along` runs east with the hall's south front, `out` south from it. Second: `along` runs north with the
cafe's west front, `out` east from it.
"""


def draw(h):
    m = h.site(90, 58.80672, 12.4371)      # east, south
    part, p = h.part, []

    def sloped(s, a0, a1, o0, o1, base, top, roof, shape, way):      # way: the bearing a slope falls to
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = way
        p.append(q)

    # The hall.
    b = 95.4
    lat, lon = m.at(-25.6, -12.9)[::-1]
    s = h.site(b, lat, lon)
    sloped(s, 0, 24.2, -13.2, 0, 0, 7.0, 3.4, 'gabled', b + 90)
    sloped(s, 16.7, 22.9, -5, .1, 3.5, 5.7, 2.1, 'gabled', b)
    p.append(part(s.box(17.5, 22.0, 0, 2.2), 3.1, 3.4))
    for a in (18.2, 21.2):
        p.append(part(s.box(a - .1, a + .1, 1.7, 1.9), 0, 3.1))
    hall = s.ring([(0, -13.2), (24.2, -13.2), (24.2, 0), (0, 0)])

    # The cafe.
    b = 3.1
    lat, lon = m.at(11.4, 14.9)[::-1]
    c = h.site(b, lat, lon)
    sloped(c, 0, 11.2, 0, 7.5, 0, 10.2, 2.8, 'gabled', b + 90)
    sloped(c, 0, 9.2, 7.5, 10.1, 0, 5.0, 1.0, 'skillion', b + 90)      # the glazed veranda
    sloped(c, 11.2, 13.6, 2, 6.6, 0, 4.6, .9, 'skillion', b)           # the north wing
    p.append(part(c.box(3.4, 7.8, -1.7, 0), 1.9, 2.1))                 # the stair's landing, then its two flights
    for k in range(5):
        z = round(.35 * (k + 1), 2)
        p.append(part(c.box(.4 + .6 * k, 1.0 + .6 * k, -1.7, 0), 0, z))
        p.append(part(c.box(10.2 - .6 * k, 10.8 - .6 * k, -1.7, 0), 0, z))
    house = c.ring([(0, 0), (11.2, 0), (11.2, 2), (13.6, 2), (13.6, 6.6), (11.2, 6.6), (11.2, 7.5), (9.2, 7.5), (9.2, 10.1),
                    (0, 10.1)])

    # Its mark: the low hall with its entrance gable, and the tall house beside it.
    mark = ['........#..',
            '.......###.',
            '......#####',
            '......#.#.#',
            '...#..#####',
            '..###.#.#.#',
            '.##########',
            '###.#######',
            '###.###.#.#']
    # From the lawn to the south-west, looking north-east at both.
    return {'o': [hall, house], 'p': p, 'v': 35, 'g': mark}
