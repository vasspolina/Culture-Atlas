"""National Museum of Afghanistan (Kabul Museum), Darulaman, Kabul: a 1920s government building that has housed the museum
since 1931 (Encyclopaedia Iranica).

A long two-storey block of grey roughcast under a hipped metal roof, with a great bow in the middle of the garden front,
its balustraded parapet standing above the eaves, and the white curved-headed doorway at its foot. A hall stands behind,
joined at the centre, where a hipped cross roof rises over the stairs.

Measured: the plan of the main block and the rear hall, from OpenStreetMap (way 43699301). The bow is not mapped; its width
(20.6 m) and projection (7 m) are taken from Esri's aerial view, moved to fit the mapped block.
Estimated: heights, scaled from the straight-on photograph of the bow: parapet 12 m, eaves 10.2 m. The ridges and the whole
rear hall are known only from above. Seen: the bow from the front, the garden front from the west, the doorway, an aerial.
The small walled court east of the hall and the separate stores are left out.

`along` runs east-north-east with the front (bearing 76.8), `out` runs south-south-east, towards the garden and the road.
"""


def draw(h):
    s = h.site(76.84, 34.46756, 69.12005)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # Main block on its stone base, the roof with its overhanging eaves.
    p.append(part(box(-53, 19.7, 43.4, 61.7), 0, 9.9))
    p.append(part(box(-53.6, 20.3, 42.8, 62.3), 9.9, 10.3))
    for a0, a1 in ((-53.3, -26.6), (-6, 20)):
        p.append(part(box(a0, a1, 61.7, 62), 0, 1.2))
    roof(box(-53.6, 20.3, 42.8, 62.3), 10.3, 13.6, 3.3, 'hipped')
    roof(box(-23, -9.6, 38.5, 53.5), 10.3, 14.6, 4, 'hipped')
    # The bow: convex in the middle, curving back at both ends, with cornice and parapet.
    m = -16.3
    half = [(10.3, 64), (8.8, 64.3), (7.4, 65.2), (5.9, 66.8), (4.2, 68.2), (2.2, 69.1), (0, 69.4)]

    def bow(e, back=60):
        right = [(m + a + (e if a else 0), o + e) for a, o in half]
        left = [(m - a - e, o + e) for a, o in reversed(half[:-1])]
        return s.ring([(m + 10.3 + e, back)] + right + left + [(m - 10.3 - e, back)])
    p.append(part(bow(0), 0, 10.3))
    p.append(part(bow(.35), 10.3, 10.9))
    p.append(part(bow(0, 61), 10.9, 11.8))
    p.append(part(bow(.15, 61), 11.8, 12.1))
    # The doorway with its curved head.
    p.append(part(box(m - 2.1, m + 2.1, 68.6, 70.2), 0, 4.8))
    p.append(part(box(m - 2.3, m + 2.3, 68.6, 70.4), 4.8, 5.1))
    p.append(part(box(m - 1.6, m + 1.6, 68.9, 70), 5.1, 6))
    p.append(part(box(m - .9, m + .9, 68.9, 70), 6, 6.4))
    # The hall behind and the link to it.
    p.append(part(box(-26.2, -11, 15.1, 38.5), 0, 9))
    roof(box(-26.6, -10.6, 14.7, 38.5), 9, 10.4, 1.4, 'gabled')
    p.append(part(box(-23, -9.6, 38.5, 43.4), 0, 10.3))

    outline = s.ring([(-53.6, 42.8), (-26.2, 42.8), (-26.2, 15.1), (-11, 15.1), (-11, 42.8), (20.3, 42.8), (20.3, 62.3), (-6, 62.3)]
                     + [(m + a, o) for a, o in half] + [(m - a, o) for a, o in reversed(half[:-1])] + [(-26.6, 62.3), (-53.6, 62.3)])
    # The bow with its balustrade over the two-storey front, the doorway below.
    mark = ['...#####...',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
