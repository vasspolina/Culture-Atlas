"""Gallery of Matica Srpska, Trg galerija 1, Novi Sad: built as the city's commodity exchange (Lazar Dundjerski, 1926;
the gallery's home since 1958).

One freestanding block: a rusticated ground floor over a basement, two storeys between flat pilasters, a strong cornice, a
low attic storey above it and a shallow hipped roof with two rooflights; a stone porch with a balcony and steps in front.

Measured: the plan, 37.6 by 23.8 m, from OpenStreetMap (way 221738092). Estimated: the heights (cornice about 14 m, attic
16.3 m), worked out from the perspective of the 1920s photograph on the gallery's site against the mapped plan; the roof's
rise; the porch, from the photographs; the shallow projection at the back, which is mapped but was not seen, kept low.
Seen: the front from both corners, the south-west side, satellite.

`along` runs south-east, away from the square (bearing 129.8), `out` runs south-west with the front, which is at along = -11.9.
"""


def draw(h):
    s = h.site(129.8)
    part, box = h.part, s.box
    a0, a1, o0, o1, m = -11.9, 11.9, -15.9, 21.7, 2.9
    p = [part(box(a0 - .3, a1 + .3, o0 - .3, o1 + .3), 0, 1.5),
         part(box(a0 - .15, a1 + .15, o0 - .15, o1 + .15), 1.5, 5.6),
         part(box(a0, a1, o0, o1), 5.6, 13.5),
         part(box(a0 - .8, a1 + .8, o0 - .8, o1 + .8), 13.5, 14.1),
         part(box(a0 + .2, a1 - .2, o0 + .2, o1 - .2), 14.1, 16.1),
         part(box(a0 - .3, a1 + .3, o0 - .3, o1 + .3), 16.1, 16.4),
         part(box(a0, a1, o0, o1), 16.4, 18.4, 2, 'hipped')]
    # The two rooflights.
    for o in (m - 7.5, m + 7.5):
        p.append(part(box(-.8, 1.8, o - 1.5, o + 1.5), 17, 18.6))
    # The pairs of pilasters that close the front at its ends, and those between the windows.
    for o in (o0 + .6, o0 + 5, o0 + 8.4, m - 5, m + 5, o1 - 8.4, o1 - 5, o1 - .6):
        p.append(part(box(a0 - .3, a0 + .3, o - .5, o + .5), 5.6, 13.5))
    # The porch: four piers, the balcony with its parapet, and the steps.
    for o in (m - 4.4, m - 1.6, m + 1.6, m + 4.4):
        p.append(part(box(a0 - 2, a0, o - .6, o + .6), 1.5, 5.2))
    p.append(part(box(a0 - 2.2, a0, m - 5.2, m + 5.2), 5.2, 5.7))
    p.append(part(box(a0 - 2.2, a0 - 1.8, m - 5.2, m + 5.2), 5.7, 6.6))
    p.append(part(box(a0 - 2.4, a0, m - 5.4, m + 5.4), 0, 1.5))
    for i in range(3):
        p.append(part(box(a0 - 5.4 + i, a0 - 2, m - 3.6, m + 3.6), 0, .4 + .4 * i))
    # The low projection at the back.
    p.append(part(box(a1, a1 + 1.7, -3.9, 11.2), 0, 5.6))

    outline = s.ring([(a0, o0), (a1, o0), (a1, -3.9), (13.6, -3.9), (13.6, 11.2), (a1, 11.2), (a1, o1), (a0, o1),
                      (a0, m + 5.4), (a0 - 2.4, m + 5.4), (a0 - 2.4, m - 5.4), (a0, m - 5.4)])
    # The front: roof, attic, cornice, two rows of windows between pilasters, the porch.
    mark = ['.#########.',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 129.8, 'g': mark}
