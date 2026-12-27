"""Accademia Nazionale di San Luca, Rome: Palazzo Carpegna, by the Trevi fountain.

A plain front of five windows and four floors, cut at both corners by rusticated piers and closed by a deep cornice, with
a rusticated portal and a balcony in the middle. A tiled slope stands over the front; behind it the roof is a flat
terrace full of machinery. A long wing runs back beside the lane and a short one closes the garden court on the west.

Measured: the outline from OpenStreetMap (which gives no height); the front is 19.4 m wide there.
Seen in photographs: the front from the piazza (two, Flickr), and the roofs from above (Esri World Imagery).
Estimated: the heights. The front was scaled from its mapped width, about 18.5 m to the cornice; the rest was compared
with it on the aerial photograph.

`along` runs with the front, to the east-north-east; `out` runs back from the piazza, to the south-south-east.
"""


def draw(h):
    s = h.site(70, 41.90166, 12.483586)
    part = h.part

    def lean(ring, base, top, roof, down):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = down
        return q

    p = [
        # The front body, its cornice and the tiled slope over it.
        part(s.ring([(-4.2, 3.9), (15.2, 2.9), (15.6, 11.0), (-5.9, 11.0)]), 0, 18.0),
        part(s.ring([(-4.8, 3.2), (15.9, 2.1), (16.3, 11.0), (-6.5, 11.0)]), 18.0, 18.9),
        lean(s.ring([(-4.4, 3.6), (15.4, 2.6), (15.8, 9.6), (-5.7, 9.6)]), 18.9, 21.1, 2.2, 340),
        # The balcony over the portal.
        part(s.box(3.3, 7.9, 2.0, 3.6), 5.7, 6.9),
        part(s.ring([(4.0, 2.7), (7.2, 2.5), (7.2, 3.6), (4.0, 3.6)]), 0, 5.7),
        # The body behind, under the terrace, round a light well on the west.
        part(s.ring([(0.0, 11.0), (15.6, 11.0), (16.2, 23.4), (2.7, 23.1), (0.0, 23.2)]), 0, 18.6),
        part(s.ring([(-7.1, 16.0), (0.0, 16.0), (0.0, 23.2), (-9.0, 23.7)]), 0, 17.4),
        part(s.ring([(-5.9, 11.0), (-5.0, 11.0), (-6.2, 16.0), (-7.1, 16.0)]), 0, 14.0),
        # The wing beside the lane, and its lower end.
        part(s.ring([(2.7, 23.1), (16.2, 23.4), (16.5, 28.7), (14.1, 31.4), (14.2, 33.0), (3.1, 33.0)]), 0, 18.6),
        part(s.ring([(3.1, 33.0), (14.2, 33.0), (14.7, 41.9), (3.7, 42.5)]), 0, 14.5),
        # Machinery on the terrace.
        part(s.box(8.8, 13.6, 11.8, 16.0), 18.6, 20.0),
        part(s.box(10.0, 14.6, 18.6, 21.6), 18.6, 20.0),
        part(s.box(11.0, 14.0, 24.4, 26.6), 18.6, 20.0),
        part(s.box(9.6, 12.6, 29.0, 31.2), 18.6, 20.4),
    ]
    o = s.ring([(2.7, 23.1), (-9.0, 23.7), (-4.2, 3.9), (15.2, 2.9), (16.5, 28.7), (14.1, 31.4), (14.7, 41.9), (3.7, 42.5), (3.1, 32.0)])
    # Its mark: cornice, two rows of five windows, the balcony over the arched portal.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#####.#.',
            '.#.##.##.#.',
            '.####.####.',
            '.####.####.']
    # From the piazza, a little to the left of the front.
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
