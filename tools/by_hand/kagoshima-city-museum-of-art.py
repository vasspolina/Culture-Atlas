"""Kagoshima City Museum of Art, below Shiroyama on the site of the castle's second bailey (new building 1985).

A long, symmetrical stone-faced hall under a low green roof, a round drum with a green faceted cap rising in the middle, and a
deep opening in the front that shows the drum down to the door. From the museum's own photograph and floor plans
(city.kagoshima.lg.jp/artmuseum), a larger photograph of the front on museum.or.jp and Esri's satellite picture. The
museum's chronology names Sato Takeo's office and Kawamoto as designers. The plan follows OpenStreetMap's outline and the
satellite picture. No height is published: 12.4 m for the front wall is judged from the doors, and 21 m for the cap from its
proportion to that wall. The back is seen only from above. The dormers are left out. `along` runs north-north-east (33
degrees) with the front, `out` runs to the forecourt.
"""


def draw(h):
    s = h.site(33, 31.595806, 130.553361)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The hall, its ends slightly bowed, and the lower wing behind.
    add(s.ring([(-32, -11.5), (34.5, -11.5), (35.6, 0), (34.5, 9.5), (7.6, 9.5), (7.6, 4), (-4.6, 4), (-4.6, 9.5), (-32, 9.5),
                (-33.2, 0)]), 0, 12.4)
    add(s.box(-25, 26, -17.6, -11.5), 0, 7.0)
    # The front, open in the middle, with the wall carried across above.
    add(s.box(-32.4, -4.6, 9.5, 14.2), 0, 12.4)
    add(s.box(7.6, 35, 9.5, 14.2), 0, 12.4)
    add(s.box(-4.6, 7.6, 4, 14.2), 10.4, 12.4)
    # The lower step of the front wall.
    add(s.box(-34.5, -4.6, 14.2, 17.6), 0, 6.4)
    add(s.box(7.6, 34.5, 14.2, 17.3), 0, 6.4)
    # The green roof: sloping edges round a flat middle.
    for i, d in enumerate((0.6, 1.9, 3.2, 4.5)):
        add(s.box(-31.6 + d, 34.2 - d, -11 + d, 13.4 - d), 12.4 + 0.75 * i, 12.4 + 0.75 * (i + 1))
    # The drum and its cap, cut off flat at the skylight.
    add(s.circle(2.2, 0, 9.4, 32), 0, 17.0)
    add(s.circle(2.2, 0, 9.2, 8), 17.0, 19.2, 2.2, 'mansard')
    add(s.circle(2.2, 0, 6.0, 8), 19.2, 21.0, 1.8, 'mansard')
    o = s.ring([(-33.2, -11.5), (-25, -11.5), (-25, -17.6), (26, -17.6), (26, -11.5), (34.5, -11.5), (35.6, 0), (35, 17.3), (7.6, 17.3),
                (7.6, 9.5), (-4.6, 9.5), (-4.6, 17.6), (-34.5, 17.6)])
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '###########',
            '###########',
            '####...####',
            '####.#.####',
            '####.#.####']
    return {'o': [o], 'p': p, 'v': 303, 'g': mark}
