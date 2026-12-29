"""Horim Museum, main building in Sillim, Seoul: two brick wings joined by a round glass hall, over a curved terrace.

The museum moved here in 1999; one floor below the ground and two above (Encyclopedia of Korean Culture). The outline
is OpenStreetMap's; the round roof, the terrace and the porch are placed from an aerial picture, moved about 7 m to
agree with it. The heights are estimates from street photographs, counting two storeys above the terrace: terrace 4 m,
wings 12.5 to 14 m, glass hall 14.3 m and its upper drum 18 m, all above the car park. The wooded west side is
drawn as plain walls. The hill behind is not drawn.
`along` runs east (80 degrees) towards the street; `out` runs south.
"""


def draw(h):
    s = h.site(80, 37.48083333, 126.9183)
    d = 4
    north = [(-22.3, -31.2), (.2, -31.6), (.1, -37.2), (23.4, -37.6), (23.7, -20.3), (10.6, -20), (0, -12.9), (-22.1, -12.9)]
    deck = [(-5, -20), (22.8, -20.3), (23, -14), (22.3, -7), (20, -1), (16.8, 4.5), (15, 10), (14.5, 24), (0, 24), (-5, 15)]
    p = [
        h.part(s.ring(deck), 0, d),                                # the terrace over the car park
        h.part(s.ring(north), 0, d + 10),
        h.part(s.box(8.5, 13.5, -21, -14.5), 0, d + 9.4),          # where the wing meets the glass hall
        h.part(s.box(-28.6, -5.2, -12.9, 15.7), 0, d + 9.4),
        h.part(s.box(-28, 0, 15.7, 38), 0, d + 8.5),
        h.part(s.circle(-2.5, -15.7, 10.4), 0, d + 3.2),           # the doors, set back
        h.part(s.circle(-2.5, -15.7, 13.1), d + 3.2, d + 10.3),    # the glass hall
        h.part(s.circle(1, -15.2, 7.4), d + 10.3, d + 12.4),
        h.part(s.circle(1, -15.2, 7), d + 12.4, d + 14),
        h.part(s.box(-5.2, 3, -1.5, 15.7), d + 6, d + 6.9),        # the porch roof
    ]
    for o in (1, 7, 13):
        p.append(h.part(s.box(2, 2.9, o - .45, o + .45), d, d + 6))
    for i in range(4):                                             # the steps up to the terrace
        p.append(h.part(s.box(2, 13, 24 + 1.6 * i, 25.6 + 1.6 * i), 0, round(d * (4 - i) / 5, 2)))
    outline = [(-28.6, -12.9), (-22.1, -12.9), (-22.3, -31.2), (.2, -31.6), (.1, -37.2), (23.4, -37.6)] + deck[1:8] + [(14.5, 30.4), (0, 30.4), (0, 38), (-28, 38)]
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.###',
            '###.#.#.###',
            '#.#.#.#.###',
            '#.#######.#',
            '#.#.###.###',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 305, 'g': mark}
