"""Den of Espionage Museum, Tehran: the chancery of the former United States embassy on Taleghani Avenue (Ides van
der Gracht, designed 1948, finished about 1951; "Henderson High" to its staff), seized in 1979 and shown since as a
museum.

OpenStreetMap maps the chancery (way 460135466, "Former US Embassy") as a bar about 75 m by 17 m running east and west,
with a small block on its north (garden) side, and no heights; the pin stands on it. The outline is kept. Seen in
photographs (Wikimedia Commons: the south front from Taleghani Avenue, 2017; the long brick front seen through the
railings of the compound wall): a long, low, two-storey brick building with a low roof behind a thin eave, and in the
middle of the south front a taller stone entrance block with two columns, standing a little forward of the wings.
Published: the two storeys, the brick, the architect and dates. Estimated from the 2017 photograph, scaled by the
mapped length: the wings 9 m to the eave and 10.5 m to the roof, the entrance block about 11 m wide, 12 m high and
2.3 m proud of the front. The north block is given the eave height, unseen. The entrance block is set over the middle
of the north block, as the mapped outline suggests a symmetrical plan.

`along` runs east (bearing 88), with the south front; `out` runs south, toward Taleghani Avenue; the front's face is at
out = 8.2.
"""

OUTLINE = [[51.4240948, 35.7076363], [51.4237172, 35.7076256], [51.4237159, 35.7076574], [51.4236151, 35.7076545],
           [51.4236163, 35.7076262], [51.4232631, 35.7076161], [51.4232697, 35.7074646], [51.4241012, 35.7074883],
           [51.4240948, 35.7076363]]


def draw(h):
    s = h.site(88)
    part = h.part
    p = []
    # The two brick wings, two storeys under a low hipped roof.
    p.append(part(s.box(-37.4, -6.5, -8.6, 8.2), 0, 10.5, 1.5, 'hipped'))
    p.append(part(s.box(4.7, 37.8, -8.3, 8.2), 0, 10.5, 1.5, 'hipped'))
    # The middle of the bar, behind the entrance.
    p.append(part(s.box(-6.5, 4.7, -8.5, 8.2), 0, 10.5, 1.5, 'hipped'))
    # The block on the garden side.
    p.append(part(s.box(-5.5, 3.7, -11.8, -8.3), 0, 9.0))
    # The stone entrance block on the south front, taller and standing forward.
    p.append(part(s.box(-6.5, 4.7, -6.0, 8.6), 0, 12.0))
    # Its front: solid ends, and between them the porch, open below the lintel at 7.5 m.
    p.append(part(s.box(-6.5, -3.2, 8.6, 10.5), 0, 12.0))
    p.append(part(s.box(1.4, 4.7, 8.6, 10.5), 0, 12.0))
    p.append(part(s.box(-3.2, 1.4, 8.6, 10.5), 7.5, 12.0))

    mark = ['....###....',
            '....###....',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###']
    # From Taleghani Avenue, looking north at the brick front and its entrance.
    return {'o': [OUTLINE], 'p': p, 'v': 358, 'g': mark}
