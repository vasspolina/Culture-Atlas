"""Museo de Arte del Tolima (MAT), Carrera 7 no. 5-93, Ibagué, Colombia (opened 2003).

A low museum of board-marked concrete at the head of a small park: a blind concrete box that carries the name, beside it a
glazed entrance hall under a raking concrete canopy, and long flat-roofed galleries running back to the northeast.
Measured: the roofs, from the Esri satellite picture (tile pixels, 0.1 m each, from the record's pin). OpenStreetMap's block
here is a neighbour's shape and the museum's mixed, 2 to 3 m off, so it is not used. Seen in one photograph (Wikimedia
Commons and Flickr): the entrance from the park, from the south. Estimated from the door and the lifts of the concrete:
the heights of the box and the hall. Guessed: the heights of the galleries behind, seen only from above.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 4.450066, -75.243301)
    q = lambda *pts: s.ring([((x - 500) * 0.1, (y - 500) * 0.1) for x, y in pts])
    part, p = h.part, []
    # The concrete box with the name.
    p.append(part(q((312, 458), (388, 368), (455, 420), (386, 510)), 0, 6.0))
    # The entrance hall: glass, louvres above it, and the canopy that rises to the corner nearest the park.
    p.append(part(q((455, 385), (524, 440), (478, 512), (410, 470)), 0, 3.4))
    p.append(part(q((450, 380), (530, 442), (482, 518), (404, 472)), 3.4, 5.6))
    p.append([[q((444, 374), (538, 442), (486, 527), (396, 474))], 5.6, 7.2, 1.0, 'skillion', 325, 0])
    # The galleries: a long hall on the northwest side, its strip of skylight, the middle rooms.
    p.append(part(q((510, 195), (552, 222), (440, 385), (388, 360)), 0, 5.6))
    p.append(part(q((552, 262), (628, 338), (545, 440), (455, 385)), 0, 4.8))
    p.append(part(q((528, 286), (542, 297), (471, 392), (456, 380)), 4.8, 5.7))
    # The walled sculpture court on the street side.
    p.append(part(q((622, 338), (632, 346), (556, 446), (545, 440)), 0, 3.2))
    p.append(part(q((556, 446), (600, 470), (597, 476), (552, 452)), 0, 2.8))
    p.append(part(q((638, 352), (644, 356), (602, 476), (596, 472)), 0, 2.8))
    # The service end at the north.
    p.append(part(q((522, 158), (600, 200), (560, 262), (505, 200)), 0, 4.4))
    p.append(part(q((545, 105), (612, 143), (588, 192), (522, 158)), 0, 5.0))
    mark = ['.........##',
            '.......####',
            '.....######',
            '#####......',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#']
    o = q((312, 458), (388, 360), (510, 195), (522, 158), (545, 105), (612, 143), (600, 200), (562, 262), (644, 356),
          (602, 476), (552, 452), (486, 527), (404, 480), (386, 510))
    return {'o': [o], 'p': p, 'v': 345, 'g': mark}
