"""National Museum of Natural History (Naturmusée), Luxembourg: the former Hospice Saint-Jean, 25 rue Münster, in the Grund.

A white building under steep slate roofs between the Alzette and the street: four ranges round a small court, now glazed as
the entrance hall, whose carved stone portal closes the gap on the street side; then a long range south along the street,
with a short arm out to the river.

Plan: OpenStreetMap (ways 33767420 and 501671048). Seen in photographs: the whole from the north-west, the river side and
the portal (Wikimedia Commons), the glazed hall (Visit Luxembourg) and the roofs from above (Esri World Imagery). No height
is published: the eaves (9.5 m over the street) are scaled from the portal photograph against the 4.8 m gap it fills, and
the roofs by their proportion to the walls on the river side; good to about 1.5 m. The stone river wall below street level
is left out, and so are the museum's research centre and teaching rooms, which are separate buildings nearby.

`along` runs north and `out` east, from the pin.
"""


def draw(h):
    s = h.site(0)
    r, part = s.ring, h.part
    p = []

    def roof(pts, top, rise, shape):
        p.append(part(r(pts), 0, top, rise, shape))

    # The four ranges round the court.
    roof([(22.7, -20.9), (20.8, 2.9), (10.6, 1.3), (11.6, -22.3)], 16.5, 7, 'hipped')
    roof([(22.6, -20.9), (22, -14.5), (-7.5, -16.6), (-7.3, -23.9)], 16.5, 7, 'hipped')
    roof([(-7.3, -23.9), (-.3, -23.3), (-.3, -1), (-8.6, -2)], 16.5, 7, 'hipped')
    p.append(part(r([(4.8, -8.2), (11.5, -7.9), (11.5, 1.4), (4.4, -.2)]), 0, 9.5))
    # The glass roof of the court.
    court = r([(11.3, -16.7), (10.8, -7.9), (4.9, -8.3), (4.7, -1.8), (-.4, -1.8), (.5, -17.4)])
    p.append(part(court, 0, 8.8))
    # The portal, with its curved pediment.
    p.append(part(r([(-.4, -1.8), (4.6, -1.8), (4.5, .2), (-.4, -.5)]), 0, 6.8))
    p.append([[r([(-.2, -1.5), (4.3, -1.5), (4.3, .1), (-.2, -.4)])], 6.8, 9, 2.2, 'round', None, 1])
    # The long range on the street, which bends half way, and its arm to the river.
    roof([(-6, -12.6), (-36, -14.6), (-35.4, -4), (-6, -1.8)], 16, 6.5, 'gabled')
    roof([(-34, -14.4), (-56.2, -11.2), (-54, -.5), (-34, -3.9)], 16, 6.5, 'gabled')
    roof([(-29.6, -23.4), (-38.2, -22.6), (-38, -8.5), (-29, -8.5)], 15.5, 6, 'hipped')
    outline = r([(22.7, -20.9), (20.8, 2.9), (4.4, -.2), (-.4, -1), (-8.6, -2), (-35.4, -4), (-54, -.5), (-56.2, -11.2), (-37.8, -14.9), (-38.2, -22.6), (-29.6, -23.4), (-29.3, -14), (-7.8, -12.7), (-7.3, -23.9)])
    # The carved portal: curved pediment, inscription between two statues, and the arched gate between columns.
    mark = ['.....#.....',
            '...#####...',
            '..##.#.##..',
            '..#######..',
            '..#.###.#..',
            '..#.###.#..',
            '.#########.',
            '..#.....#..',
            '..#.###.#..',
            '..#.###.#..',
            '.##.###.##.']
    return {'o': [outline], 'p': p, 'v': 150, 'g': mark}
