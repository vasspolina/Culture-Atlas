"""The Poltava Art Museum (Gallery of Arts), 5 Yevropeiska Street, Poltava: built as the city's Gallery of Arts for its
1100th anniversary in 1999 (architect Yu. Oliinyk, as poltava-future.com.ua and other local pages give it); the museum
moved in from 2000.

A long two-storey block on the street. The upper storey is an arcade carried forward over the ground floor, under a red
roof with a row of round-headed dormers and a long strip of windows along the top. Near the north-east end stands the
white entrance front: five arches on five arches, under a tall curved gable with a round window and a point at the top.

Measured: the outline from OpenStreetMap (way 116337337, 61.7 m along the street), checked against satellite imagery.
Seen in photographs: the street front straight on and from the left (kultura-poltava.gov.ua, museum.mincult.gov.ua).
Estimated from the straight-on photograph, from the spacing of the arches: every height, and the width of the entrance
front. The back and the wing behind it are known only from above: their heights are guesses.

`along` runs north-east with the street (bearing 33); `out` runs south-east, away from the street; the front is at -17.4.
"""

def draw(h):
    s = h.site(33, 49.5896, 34.5555)
    part, box = h.part, s.box
    p = []

    def lean(ring, base, top, rise, down):
        p.append([[ring], base, top, rise, 'skillion', down, 0])

    street, garden = 303, 123            # the ways the roof falls
    A0, A1, E0, E1 = -41.8, 19.9, -2.4, 11.6    # the ends of the block, the ends of the entrance front
    # The ground floor stands back under the arcaded storey.
    p.append(part(box(A0, A1, -15.4, 1.3), 0, 4))
    p.append(part(box(A0, A1, -17.4, 1.3), 4, 8))
    p.append(part(box(A0, A1, -17.8, 1.3), 7.7, 8.1))
    # The roof: a slope to the street, the strip of windows above it, a lower slope to the yard.
    lean(box(A0, A1, -17.6, -11), 8, 10.6, 2.5, street)
    p.append(part(box(A0, A1, -11, -7), 8, 11.7))
    p.append(part(box(A0, A1, -11.5, -6.8), 11.7, 12))
    lean(box(A0, A1, -7, 1.3), 8, 10.6, 2.4, garden)
    # The dormers.
    for a in (-38, -30.3, -22.6, -14.9, -7.2, 15.8):
        p.append(part(box(a - 1.1, a + 1.1, -16.4, -12.5), 8.3, 9.3))
        p.append([[box(a - 1.4, a + 1.4, -16.7, -12)], 9.3, 10.1, .8, 'round', 303, 0])
    # The entrance front and its curved gable, in slices.
    m = (E0 + E1) / 2
    p.append(part(box(E0, E1, -18.4, -11), 0, 8.5))
    p.append(part(box(E0 - .3, E1 + .3, -18.7, -15), 4, 4.4))
    p.append(part(box(E0 - .3, E1 + .3, -18.7, -11), 8.5, 8.9))
    for w, z0, z1 in ((6.4, 8.9, 9.4), (5, 9.4, 9.8), (4, 9.8, 10.2), (3.6, 10.2, 10.8), (3, 10.8, 11.3),
                      (2.2, 11.3, 11.8), (1.3, 11.8, 12.3), (.6, 12.3, 12.8), (.25, 12.8, 13.2)):
        p.append(part(box(m - w, m + w, -18.4, -17.4), z0, z1))
    # The wing at the back.
    p.append(part(box(-9.3, 8.4, 1.3, 12.7), 0, 7))
    lean(box(-9.3, 8.4, 1.3, 8.4), 7, 8.8, 1.7, garden)

    outline = s.ring([(A0, -17.4), (E0, -17.4), (E0, -18.4), (E1, -18.4), (E1, -17.4), (A1, -17.4), (A1, 1.3), (8.4, 1.3),
                      (8.4, 12.7), (-9.3, 12.7), (-9.3, 1.3), (A0, 1.3)])
    # The entrance front: the curved gable with its round window, arches below.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 145, 'g': mark}
