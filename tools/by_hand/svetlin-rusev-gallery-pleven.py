"""Svetlin Rusev Donative Exhibition, Pleven: the town's former public baths, now a gallery. A middle block with a hipped
tile roof and a deep entrance recess, flat-roofed wings with three horseshoe windows, a rounded hall in two tiers at each
end with a small domed porch in the corner, a low dome over each bath hall behind, and in the middle the tower: a square
base, an eight-sided shaft and a wide onion dome.

No measured heights are open for Bulgaria. The heights were solved from five photographs taken together (two from a drone,
three from the ground): front eaves 10.1 m, tiled ridge 13.1, wing cornices 7.6, rounded halls 5.2 and 8.8, hall roofs
10.8 and domes 13.7, tower base 14.4, shaft 19.9, onion dome 25.6; each to 0.2-0.6 m, above the paving at the entrance.
The plan comes from the same photographs and Esri's aerials, which lean differently from year to year; OpenStreetMap's
outline (way 116761483) agrees with it at ground level within about a metre.
Estimated: the rear (seen only from above): its two flat-roofed wings and the tiled range between them. The far end is
drawn as the mirror of the near one. The two striped chimneys and the finials are left out.

`along` runs north-east, `out` runs south-east towards the front, from the middle of the tower's front half.
"""


def draw(h):
    s = h.site(45, 43.408406, 24.61749)
    b, ring, part, circle = s.box, s.ring, h.part, s.circle

    def octagon(r):
        c, d = r * .924, r * .383
        return ring([(c, -1.9 - d), (c, -1.9 + d), (d, -1.9 + c), (-d, -1.9 + c), (-c, -1.9 + d), (-c, -1.9 - d), (-d, -1.9 - c), (d, -1.9 - c)])

    p = [
        # The middle block round the entrance recess, and its tiled roof (the real one has a 3 m ridge running back
        # from its peak, which stands about 2 m nearer the tower than drawn).
        part(ring([(-7, 2.5), (-7, 13.2), (-2.6, 13.2), (-2.6, 10.6), (2.6, 10.6), (2.6, 13.2), (7, 13.2), (7, 2.5)]), 0, 9.9),
        part(b(-7.8, 7.8, 2.5, 14), 9.9, 13.1, 3, 'pyramidal'),
        # The flat core between the bath halls, round the foot of the tower.
        part(b(-5.2, 5.2, -7.5, 2.5), 0, 10.4),
        # The tower.
        part(b(-3, 3, -5.2, 1.4), 0, 14.4),
        part(b(-3.2, 3.2, -5.4, 1.6), 14.4, 14.6),
        part(octagon(3.5), 14.6, 15.2), part(octagon(3.15), 15.2, 15.8),
        part(octagon(2.95), 15.8, 19.8),
        part(octagon(3.95), 19.8, 22, 2, 'pyramidal'),
        part(circle(0, -1.9, 3.1, 24), 20.7, 21.2), part(circle(0, -1.9, 3.35, 24), 21.2, 21.7), part(circle(0, -1.9, 3.45, 24), 21.7, 22.5),
        part(circle(0, -1.9, 3.45, 24), 22.5, 25.6, 3.1, 'onion'),
        # The tiled range behind.
        part(b(-2.4, 2.6, -15, -7.5), 0, 7.5, 1.8, 'gabled'),
    ]
    for k in (-1, 1):
        def m(a0, a1, o0, o1):
            return b(min(k * a0, k * a1), max(k * a0, k * a1), o0, o1)

        p += [
            # The wing with its cornice, and the metal kerb round its roof.
            part(m(7, 15.9, 2.8, 9.7), 0, 6.8), part(m(7, 16.4, 2.8, 10.2), 6.8, 7.6), part(m(7, 15.8, 2.8, 9.5), 7.6, 8.1),
            # The bath hall with its low dome.
            part(m(5.2, 14, -7.5, 2.8), 0, 10.6), part(m(5.2, 14.4, -7.8, 3), 10.6, 10.8),
            part(circle(k * 9.9, -2.3, 3.9, 32), 10.8, 13.7, 2.9, 'dome'),
            # The barrel roof from the hall to the tower.
            part(m(3, 5.8, -4.6, -1), 10.4, 12.7, 1.6, 'round'),
            # The rounded hall at the end: the lower ring, and the taller middle under its own cone roof.
            part(circle(k * 17, -2, 7.1, 40), 0, 4.8),
            part(circle(k * 17, -2, 7.7, 40), 4.8, 7.4, 2.2, 'cone'),
            part(circle(k * 17, -2, 4.9, 32), 5.2, 8.7),
            part(circle(k * 17, -2, 5.7, 32), 8.7, 10.4, 1.6, 'cone'),
            # The domed corner porch.
            part(m(15.9, 19.6, 3.5, 9.5), 0, 4.8), part(m(15.9, 20.1, 3.5, 10), 4.8, 5.3),
            part(circle(k * 17.8, 7.6, 1.45, 24), 5.3, 6.8, 1.5, 'dome'),
            # The flat-roofed wing at the rear.
            part(m(4, 14.2, -13, -7.5), 0, 5.2),
        ]
    e = [(-14.2, -13), (-14.2, -8.5), (-17, -9.1), (-20.6, -8.1), (-23.2, -5.5), (-24.1, -2), (-23.2, 1.5), (-20.6, 4.1), (-19.6, 9.5), (-15.9, 9.7), (-7, 9.7), (-7, 13.2)]
    return {
        'o': [ring(e + [(-a, o) for a, o in reversed(e)])],
        'p': p,
        'v': 345,
        'g': ['.....#.....',
              '....###....',
              '....###....',
              '.....#.....',
              '.....#.....',
              '..#.###.#..',
              '.###.#.###.',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
