"""Apsley House, 149 Piccadilly, London: the Duke of Wellington's house at Hyde Park Corner. Robert Adam,
1771-78, enlarged for Wellington by Benjamin Dean Wyatt from 1819 (Wikipedia).

Sources: OpenStreetMap for the plan; the Environment Agency's 1 m lidar surface model for every roof height, taken above the
forecourt (16.9 m above sea level); photographs on Flickr of the front to Piccadilly, of the west front from Hyde Park and of
the south-west corner; Esri's aerial picture for the roofs.
Measured: the plan (30.9 m of front, 28 m deep), the parapets (18.4 m), the pediment (20.2 m), the slate hip over the long
west wing (19.7 m), the lower north-east wing (17.2 m, its roof 18.2 m), the staircase lantern and the chimneys (20 to 21 m).
Read off the square-on photograph of the front: the band over the arches (6.9 m), the columns and the cornice. Estimated: the
depth of the recess behind the columns, the balcony's depth. The garden side was seen only from above.
`along` runs east-north-east up Piccadilly (bearing 71); `out` runs from the garden to the forecourt.
"""


def draw(h):
    s = h.site(71, 51.503472222, -0.151666666)
    b, part = s.box, h.part
    west, east = -18.4, 12.5
    body = [(west, 11.9), (12.5, 11.6), (12.4, 0), (17.4, -0.5), (17.3, -16.0), (5.8, -15.8), (5.8, -10.7), (-7.7, -10.8), (-7.7, -15.9), (west, -16.1)]
    p = [
        # The rusticated ground floor, with a band over it.
        part(s.ring([(a + (-0.25 if a < 0 else 0.25), o + (0.25 if o > 5 else 0)) for a, o in body]), 0, 6.9),
        # The long west wing (the Waterloo Gallery), its cornice and slate hip.
        part(b(west, -9.2, -16.1, 11.9), 6.9, 18.4),
        part(b(west - 0.7, -9.2, -16.7, 12.5), 16.3, 17.2),
        part(b(west + 1.0, -10.6, -15.0, 8.0), 18.4, 19.7, 1.3, 'hipped'),
        # The middle of the house and the bays east of the portico.
        part(b(-9.2, 7.6, -10.7, 11.0), 6.9, 18.8),
        part(b(-9.2, 5.8, -11.3, -10.7), 16.3, 17.2),
        part(b(3.3, east, 0, 11.6), 6.9, 18.6),
        part(b(3.3, east + 0.7, 0, 12.2), 16.3, 17.2),
        # The lower north-east wing, with the raised parapet on its garden side.
        part(b(5.8, 17.3, -16.0, -0.4), 6.9, 17.2),
        part(b(5.8, 17.9, -16.6, 0.1), 16.0, 16.8),
        part(b(5.8, 17.3, -16.0, -15.3), 17.2, 18.7),
        part(b(8.4, 15.6, -14.4, -4.0), 17.2, 18.2, 1.0, 'hipped'),
        # The balcony along the park front.
        part(b(west - 1.2, west, -10.3, 6.1), 6.6, 7.0),
        # The lantern over the stairs, the skylight beside it, and the chimneys.
        part(s.circle(1.0, -2.0, 1.7, 16), 18.8, 20.9, 1.0, 'dome'),
        part(b(2.2, 6.0, -1.0, 1.8), 18.8, 20.7, 0.9, 'hipped'),
        part(b(-5.2, -3.4, -7.8, -5.2), 18.8, 21.0),
        part(b(-10.6, -8.8, -5.6, -3.6), 18.4, 20.4),
        part(b(-10.6, -8.8, 2.6, 5.0), 18.4, 20.5),
        part(b(5.2, 6.2, -6.2, -3.4), 18.8, 20.0),
    ]
    # The portico: three arches below, four columns above, an entablature and the pediment, whose roof runs back over the house.
    p0, p1, front = -9.2, 3.3, 13.8
    c = (p0 + p1) / 2
    step = 3.75
    edges = [p0 - 0.1] + [c + i * step + d for i in (-1, 0, 1) for d in (-1.25, 1.25)] + [p1 + 0.1]
    for i in range(0, 8, 2):
        p.append(part(b(edges[i], edges[i + 1], 11.6, front), 0, 5.4))
    p.append(part(b(p0 - 0.1, p1 + 0.1, 11.6, front), 5.4, 6.9))
    for i in (-1.5, -0.5, 0.5, 1.5):
        p.append(part(s.circle(c + i * step, 13.1, 0.55, 14), 6.9, 15.4))
    p.append(part(b(p0, p1, 11.0, front), 15.4, 16.6))
    p.append(part(b(p0 - 0.6, p1 + 0.6, 11.0, front + 0.6), 16.6, 17.4))
    p.append([[b(p0 - 0.6, p1 + 0.6, 4.6, front + 0.5)], 17.4, 20.2, 2.8, 'gabled', 71, 0])
    outline = s.ring([(west, 11.9), (p0, 12.0), (p0, front), (p1, front), (p1, 11.6)] + body[1:])
    # The pediment on four columns over three arches, between two plain bays.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 341, 'g': mark}
