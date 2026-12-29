"""Museo de Arte Colonial, in the former University of San Carlos, 5a Calle Oriente, Antigua Guatemala.

Measured: the plan, from OpenStreetMap, which maps the rooms one by one round the cloister (52.7 x 46 m), and the
court's opening, the cloister walks' flat roofs and the fountain from Esri World Imagery.
From photographs (Flickr, court and street): the open arcade on heavy piers with a deep frieze and balustrade, a raised
crest in the middle of each side, tiled roofs behind, the small lantern on the south-west room's low dome, and on the
street a parapet with pointed finials either side of a tall portal with a niche.
Estimated: all heights (from the doors and people in those photographs), the number of piers and finials.
`along` runs east, `out` runs south from the pin; the street front is on the north.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    B = lambda x0, x1, y0, y1: s.box(x0, x1, -y1, -y0)      # metres east and north of the pin
    p = []
    # The four ranges, tiled; the great hall on the west is wider and higher.
    p.append(part(B(-26.3, 26.4, 16.6, 24.4), 0, 8.4, 2.2, 'gabled'))
    p.append(part(B(-26.3, -14.0, -11.0, 17.5), 0, 9.6, 3.2, 'hipped'))
    p.append(part(B(18.0, 26.3, -20.4, 17.5), 0, 8.4, 2.2, 'gabled'))
    p.append(part(B(-14.1, 18.0, -20.9, -12.9), 0, 8.2, 2.2, 'gabled'))
    # The south-west room: square, with a low dome and its lantern.
    p.append(part(B(-26.3, -14.1, -21.4, -11.0), 0, 6.8))
    p.append(part(s.circle(-20.2, 16.2, 4.9), 6.8, 9.6, 2.8, 'dome'))
    p.append(part(s.circle(-20.2, 16.2, 1.0, 8), 9.4, 11.6))
    p.append(part(s.circle(-20.2, 16.2, 1.2, 12), 11.6, 12.8, 1.2, 'dome'))
    # The cloister walks: flat roofs and frieze carried on piers, open to the court.
    x0, x1, y0, y1 = -8.5, 14.3, -8.0, 13.0
    z = 4.7
    p.append(part(B(-14.0, x0, -12.9, 16.6), z, 6.0))
    p.append(part(B(x1, 18.0, -12.9, 16.6), z, 6.0))
    p.append(part(B(x0, x1, y1, 16.6), z, 6.0))
    p.append(part(B(x0, x1, -12.9, y0), z, 6.0))
    for q in ((x0 - .5, x0, y0, y1), (x1, x1 + .5, y0, y1), (x0 - .5, x1 + .5, y1, y1 + .5), (x0 - .5, x1 + .5, y0 - .5, y0)):
        p.append(part(B(*q), 6.0, 6.8))
    w = 1.1
    for k in range(8):
        x = x0 - w + (x1 - x0 + w) * k / 7
        p.append(part(B(x, x + w, y1, y1 + w), 0, z))
        p.append(part(B(x, x + w, y0 - w, y0), 0, z))
    for k in range(1, 7):
        y = y0 - w + (y1 - y0 + w) * k / 7
        p.append(part(B(x0 - w, x0, y, y + w), 0, z))
        p.append(part(B(x1, x1 + w, y, y + w), 0, z))
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    for q in ((xm - 1.6, xm + 1.6, y1, y1 + .7), (xm - 1.6, xm + 1.6, y0 - .7, y0), (x0 - .7, x0, ym - 1.6, ym + 1.6), (x1, x1 + .7, ym - 1.6, ym + 1.6)):
        p.append(part(B(*q), 6.0, 8.5))
    p.append(part(s.circle(3.5, -0.5, 2.6, 8), 0, 0.9))
    p.append(part(s.circle(3.5, -0.5, 0.5, 8), 0.9, 2.4))
    # The street front: parapet, finials, and the portal rising in three steps.
    p.append(part(B(-26.3, 26.4, 24.2, 24.9), 0, 6.9))
    for x in (-25.8, -21.3, -16.8, -12.3, -7.8, 11.8, 16.3, 20.8, 25.9):
        p.append(part(B(x - .5, x + .5, 24.1, 25.0), 6.9, 8.3, 0.9, 'pyramidal'))
    p.append(part(B(-1.8, 5.8, 24.2, 25.6), 0, 7.3))
    p.append(part(B(-1.0, 5.0, 24.3, 25.4), 7.3, 8.3))
    p.append(part(B(0.5, 3.5, 24.3, 25.4), 8.3, 10.0))
    p.append(part(B(1.2, 2.8, 24.3, 25.4), 10.0, 10.9))
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '.#.##.##.#.',
            '###########',
            '...........',
            '.##.###.##.',
            '#..##.##..#',
            '#..##.##..#',
            '#..##.##..#']
    return {'o': [B(-26.3, 26.4, -21.4, 24.9)], 'p': p, 'v': 200, 'g': mark}
