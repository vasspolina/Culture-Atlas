"""Institut français du Gabon, boulevard Triomphal, Libreville (the former Centre culturel français Saint-Exupéry): one
long range of brick wings and a white three-storey entrance under a single great arched roof that stands free on
leaning posts.

Measured: the plan, from OpenStreetMap (way 168570181, tagged with the institute's own contacts, 86 by 24.5 m) and the
Esri aerial (the roof 83 by 24 m, its middle 3 m south-west of the pin).
Seen: the institute's own photographs (institutfrancais-gabon.com, "Présentation": the garden front from the drive and
from both sides, the entrance square on with its "Institut français" sign, the terrace beside the glazed hall).
Estimated, by counting the storeys of the white entrance blocks (a door and two rows of windows, 9.5 m): the roof's
crown at 12.5 m, its ends at 7.5 m, the brick wings 6.5 m; the depth of the range under the roof; that the entrance
sits under the middle of the roof.
`along` runs south-east along the garden front, `out` south-west, towards the garden and the drive.
"""


def draw(h):
    s = h.site(139.5)
    part = h.part
    p = [part(s.box(-40, -11, -8, 10), 0, 6.5),            # the brick wings
         part(s.box(11, 40, -8, 10), 0, 6.5),
         part(s.box(-11, -4, -8, 12), 0, 9.5),             # the two white entrance blocks
         part(s.box(4, 11, -8, 12), 0, 9.5),
         part(s.box(-4, 4, -8, 11), 0, 9.0)]               # the glazed hall between them
    n, a0, a1 = 11, -42.0, 41.0
    mid, half = (a0 + a1) / 2, (a1 - a0) / 2
    for i in range(n):                                     # the arched roof, in level steps along its length
        x0, x1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        t = ((x0 + x1) / 2 - mid) / half
        top = round(7.5 + 5.0 * (1 - t * t), 2)
        p.append(part(s.box(x0, x1, -9, 15), top - 0.9, top))
    for a in (-36, -26, -16, -6, 6, 16, 26, 36):           # the posts under its garden edge
        t = (a - mid) / half
        p.append(part(s.box(a - 0.3, a + 0.3, 13.0, 13.6), 0, round(6.6 + 5.0 * (1 - t * t), 2)))
    mark = ['...........',
            '...#####...',
            '.#########.',
            '###########',
            '#..#####..#',
            '...#.#.#...',
            '...#.#.#...',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '###########']
    return {'o': [s.box(-40, 40, -8, 12)], 'p': p, 'v': 49.5, 'g': mark}
