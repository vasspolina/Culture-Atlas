"""SOSORO Museum (Preah Srey Icanavarman Museum of Economy and Money), 19 Street 106, Phnom Penh: a two-storey colonial
office building of the early twentieth century, restored by the National Bank of Cambodia and opened as the museum in
2019. A plain block of nine bays under a hipped tile roof, with a bowed porch carrying a balcony in the
middle of the front.

The place is read off Esri World Imagery at zoom 19: the tiled roof is 37.5 by 20 m, and it is drawn 2.5 m south of
where the roof shows, for the lean of the picture. OpenStreetMap has the same block (way 152126876) a further 4 m
south-east, which the imagery does not bear out. The front comes from photographs with the museum's name wall before
it: a drone view on the museum's own Facebook page, Alamy and Dreamstime views, a television drone view. Nothing is
published for the heights. Read from the photographs: two tall floors, cornice 10.5 m (doors and people on the porch),
porch 4.4 m. Estimated: the ridge (14 m, from the slope seen in the drone views), the depth of the porch (3 m).
The glazed garden room added behind, seen in two photographs, is left out: its place on the plan is not settled.

`along` runs with the front (bearing 82.3, east), `out` runs to the front, south to Street 106; both from the middle
of the block.
"""
import math


def draw(h):
    s = h.site(82.3, 11.5743548 + 5.5 / 111320, 104.9254421 - 4 / 109058)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The block, its cornice, the tiled roof behind it.
    add(-18.75, 18.75, -10, 10, 0, 10)
    add(-19.1, 19.1, -10.35, 10.35, 10, 10.5)
    add(-18.4, 18.4, -9.6, 9.6, 10.5, 14, 3.5, 'hipped')
    # The bowed porch: a slab on columns, the balcony's edge above it.
    bow = [(10 * math.sin(math.radians(t)), 10 + 3.2 * math.cos(math.radians(t))) for t in range(-90, 91, 15)]
    p.append(h.part(s.ring(bow), 4.4, 5.2))
    for a in (-4.6, 4.6):
        add(a - .3, a + .3, 12, 12.6, 0, 4.4)
    # The steps under it, and the end bays, which stand a little forward.
    add(-5.4, 5.4, 10, 14, 0, .6)
    add(-5.4, 5.4, 10, 12.8, .6, 1.1)
    for a in (-18.75, 13.6):
        add(a, a + 5.15, 10, 10.7, 0, 10)
        add(a - .35, a + 5.5, 10, 11.05, 10, 10.5)

    outline = [s.ring([(-18.75, -10), (18.75, -10), (18.75, 10)] + bow[::-1] + [(-18.75, 10)])]
    # The hipped roof, two floors of windows, the bowed porch in the middle.
    mark = ['...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 352, 'g': mark}
