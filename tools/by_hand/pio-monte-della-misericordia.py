"""Pio Monte della Misericordia, Naples: a charity's palace round a court, with a domed church inside its street wing.

The plan is OpenStreetMap's (relation 1676059, the court, and way 287855529, the church). The roofs were placed from the Esri
picture released on 1 November 2023, whose lean is only 2 to 3 m here. Photographs seen: the street front with its open
porch of tall arches, straight on and along the street (palazzidinapoli.it and others), an old engraving of the whole front
with five arches, and the green dome with its lantern from a window across the court.
Estimated: all heights. The front is 33.8 m long on the plan; five equal bays then give the porch 11 m up to its balcony and
24.5 m to the cornice in the photographs, and the engraving has the same proportions. The dome (about 26 m) and lantern (33 m)
come from the window view, set against the front wing's roof behind them. The court wings are judged from the satellite view
only: their height, the light well beside the church and the low range closing the court to the south are guesses.
`along` runs east-north-east up Via dei Tribunali, `out` away from the street to the south-south-east; the front is at
out = -13.6.
"""


def draw(h):
    s = h.site(67, 40.851871, 14.260426)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    W, E, F, R = -18.4, 15.4, -13.6, -3.6          # the street wing: its ends, front and back
    # The porch: six piers under the upper floors, the wall set back behind them.
    bay = (E - W) / 5
    for i in range(6):
        a = W + bay * i
        half = 1.05
        box(max(W, a - half), min(E, a + half), F, F + 1.6, 0, 8.6)
    box(W, E, F + 4.6, R, 0, 8.6)
    box(W, E, F, R, 8.6, 24.5)
    # The balcony over the porch and the cornice, the long tiled roof.
    box(W - .1, E + .1, F - 0.9, F, 10.6, 11.1)
    box(W - .5, E + .5, F - 0.7, R + .3, 23.8, 24.5)
    box(W - .3, E + .3, F - 0.5, R + .2, 24.5, 28.0, 3.5, 'gabled')
    # The church behind it: its body, the dome, the lantern.
    box(W + .3, 1.3, R, 12.8, 0, 16.5)
    p.append(h.part(s.circle(-8.4, 4.2, 7.6, 32), 16.5, 26.0, 8.0, 'dome'))
    p.append(h.part(s.circle(-8.4, 4.2, 1.9, 16), 25.0, 30.5))
    p.append(h.part(s.circle(-8.4, 4.2, 2.1, 16), 30.5, 33.0, 2.5, 'dome'))
    # The rest of the block between the street wing and the court.
    box(5.6, 15.5, R, 3.6, 0, 21.0)
    box(1.3, 15.7, 3.6, 15.6, 0, 21.0)
    box(-9.0, 1.3, 12.8, 17.0, 0, 13.0)
    # The court's two long wings and the low range closing it.
    box(-17.6, -8.6, 12.8, 45.6, 0, 22.0, 2.5, 'gabled')
    box(8.4, 16.2, 15.6, 30.5, 0, 16.0)
    box(8.4, 16.6, 30.5, 46.0, 0, 21.0, 2.2, 'gabled')
    p.append(h.part(s.ring([(-17.2, 45.6), (16.7, 46.0), (16.8, 50.4), (-2.4, 50.8), (-17.0, 51.2)]), 0, 13.0))
    outline = [s.ring([(W, F), (E, F), (15.5, -10.2), (16.8, 50.4), (-2.4, 50.8), (-17.0, 51.2), (-17.8, 12.8), (-18.2, -4.2)]),
               s.box(-8.2, 8.3, 17.1, 45.8)]
    # Its mark: the front with its five arches, the dome and lantern behind.
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the little square on the north, looking at the porch.
    return {'o': outline, 'p': p, 'v': 165, 'g': mark}
