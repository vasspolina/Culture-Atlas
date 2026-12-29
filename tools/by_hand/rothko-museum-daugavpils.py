"""Rothko Museum, Daugavpils: the arsenal of the fortress, one tall storey with arched windows on three sides of a court
that opens towards the river bastions.

The plan is OpenStreetMap's outline (118 m by 42), with the two outside stairs and the glass canopy it maps; the hipped
ridges are read off the aerial picture (Esri). No height is published: eaves 9.2 m and ridge about 13.7 are scaled from
two views of the court (Flickr) against the window bays, whose width comes from counting them along the mapped wall. The
canopy's height is scaled too; the stairs' top, at the upper windows of the wing ends, is an estimate.
`along` runs east-south-east down Mihaila iela (bearing 119), `out` runs south-south-west, into the court.
"""


def draw(h):
    s = h.site(119, 55.8838439, 26.4974499)
    part, ring, box = h.part, s.ring, s.box

    def roof(r, base, top, rise, shape, down):
        q = part(r, base, top, rise, shape)
        q[5] = down
        return q

    p = [
        # The street range and the two wings, hipped at every end.
        roof(ring([(-56.4, -14.6), (-56.5, 7.2), (62.8, 7.2), (62.6, -13.8)]), 0, 13.7, 4.5, 'hipped', 209),
        roof(ring([(-56.5, -14.4), (-56.7, 27.9), (-37.8, 25.8), (-37.8, -14.4)]), 0, 13.3, 4.1, 'hipped', 119),
        roof(ring([(43.6, -14.2), (43.7, 27.1), (62.9, 28.5), (62.6, -14.0)]), 0, 13.3, 4.1, 'hipped', 119),
        # The canopy on its posts, over the steps to the door.
        part(box(-1.6, 7.6, 7.2, 13.0), 0, 0.9),
        part(box(-0.6, 6.4, 7.2, 13.4), 4.9, 5.6),
        # The two outside stairs, rising from the court along the ends of the wings.
        roof(box(-48.0, -22.5, 27.9, 32.8), 0, 5.2, 5.0, 'skillion', 119),
        part(box(-55.4, -48.0, 27.9, 32.7), 0, 5.2),
        roof(box(29.2, 54.0, 28.0, 32.8), 0, 5.2, 5.0, 'skillion', 299),
        part(box(54.0, 61.6, 28.4, 32.9), 0, 5.2),
    ]
    for a in (0.5, 2.1, 3.8, 5.3):
        p.append(part(box(a - 0.12, a + 0.12, 12.2, 12.5), 0, 4.9))
    # The round-headed vents on the court slope of the street range.
    for a in (-36.0, -20.5, -5.0, 8.6, 24.0, 40.0):
        p.append(roof(box(a - 0.8, a + 0.8, 2.4, 5.0), 9.6, 11.8, 0.8, 'round', 119))
    outline = ring([(-56.4, -14.6), (-56.7, 27.9), (-55.4, 27.9), (-55.4, 32.7), (-22.6, 32.9), (-22.5, 26.6), (-37.8, 25.8), (-37.8, 7.2), (0.4, 7.2), (0.4, 13.0), (5.5, 13.0), (5.5, 7.2),
                    (43.6, 7.2), (43.7, 27.1), (29.2, 27.1), (29.2, 32.8), (61.6, 32.9), (61.6, 28.5), (62.9, 28.5), (62.6, -13.8)])
    # The arched windows over the storey of pilasters, the door in the middle.
    mark = ['.#########.',
            '###########',
            '#...###...#',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 20, 'g': mark}
