"""Neues Museum, Berlin (Friedrich August Stueler, 1843 to 1855; war ruin restored and completed by David Chipperfield
Architects with Julian Harrap, 1997 to 2009).

OpenStreetMap outlines the museum well (way 18578139: the two courts, the central stair hall, the north-east corner
risalit and the two domes as parts), but stands every part at 12.8 m, so it read as a low slab. Here the outline is
kept and the parts are given heights from published figures and photographs (Wikimedia Commons: the east front from
the Kolonnadenhof, its south half with Chipperfield's brick south-east risalit, and the view of the colonnades from the
Berliner Dom).

Published: about 105 by 40 m on plan, long side along the Kupfergraben (the mapped outline gives 104 by 40); the stair
hall, a central risalit with flat temple gables to east and west, rises to about 31 m (German Wikipedia; Google Arts &
Culture gives H 31 m); three storeys; two courts, the Egyptian to the north and the Greek to the south, both under glass;
on the east front two windowless corner risalits under low domes, none on the west.
Estimated from the photographs: the wings to the cornice 22 m under a low roof to 24 m; the corner risalits 23.5 m, their
domes to 27.5 m; the stair hall to its eaves 27 m; the glass over the courts at 16 m; the Doric colonnade in front of
the east front (as OpenStreetMap maps its roof, 6.5 m deep) 7 m.

`along` runs north-north-west (321 degrees) up the building, from the south end (along = -52) to the north end
(along = 55); `out` runs east-north-east, from the west front on the Kupfergraben (out = -20) to the east front on the
Kolonnadenhof (out = 19 to 21). The stair hall lies between along = -9 and 11.
"""


def draw(h):
    s = h.site(321.2, 52.52016, 13.39774)
    part = h.part
    R = s.ring
    outline = R([(-48.8, -19.4), (51.1, -20.0), (51.3, 5.8), (54.8, 5.7), (54.9, 20.3), (41.0, 20.4), (41.0, 18.8),
                 (10.7, 19.0), (10.8, 21.1), (-9.0, 21.2), (-9.1, 18.8), (-52.3, 19.2)])
    greek = R([(-8.6, -8.3), (-32.4, -8.7), (-32.7, 6.7), (-9.1, 7.0)])
    egyptian = R([(34.5, -8.4), (11.0, -8.3), (11.2, 7.1), (34.5, 7.2)])
    # The wings, to the cornice, around the two courts.
    p = [[[outline, greek, egyptian], 0, 22.0, 0, '', None, 0]]
    # Their low roofs, one over each wing.
    p.append(part(s.box(-49.5, 51.0, -19.5, -8.4), 22.0, 24.0, 2.0, 'gabled'))    # west, on the Kupfergraben
    p.append(part(s.box(-51.5, 41.0, 7.0, 18.9), 22.0, 24.0, 2.0, 'gabled'))      # east, on the Kolonnadenhof
    p.append(part(s.box(34.5, 51.0, -8.4, 7.0), 22.0, 24.0, 2.0, 'hipped'))       # north, between the court and the end
    p.append(part(s.box(-49.5, -32.6, -8.6, 7.0), 22.0, 24.0, 2.0, 'hipped'))     # south
    # The courts under glass.
    p.append(part(greek, 0, 16.0))
    p.append(part(egyptian, 0, 16.0))
    # The stair hall across the whole width, with its temple gables to east and west.
    p.append(part(R([(-9.1, 18.8), (-8.0, -19.7), (10.0, -19.7), (10.7, 19.0), (10.8, 21.1), (-9.0, 21.2)]),
                  0, 31.0, 4.0, 'gabled'))
    # The two corner risalits of the east front, each under a low dome.
    p.append(part(R([(41.0, 5.8), (54.8, 5.7), (54.9, 20.3), (41.0, 20.4)]), 0, 23.5))
    p.append(part(s.circle(47.3, 12.9, 5.3), 23.5, 27.5, 4.0, 'dome'))
    p.append(part(R([(-38.4, 5.8), (-51.6, 5.8), (-52.3, 19.2), (-38.4, 19.0)]), 0, 23.5))
    p.append(part(s.circle(-45.2, 12.3, 5.3), 23.5, 27.5, 4.0, 'dome'))
    # The Doric colonnade along the east front, as the court's colonnade continues past it.
    p.append(part(s.box(-51.0, 52.4, 19.0, 25.5), 0, 7.0))
    # Its mark: the east front, the gabled stair hall between the two domed corners, over the colonnade.
    mark = ['.....#.....',
            '....###....',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Kolonnadenhof, looking west-south-west at the east front.
    return {'o': [outline], 'p': p, 'v': 231, 'g': mark}
