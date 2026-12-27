"""El Nasr Museum of Modern Art, Port Said: the rooms inside the base of the Martyrs' Memorial, the tall obelisk in
Martyrs' Garden on 23 July Street (memorial 1957 or 1958, sources disagree; museum opened 25 December 1995).

A low square block on a stepped terrace, with the obelisk rising from the middle of its roof. The entrance is on the
south, under two flat canopies either side of the wall that carries the museum's name; a stair climbs to the roof on the
north.

OpenStreetMap maps no building here. Scaled from the satellite view (Esri): the plan of the block (30.6 by 29.5 m), the
terrace, the canopies, the stair, the obelisk's foot (about 3.3 m). Estimated from photographs (babmsr.com, dostor.org,
Flickr): the block 3.2 m above the terrace; the obelisk, about nine times as tall as it is wide, so near 31 m: right to
perhaps 4 m. No published height was found. The record's first pin stood about 355 m further east.

`along` runs east (bearing 101) with the entrance wall, `out` runs south, towards the visitor; (0, 0) is the obelisk.
"""


def draw(h):
    s = h.site(101.3, 31.2677059, 32.3040856)
    part, box = h.part, s.box
    p = [
        # The terrace and its steps.
        part(box(-26.7, 22.7, -27.2, 27.2), 0, .3),
        part(box(-25.5, 21.5, -26, 26), .3, .7),
        # The block that holds the museum, open on the north where the stair comes up.
        part(box(-16, 14.6, -10.6, 13.5), .7, 3.6),
        part(box(-16, -4.3, -16, -10.6), .7, 3.6),
        part(box(2.6, 14.6, -16, -10.6), .7, 3.6),
        # Its coping.
        part(box(-16.2, 14.8, 12.9, 13.7), 3.6, 4.0),
        part(box(-16.2, -15.6, -16.2, 12.9), 3.6, 4.0),
        part(box(14.2, 14.8, -16.2, 12.9), 3.6, 4.0),
        # The two canopies by the entrance and the wall between them.
        part(box(-12.8, -7, 13.5, 20), 3.0, 3.4),
        part(box(5.9, 11.7, 13.5, 20), 3.0, 3.4),
        part(box(-12.6, -12.2, 13.5, 19.6), .7, 3.0),
        part(box(11.1, 11.5, 13.5, 19.6), .7, 3.0),
        # The obelisk's foot.
        part(box(-2.2, 2.2, -2.2, 2.2), 3.6, 4.1),
    ]
    # The stair on the north, from the terrace to the roof.
    for k in range(5):
        p.append(part(box(-4.3, 2.6, -19 + 1.7 * k, -10.6), .7 + .55 * k, round(1.25 + .55 * k, 2)))
    # The shaft, narrowing to under half its width, and its point.
    n = 10
    for k in range(n):
        w = (3.3 - 1.75 * k / (n - 1)) / 2
        p.append(part(box(-w, w, -w, w), round(4.1 + 2.89 * k, 2), round(4.1 + 2.89 * (k + 1), 2)))
    p.append(part(box(-.78, .78, -.78, .78), 33, 34.6, 1.6, 'pyramidal'))
    outline = s.box(-26.7, 22.7, -27.2, 27.2)
    # Its mark: the obelisk on its low block.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '.#########.',
            '.##.###.##.',
            '###########']
    # From the entrance side, looking a little west of north.
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
