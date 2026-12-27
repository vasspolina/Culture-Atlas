"""The Saraj, Resen: the house Ahmed Niyazi Bey built at the start of the twentieth century, now the Dragi Tozija House
of Culture.

A long two-storey front between two corner pavilions with pointed roofs, a middle bay carried up into a steep little
spire with an open lantern on it, and a stone porch with a balcony over the door. Two wings run back from the ends and
leave a court open to the south.

Measured: the outline from OpenStreetMap. Seen in photographs: the north front straight on and the north-west corner with
the side of the wing (Flickr), and the whole from above on Esri's aerial picture.
Estimated: every height, scaled from the straight-on photograph against the mapped width of 43.4 m; the depth of the
corner pavilions. The back is known from above only; the stair the aerial picture hints at in the court is left out.

`along` runs with the north front from its east end to its west end; `out` runs north, towards the garden.
"""


def draw(h):
    s = h.site(282.3, 41.0882266, 21.0162215)
    part = h.part
    m = 21.7    # the middle of the front

    p = [
        # The front range and the two wings behind its ends.
        part(s.box(0.6, 42.8, -16.7, -0.8), 0, 16.8, 3.8, 'hipped'),
        part(s.box(0, 14.7, -28.1, -3), 0, 16.8, 3.8, 'hipped'),
        part(s.box(29, 43.4, -28.8, -3), 0, 16.8, 3.8, 'hipped'),
        # The corner pavilions, an attic higher, under pointed roofs.
        part(s.box(-0.3, 7.0, -7.4, 0), 0, 20.4, 5.2, 'pyramidal'),
        part(s.box(36.4, 43.7, -7.4, 0), 0, 20.4, 5.2, 'pyramidal'),
        # The middle bay and its spire, drawn in steps.
        part(s.box(m - 3.1, m + 3.1, -8, 0), 0, 15.6),
        part(s.box(m - 2.6, m + 2.6, -5.8, -0.6), 15.6, 16.8),
        part(s.box(m - 2.1, m + 2.1, -5.3, -1.1), 16.8, 18.0),
        part(s.box(m - 1.7, m + 1.7, -4.9, -1.5), 18.0, 19.3),
        # The lantern: a gallery, then a smaller stage under a pointed cap.
        part(s.box(m - 1.5, m + 1.5, -4.7, -1.7), 19.3, 22.3),
        part(s.box(m - 0.8, m + 0.8, -4.0, -2.4), 22.3, 25.2, 1.2, 'pyramidal'),
        # The porch: two piers, the balcony they carry, and the steps.
        part(s.box(m - 3.5, m - 2.3, 0, 2.6), 0, 6.0),
        part(s.box(m + 2.3, m + 3.5, 0, 2.6), 0, 6.0),
        part(s.box(m - 3.5, m + 3.5, 0, 2.6), 6.0, 7.0),
        part(s.box(m - 2.3, m + 2.3, 0, 3.4), 0, 0.9),
    ]
    # The chimneys along the front slope.
    for a in (11.5, 14.6, 28.8, 31.9):
        p.append(part(s.box(a - 0.35, a + 0.35, -7.2, -6.5), 14.5, 17.4))
    ring = s.ring([(0, 0), (43.4, 0), (43.4, -28.8), (29, -28.8), (29, -16.7), (14.7, -16.7), (14.7, -28.1), (0, -28.1)])
    # Its mark: the lantern and spire between the two pointed pavilions.
    mark = ['.....#.....',
            '.....#.....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, looking south.
    return {'o': [ring], 'p': p, 'v': 192, 'g': mark}
