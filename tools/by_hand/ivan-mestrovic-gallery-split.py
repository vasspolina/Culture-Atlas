"""Ivan Mestrovic Gallery, Split: the sculptor's own villa and studio of the 1930s above the sea on Marjan hill. A long stone
house, two hipped wings and between them a portico of eight Ionic columns with a terrace on its roof, at the head of a broad
flight of steps.

Measured: the plan, from OpenStreetMap set against the Croatian state aerials of 2021-22 and 2022-23 (the house is drawn about
a metre deeper to the north than the map has it, as its roof shows). Seen in photographs: the front from the garden, from both
sides and from the air. Estimated: all heights, scaled in the photographs on the 16 m width of a wing and on people standing
between the columns: eaves 8.4 m above the terrace, portico 6.6 with columns of 4.5, garden 3.2 below the terrace.
Left out: statues, planting, the gate lodges and pergola on the road, chimneys, the fluting and capitals.

`along` runs east with the front (bearing 87.5); `out` runs south to the garden and the sea. 0 is the lawn below the steps.
"""


def draw(h):
    s = h.site(87.5, 43.5049054, 16.4179393)
    T = 3.2     # the terrace the house stands on
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The two wings and the range behind the portico, all under low tiled roofs.
    box(-26.5, -10.5, -7, 7.1, 0, T + 10.6, 2.2, 'hipped')
    box(11.6, 26.7, -7, 7.1, 0, T + 10.6, 2.2, 'hipped')
    box(-18, 19, -7.4, 1.9, 0, T + 10.1, 1.7, 'gabled')
    # The portico: floor, eight columns, the deep plain beam that is also the parapet of the terrace above.
    box(-10.5, 11.6, 1.9, 7.4, 0, T)
    for i in range(8):
        p.append(h.part(s.circle(-8.9 + i * 2.7, 5.7, .42, 12), T, T + 4.5))
    box(-10.5, 11.6, 1.9, 6.2, T + 4.5, T + 5.8)
    box(-10.5, 11.6, 5.7, 6.2, T + 5.8, T + 6.6)
    # The steps, and the walled terraces either side of them.
    n = 8
    for i in range(n):
        box(-8, 9.2, 7.1, 9.6 + (n - 1 - i) * 1.35, T * i / n, T * (i + 1) / n)
    for a0, a1 in ((-30, -8), (9.2, 32)):
        for i, o in enumerate((20.2, 16.8, 13.4)):
            box(a0, a1, 7.1, o, T * i / 3, T * (i + 1) / 3)
    # The two flat-roofed stone blocks that close the terraces.
    box(-44.5, -31.6, 10, 18.6, 0, 4.4)
    box(33.3, 46, 11.1, 20.3, 0, 4.4)
    outline = s.ring([(-26.5, -7), (26.7, -7), (26.7, 7.1), (32, 7.1), (32, 20.2), (-30, 20.2), (-30, 7.1), (-26.5, 7.1)])
    # Its mark: two wings, the row of columns between them, the steps.
    mark = ['###.....###',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '...#####...',
            '..#######..']
    # From the garden, looking north, a little from the right.
    return {'o': [outline, s.box(-44.5, -31.6, 10, 18.6), s.box(33.3, 46, 11.1, 20.3)], 'p': p, 'v': 345, 'g': mark}
