"""The King's Gallery (until 2024 the Queen's Gallery), Buckingham Palace, London: the low south-west corner of the palace, on the
site of the chapel bombed in the Second World War, opened as a gallery in 1962 and enlarged by John Simpson, who added the Doric
entrance portico on Buckingham Palace Road; reopened in May 2002 (Wikipedia, the Victorian Web).

Only the gallery is drawn: not the palace beside it, nor the slate-roofed kitchen range to the north-east, whose upper floor
may belong to the gallery (the sources seen do not say).

The outline is OpenStreetMap's part for this corner. Heights are measured on the Environment Agency's 1 m lidar surface model,
above the pavement (5 m); the roofs (the dark hall with its raised skylights, the glazed roof of the entrance hall, the copper
roofs of the portico and of the garden pavilion) were placed on Esri's aerial picture, which lies about 2.3 m towards the road
from the outline. The portico follows the photograph on the Victorian Web: a pediment to the north-east over two pairs of fluted
columns, with more along the road. Its eaves, column height and ridge (7.6 m) are estimated: the lidar shows about 7 m there.
`along` runs from the garden towards the road (bearing 148), `out` runs south-west, away from the palace front.
"""


def draw(h):
    s = h.site(148, 51.4998, -0.142408)
    b, part = s.box, h.part
    p = [
        # The dark-roofed hall, its raised skylights, and the lead flat behind it.
        part(b(-48.6, -29.2, -5.4, 10.0), 0, 10.2),
        part(b(-48.0, -31.0, -4.6, 2.6), 10.2, 11.1, 0.7, 'gabled'),
        part(b(-55.1, -48.6, -7.6, 6.0), 0, 9.4),
        # The rooms between it and the kitchen range, one with a lantern.
        part(b(-36.3, -29.2, -14.8, -5.4), 0, 9.0),
        part(b(-29.2, -20.6, -15.0, -4.8), 0, 10.6),
        part(b(-26.4, -23.6, -12.0, -8.0), 10.6, 11.4),
        part(b(-20.6, -17.8, -10.1, 2.3), 0, 9.2),
        part(b(-29.2, -17.8, -4.8, 11.6), 0, 9.0),
        part(b(-28.4, -19.4, 2.8, 11.4), 9.0, 9.6),
        # The entrance hall under its glazed roof, with its stone front to the road.
        part(b(-17.8, 3.0, 2.4, 11.2), 0, 8.6, 1.0, 'gabled'),
        part(b(2.2, 3.4, 4.2, 9.6), 0, 8.0),
        # The copper-roofed pavilion in the garden.
        part(b(-30.4, -18.2, 11.6, 19.2), 0, 9.0, 0.8, 'hipped'),
        # The portico: the wall it is built against, the beam on its columns, and the copper roof with its pediment.
        part(b(-4.6, 2.7, 1.2, 3.0), 0, 5.6),
        part(b(-4.6, 2.7, -4.7, 3.0), 4.4, 5.6),
        [[b(-5.0, 3.1, -5.3, 3.0)], 5.6, 7.6, 2.0, 'gabled', 148, 0],
    ]
    for a in (-3.9, -2.2, 0.4, 2.0):
        p.append(part(s.circle(a, -4.0, 0.5, 10), 0, 4.4))
    for o in (-2.3, -0.6):
        p.append(part(s.circle(2.0, o, 0.5, 10), 0, 4.4))
        p.append(part(s.circle(-3.9, o, 0.5, 10), 0, 4.4))
    outline = s.ring([(-4.6, -4.7), (2.7, -4.7), (3.0, 11.2), (-18.2, 11.5), (-18.2, 19.2), (-30.4, 19.2), (-30.4, 9.8), (-48.5, 10.4), (-48.7, 6.0),
                      (-55.1, 6.2), (-55.2, -7.6), (-36.4, -8.1), (-36.3, -14.8), (-20.0, -15.4), (-19.8, -10.1), (-17.9, -10.2), (-17.6, 2.3), (-4.6, 2.4)])
    # The Doric portico: pediment, beam, two pairs of columns.
    mark = ['.....#.....',
            '...#####...',
            '.####.####.',
            '###########',
            '###########',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 280, 'g': mark}
