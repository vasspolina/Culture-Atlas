"""Museo de Arte Contemporáneo de Bogotá, Minuto de Dios (Eduardo del Valle and Jairo López; opened in this building 1970).

White, rough-plastered walls that lean and curl like a shell round a spiral ramp: a tall leaning drum, a shoulder that
steps down from it over the red-lipped door, a small cone at its end, and lower curved walls behind on both sides.
Architects and date: Radio Nacional de Colombia and Wikipedia; three floors: Google Arts & Culture.
Measured: the drum, the cone and the curved walls, from the Esri satellite picture (tile pixels, 0.09 m each, from the
record's pin); OpenStreetMap maps a plain quadrilateral. Seen in photographs (Flickr): the southeast front, the southwest
curve, the northeast side. The satellite looks
from the south, so roofs lie about 0.4 m further north for each metre of height; the plan is set back for that. Estimated from the door: every height. The theatre behind is a separate building, left out.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 4.6987, -74.0905)
    q = lambda *pts: s.ring([((x - 500) * 0.09, (y - 500) * 0.09) for x, y in pts])
    c = lambda x, y, r, n=32: s.circle((x - 500) * 0.09, (y - 500) * 0.09, r, n)
    part, p = h.part, []
    # The low brick plinth that spreads into the square.
    p.append(part(q((445, 395), (520, 395), (575, 435), (602, 490), (603, 545), (575, 605), (530, 655), (485, 690), (300, 610), (400, 500)), 0, 0.7))
    # The tall drum, leaning inwards.
    for k in range(6):
        p.append(part(c(440 - k, 552 - k, 6.2 - k * 0.27), 0.7 + k * 1.6, 0.7 + (k + 1) * 1.6))
    # The shoulder: a leaning wall from the drum past the door to the cone; the doorway is cut back under its lip.
    wall = lambda g, end: q((450, 500), (450, 590), (506 - g, 592 - g), (524 - g, 566 - g), *end, (505, 475))
    p.append(part(q((450, 500), (450, 590), (506, 592), (492, 565), (508, 542), (536, 545), (548, 515), (520, 475)), 0.7, 3.4))
    p.append(part(wall(3, [(537, 540), (545, 512), (520, 475)]), 3.4, 5.0))
    p.append(part(wall(6, [(524, 535)]), 5.0, 6.8))
    for k in range(4):
        p.append(part(c(546 - k, 500 - k, 2.1 - k * 0.27, 20), 0.7 + k * 1.75, 0.7 + (k + 1) * 1.75))
    # The southwest curve: a low outer wall, and the higher quarter behind it against the drum.
    p.append(part(q((288, 590), (300, 622), (325, 654), (360, 680), (400, 692), (445, 692), (491, 681), (468, 612), (420, 600), (345, 540)), 0, 4.7))
    p.append(part(q((325, 568), (338, 602), (365, 628), (408, 643), (420, 580), (375, 548)), 4.7, 6.8))
    # The northeast side: two curved bays and the terrace between them and the drum.
    p.append(part(q((372, 412), (392, 401), (416, 397), (438, 403), (440, 520), (400, 510)), 0, 7.6))
    p.append(part(q((441, 408), (465, 428), (440, 510)), 0, 6.4))
    p.append(part(q((458, 432), (488, 442), (513, 463), (522, 480), (505, 520), (440, 530)), 0, 6.0))
    # The concrete fins of the skylight beside the drum's top.
    p.append(part(q((478, 505), (497, 515), (492, 540), (470, 535)), 6.0, 9.0))
    mark = ['...####....',
            '...####....',
            '..######...',
            '..#######.#',
            '..#######.#',
            '###########',
            '####....###',
            '#####.#.###',
            '#####.#.###']
    o = q((372, 412), (416, 395), (520, 395), (575, 435), (602, 490), (603, 545), (575, 605), (530, 655), (491, 690),
          (400, 692), (325, 654), (288, 590), (375, 530))
    return {'o': [o], 'p': p, 'v': 312, 'g': mark}
