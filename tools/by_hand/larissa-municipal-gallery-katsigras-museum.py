"""Municipal Gallery of Larissa, G. I. Katsigras Museum, G. Papandreou 2 (competition of the mid 1980s; opened 2003).

White flat-roofed blocks in a row, with two glazed halls set diagonally through them: a large square one and a smaller one,
each with a grid of skylights in its roof (not drawn). The entrance lies between the two, under an upper storey that joins them. A low
range with an eight-sided court runs north. The library, hall and cafe inside are the gallery's own.

Plan: drawn from Esri's aerial of April 2025, moved 1.3 m east to lie midway between it and the Hellenic Cadastre's older
one, since the two lean opposite ways; OpenStreetMap's outline (way 134242667) is 5 to 8 m out on the west side.
Heights: no survey is open here. The large hall (10.2 m), the small hall (8.1 m) and the joining storey (7.8 m) were solved
with the plan from the city's photograph of the entrance front, taking the terrace as 0.5 m above the garden; allow about
half a metre. Estimated: the white blocks at the joining storey's level (the shadows on the aerial show only small steps
between their roofs), the low northern range (4.5 m), read from its shadow. Seen: the entrance front and
the aerials; not the other sides. The porches of the cafe terrace and the coloured poles in front are left out.

`along` runs east-north-east (bearing 62), `out` runs south-south-east; the entrance faces `along`, over the garden.
"""
import math


def draw(h):
    s = h.site(62, 39.6224, 22.3996)
    d = 1.3
    p = []
    ring = lambda q: s.ring([(a + d, o) for a, o in q])
    box = lambda a0, a1, o0, o1: ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def add(r, base, top):
        p.append(h.part(r, base, top))

    W, L = 7.8, 7.3
    big = [(-20, 1), (-5, -16), (10.5, -1), (-4.5, 13.5)]
    small = [(-5.5, -22.5), (3.4, -30.3), (12.6, -21.8), (3.6, -14)]
    # The white blocks from north to south.
    north = [(-25, -53), (-5, -53), (-5, -36.5), (-25, -36.5)]
    add(ring(north), 0, W)
    add(box(-19.5, -6, -36.5, -26.8), 0, L)
    add(box(-6, -.6, -37.3, -26.8), 0, L - .8)
    west = [(-25.5, -26.8), (-6, -26.8), (-6, -16), (-20, 1), (-24, 1), (-25.8, -3)]
    add(ring(west), 0, W)
    south = [(-24, 1), (-20, 1), (-4.5, 13.5), (4.8, 5), (5, 10), (10.8, 16), (9, 18), (9, 33), (-2.8, 33), (-2.8, 27.5), (-24, 27.5)]
    add(ring(south), 0, W)
    add(box(9, 12, 18, 33), 0, 4.5)
    # The two diagonal halls.
    add(ring(big), 0, 10.2)
    add(ring(small), 0, 8.1)
    # The entrance between them: an upper storey over a set-back ground floor.
    add(ring([(-6, -26), (3.6, -14), (4.4, -7), (-5, -16)]), 0, W)
    add(ring([(3.6, -14.2), (7.5, -17.6), (7.5, -4), (4.4, -7)]), 3.4, W)
    for o in (-14.5, -11.6, -8.7, -5.8):
        add(s.circle(7 + d, o, .3, 10), 0, 3.4)
    # The low range to the north, round its eight-sided court.
    low = [(-3, -60), (10, -60), (10, -30.5), (8, -26.1), (3.4, -30.3), (-.6, -27), (-.6, -37.3), (-3, -37.3)]
    court = [(3.8 + 3.6 * math.cos(math.radians(22.5 + 45 * i)), -49.5 + 4.2 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    p.append([[ring(low), ring(court)], 0, 4.5, 0, '', None, 0])

    outline = ring([(-25, -53), (-5, -53), (-3, -53), (-3, -60), (10, -60), (10, -30.5), (8, -26.1), (12.6, -21.8), (7.5, -17.6), (7.5, -4),
                    (10.5, -1), (4.8, 5), (5, 10), (10.8, 16), (12, 18), (12, 33), (-2.8, 33), (-2.8, 27.5), (-24, 27.5), (-24, 1), (-25.8, -3),
                    (-25.5, -26.8), (-19.5, -26.8), (-19.5, -36.5), (-25, -36.5)])
    # From the garden: the two glass halls, the entrance between them.
    mark = ['####.......',
            '####....###',
            '###########',
            '#.#.###.#.#',
            '###.###.###',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 242, 'g': mark}
