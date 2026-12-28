"""Fukuoka Art Museum, Ohori Park, Fukuoka (Maekawa Kunio, opened November 1979, renovated 2019).

Four square brick-tiled gallery blocks set corner to corner round a long two-storey hall, whose upper floor opens under a
heavy eave onto a terrace; the terrace carries on north over the lower galleries as the paved Esplanade, with two sunken
courts. Architect and opening date are the city's. The plan is OpenStreetMap's and agrees with the GSI aerial. The city's
model (PLATEAU, 2024) gives 12.2 m for the roofs, 15.8 m at the highest point and 6.2 m for the Esplanade part. The hall's
eave (9.5 m) and terrace (4 to 5.6 m) are measured off two photographs of the park side and the entrance court. The blocks' low
hipped roofs behind their rims show only from above, so their rise of 1.5 m is a guess, as are the low links' heights.
The steps up to the Esplanade are left out: no picture shows where they start.
`along` runs east (bearing 81.7, with the hall), `out` runs south.
"""


def draw(h):
    s = h.site(81.7, 33.58383, 130.37951)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def block(a0, a1, o0, o1):
        add(s.box(a0, a1, o0, o1), 0, 12.2)
        add(s.box(a0 + 1, a1 - 1, o0 + 1, o1 - 1), 12.2, 13.7, 1.5, 'hipped')

    block(-52.9, -19.5, 8, 41.6)
    block(4.5, 37.4, -75.2, -43.4)
    block(18, 50.4, -30, 1.8)
    block(24, 57.3, 18.2, 52.1)
    # The hall: glazed core, the terrace that runs round it, the eave above.
    add(s.box(-37, 24, -1, 20), 0, 4)
    add(s.box(-44, 24, -5, 20), 4, 5.6)
    add(s.box(-37, 24, -1, 20), 5.6, 8.1)
    add(s.box(-44, 24, -5, 20), 8.1, 9.5)
    add(s.box(-19.5, 21.9, 20, 25.4), 4, 5.6)
    for i in range(7):
        a = -40.5 + i * 7.6
        add(s.box(a - 0.45, a + 0.45, -3.4, -2.5), 0, 4)
        add(s.box(a - 0.45, a + 0.45, -3.4, -2.5), 5.6, 8.1)
    add(s.box(12.5, 24.5, 8, 19.5), 9.5, 13.5)
    # The Esplanade over the lower galleries, round its two courts.
    add(s.box(-27.5, -15.3, -70.5, -47.8), 0, 5)
    add(s.box(-15.3, 4.5, -59, -47.8), 0, 5)
    add(s.box(-9.5, 8.7, -47.8, -5), 0, 5)
    add(s.box(-26.6, -19, -21.4, -5), 0, 5)
    add(s.box(-34.7, -9.5, -47.8, -36), 0, 6.2)
    add(s.box(-34.7, -9.5, -28.5, -21.4), 0, 6.2)
    add(s.box(-34.7, -24, -36, -28.5), 0, 6.2)
    add(s.box(-16, -9.5, -36, -28.5), 0, 6.2)
    # The low links and the wing on the south-east block.
    add(s.box(8.7, 18, -30, -5), 0, 9.5)
    add(s.box(13.5, 34.7, -43.4, -30), 0, 8.5)
    add(s.box(27, 47.4, 1.8, 18.2), 0, 8)
    add(s.box(13.7, 24, 38.2, 61.4), 0, 6)
    add(s.box(24, 45.8, 52.1, 61.4), 0, 6)
    o = [s.ring([(-27.5, -70.5), (-15.3, -70.5), (-15.3, -59), (4.5, -59), (4.5, -75.2), (37.4, -75.2), (37.4, -43.4), (34.7, -43.4),
                 (34.7, -30), (50.4, -30), (50.4, 1.8), (47.4, 1.8), (47.4, 18.2), (57.3, 18.2), (57.3, 52.1), (45.8, 52.1), (45.8, 61.4),
                 (13.7, 61.4), (13.7, 38.2), (21.9, 38.2), (21.9, 25.4), (-19.5, 25.4), (-19.5, 41.6), (-52.9, 41.6), (-52.9, 8), (-44, 8),
                 (-44, -5), (-26.6, -5), (-26.6, -21.4), (-34.7, -21.4), (-34.7, -47.8), (-27.5, -47.8)]),
         s.box(-19, -9.5, -21.4, -5), s.box(-24, -16, -36, -28.5)]
    mark = ['.......####',
            '.......####',
            '###########',
            '#.#.#.#####',
            '.#.#.######',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    # From the park to the west, with the terrace on the left and the south-west block on the right.
    return {'o': o, 'p': p, 'v': 125, 'g': mark}
