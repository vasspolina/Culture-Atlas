"""Okada Museum of Art, 493-1 Kowakudani, Hakone.

A square stone-faced hall is set into the hillside, with a wide dark roof that rises gently towards the hill and drops steeply over the
street front, a box with one huge window and behind it the painted wind and thunder gods. A terrace and a long roofed foot bath run along
it, and a gatehouse with a tilted slab roof stands at the northern end.
Plan: OpenStreetMap (way 1171461120), the same as the PLATEAU city model (Hakone, 2020); smaller parts from the mapping agency's aerial picture.
Measured: the city model gives the roof 20.7 m at its middle and 22.5 m at most above 621.5 m over the sea, and the gatehouse 6.9 m; the
terrace lies at 620.2 m and the ground behind the hall at 632.7 m (1 m laser). Heights here are from the terrace: roof 20.6 to 23.8 m.
The front eaves (15.5 m) and the top of the steep slope come from fitting a camera to a photograph from the terrace, good to about
1 m. The planted entrance block (5.8 m) is judged by eye and its depth is a guess. The hill that hides the lower
half of the hall at the back is not drawn; nor is the sculpture on the terrace, nor the tea house and garden above.
`along` runs east-north-east, towards the street (bearing 68), `out` runs south-south-east.
"""


def draw(h):
    s = h.site(68, 35.23808333, 139.04611111)
    part, box = h.part, s.box
    p = []
    # The hall, its roof rising to the back, and the box with the great window under the steep front slope.
    p.append(part(box(-17.2, 23, -27.7, 17.9), 0, 20))
    p.append([[box(-18, 23, -28.8, 19)], 20, 23.8, 3.2, 'skillion', 68, 0])
    p.append(part(box(23, 27, -26, 16.5), 0, 15))
    p.append([[box(23, 27.7, -28.8, 19)], 15, 20.6, 5, 'skillion', 68, 0])
    # The entrance block under its planted top, north of the hall.
    p.append(part(box(20, 29.5, -49, -27.7), 0, 5.8))
    # The foot bath: a back wall on the street side and a flat roof on posts.
    p.append(part(box(41, 41.5, -28, 18), 0, 3.2))
    p.append(part(box(37.8, 41, -26.5, 16), 2.7, 2.9))
    for i in range(8):
        o = -26.2 + i * 6
        p.append(part(box(37.9, 38.1, o - 0.1, o + 0.1), 0, 2.7))
    # The gatehouse: two walls of stone with the door between, and the tilted roof.
    p.append(part(box(33, 43.4, -54, -50.2), 0, 4.2))
    p.append([[box(31.6, 44.6, -55.2, -49.2)], 4.2, 5.8, 1.2, 'skillion', 248, 0])
    o = [s.ring([(-17.2, -27.7), (20, -27.7), (20, -49), (29.5, -49), (29.5, -27.7), (27, -27.7), (27, 16.5), (23, 16.5), (23, 17.9), (-17.2, 17.9)]),
         box(31.6, 44.6, -55.2, -49.2)]
    # The front: the wide roof over the one great window.
    mark = ['.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # From the terrace by the gatehouse.
    return {'o': o, 'p': p, 'v': 222, 'g': mark}
