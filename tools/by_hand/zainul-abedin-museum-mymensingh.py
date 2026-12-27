"""Zainul Abedin Museum (Zainul Abedin Sangrahashala), Mymensingh: a plain two-storey house with nine round-headed windows
on each floor, a flat roof, a deep porch on wide flat arches in the middle, and a stair head on the south corner of the roof.

Size and place are OpenStreetMap's outline (22.8 x 17.7 m, checked on Esri's picture of 2020); the porch (7.4 x 6.2 m) lies
between the outline and that picture, centred as the photographs show. No height is published: they are scaled on the
front in a photograph of October 2019 from its mapped length (roof 7.0 m, ledge between the floors 3.4, porch 3.6, stair head 8.5).
The stair head is not in photographs of 2017; its depth is an estimate.
`along` runs 16 degrees, north with the front; `out` runs 106 degrees, east, to the lawn.
"""


def draw(h):
    s = h.site(16.3, 24.770301, 90.394906)
    p = []
    A, O = 11.4, 8.85

    def add(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    add(-A - .1, A + .1, -O - .1, O + .1, 0, .4)
    add(-A, A, -O, O, 0, 6.35)
    add(-A - .5, A + .5, -O - .5, O + .5, 3.3, 3.45)      # the ledge between the floors
    add(-A - .5, A + .5, -O - .5, O + .5, 6.35, 6.5)      # the roof's edge
    add(-A, A, -O, O, 6.5, 7)
    add(-A, -A + 2.7, O - 4.5, O, 7, 8.4)                 # the stair head
    add(-A - .2, -A + 2.9, O - 4.7, O + .2, 8.4, 8.55)
    # The porch: floor, roof, a pier at each outer corner, the arches in steps.
    P, D = 3.7, O + 6.2
    add(-P, P, O, D, 0, .35)
    add(-P, P, O, D, 2.75, 3.5)
    add(-P - .2, P + .2, O, D + .2, 3.5, 3.65)
    for q in (-1, 1):
        for w, z in ((.35, .35), (.8, 1.75), (1.7, 2.35)):
            add(*sorted((q * P, q * (P - w))), D - .3, D, z, 2.8)
            add(*sorted((q * P, q * (P - .3))), D - w, D, z, 2.8)
            add(*sorted((q * P, q * (P - .3))), O, O + w, z, 2.8)
    # The front: stair head, a row of windows, the porch's arch between windows.
    mark = ['##.........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.....#.#',
            '#.#.....#.#',
            '###.....###']
    out = [(-A, -O), (A, -O), (A, O), (P, O), (P, D), (-P, D), (-P, O), (-A, O)]
    return {'o': [s.ring(out)], 'p': p, 'v': 286, 'g': mark}
