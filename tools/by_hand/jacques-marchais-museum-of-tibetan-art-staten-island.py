"""Jacques Marchais Museum of Tibetan Art, 338 Lighthouse Avenue, Staten Island, New York.

Two fieldstone buildings set into Lighthouse Hill in the manner of a Himalayan monastery: a long low range against the street
wall, and at its east end the taller museum hall, flat-roofed behind a white parapet, with a small pagoda roof over its middle.
Both face a paved garden court on the south; the street behind lies about 4 m above it, so passers-by see only a stone wall.
Jacques Marchais designed them and the mason Joseph Primiano built them from 1938 (museum's own site).

Sources: New York City's open laser survey (USGS 3DEP, NY_NewYorkCity): every height and wall line, above the garden court
(40.3 m above sea), the side the museum is known from; seen from the street everything is about 4.3 m lower. OpenStreetMap way
246244299 agrees with it to half a metre. Photographs from the court (TripAdvisor, museum's own site, Pinterest, GothamJoe, I
Love NY, Real Journey Travels) and of the street wall (Outdooractive).
Measured: hall roof 5.8 with its parapet at 6.7, pagoda roof 8.1, range roof 4.7 with its parapet at 5.5, the strip along
the street 7.0, the garage end 7.3, porch roof 2.6.
Estimated: the pagoda's eaves (7.2), the porch posts, parapet thickness.
Left out: garden walls, terraces, steps, sculpture, chimneys, windows and beam ends, the cells below the terrace.

`along` runs with Lighthouse Avenue, to the east (bearing 75.2); `out` runs south, away from the street into the garden.
"""


def draw(h):
    s = h.site(75.2, 40.576314, -74.138347)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # strip along the street with the garage at its west end, and the low range before it
    box(-1.8, 20.6, -1.1, 2.3, 7)
    box(-1.8, 2.3, -1.1, 5.2, 7.3)
    box(2.3, 18.6, 2.3, 5.8, 4.7)
    box(2.3, 18.6, 5.3, 5.8, 5.5, 4.7)
    # museum hall, its parapet, the pagoda roof, the raised corner by the range
    W, E, N, S, t = 20.6, 31.7, -.6, 13.3, .5
    box(W, E, N, S, 5.8)
    box(W, W + t, N, S, 6.7, 5.8)
    box(E - t, E, N, S, 6.7, 5.8)
    box(W + t, E - t, N, N + t, 6.7, 5.8)
    box(W + t, E - t, S - t, S, 6.7, 5.8)
    box(18.6, W, 2.3, 5.8, 6.8)
    box(25, 27.8, 4.4, 7.2, 7.2, 5.8)
    box(24.6, 28.2, 4, 7.6, 8.1, 7.2, .9, 'pyramidal')
    # porch on the garden side of the hall
    box(21.5, 29.2, S, 15.9, 2.6, 2.35)
    for a in (21.8, 24.2, 26.6, 28.9):
        box(a - .12, a + .12, 15.5, 15.74, 2.35)
    o = [(-1.8, -1.1), (W, -1.1), (W, N), (E, N), (E, S), (29.2, S), (29.2, 15.9), (21.5, 15.9), (21.5, S), (W, S), (W, 5.8), (2.3, 5.8), (2.3, 5.2), (-1.8, 5.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 35, 'g': [
        '.......#...',
        '......###..',
        '.......#...',
        '...########',
        '########.##',
        '#.#.#######',
        '#####.#.#.#',
        '#.#.#######',
        '#.#.###.###',
        '#######.###']}
