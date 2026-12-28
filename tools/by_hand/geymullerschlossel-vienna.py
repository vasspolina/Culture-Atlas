"""MAK Geymüllerschlössel, Vienna: a small summer palace on a slope, white under a dark hipped roof.

Towards the garden, on the uphill side, a canted room bulges out under a green dome on a flared skirt; at the east end stands
a lower block with a flat terrace roof and an open arcade at its garden corner; towards the street the house shows two
storeys with a recessed loggia of three bays.
Measured, from Austria's open 1 m laser surface model (BEV, ALS), counted from 270.2 m above the sea, the lawn before the
street front: eaves 9.8, ridge 13.2, dome 14.4, terrace block 9.8, west pavilion 10.8. Plan: OpenStreetMap; the line of the
roofs from Austria's open aerial (basemap.at).
The garden behind lies about 3.7 m higher, so on that side the house is one storey over a low base; the drawing stands on
one level and shows the hidden storey there.
Seen in photographs: garden, street front, east end, north-west side. Scaled in them, so estimates: the steps of the
dome's skirt, the loggia openings and their columns, the west terrace at 3.5.
Left out: the dome's finial, dormers, balustrade, garden steps, chimneys.
`along` runs east-south-east with the street front; `out` south-south-west, towards the street gate.
"""


def draw(h):
    s = h.site(100, 48.2437, 16.3073)
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def post(a, o, z0, z1):
        p.append(h.part(s.circle(a, o, .24, 8), z0, z1))

    # The main house, with the loggia cut into the street front.
    l0, l1 = -3.4, 2.4
    p.append(h.part(s.ring([(-11.4, -16.5), (10.5, -16.6), (10.5, -.9), (l1, -.9), (l1, -3), (l0, -3), (l0, -.9), (-11.4, -1)]), 0, 9.8))
    box(l0, l1, -3, -.9, 8.9, 9.8)
    box(l0, l1, -3, -.9, 4.6, 4.9)
    for i in range(4):
        a = l0 + .35 + i * (l1 - l0 - .7) / 3
        post(a, -1.2, 0, 4.6)
        post(a, -1.2, 4.9, 8.9)
    box(-11.6, 10.7, -16.8, -.7, 9.8, 13.2, 3.4, 'hipped')
    # The west pavilion and the walled terrace beside it.
    box(-14.9, -11.4, -16.4, -8.8, 0, 9.6)
    box(-15.1, -8, -16.6, -8.6, 9.6, 10.8, 1.2, 'hipped')
    box(-15.7, -11.4, -8.8, -1.4, 0, 3.5)
    # The east block: solid towards the street, an open arcade at the garden corner, a flat terrace on top.
    box(10.5, 16.7, -6.4, -1, 0, 8.4)
    box(10.5, 16.4, -11.7, -6.4, 0, 4.9)
    for a in (11, 12.7, 14.4, 16.1):
        post(a, -11.4, 4.9, 8.4)
    for o in (-9.8, -8.2):
        post(16.1, o, 4.9, 8.4)
    box(10.5, 16.8, -11.9, -.8, 8.4, 9.8)
    # The domed room: eight-sided, its roof flaring up to the dome.
    c = (-.7, -14.3)

    def eight(r):
        k = r * .4142
        return s.ring([(c[0] + x, c[1] + y) for x, y in ((-k, -r), (k, -r), (r, -k), (r, k), (k, r), (-k, r), (-r, k), (-r, -k))])

    p.append(h.part(eight(4.7), 0, 9.8))
    for r, z0, z1 in ((4.95, 9.8, 10.1), (4.5, 10.1, 10.5), (4.1, 10.5, 10.9), (3.8, 10.9, 11.4), (3.6, 11.4, 12.1)):
        p.append(h.part(eight(r), z0, z1))
    p.append(h.part(s.circle(*c, 3.5, 32), 12.1, 14.4, 2.3, 'dome'))

    o = [s.ring([(-15.7, -1.4), (-15.7, -8.8), (-14.9, -8.8), (-14.9, -16.4), (-5.4, -16.5), (-2.65, -19), (1.25, -19), (4, -16.5), (10.5, -16.6),
                 (10.5, -11.7), (16.6, -11.7), (16.7, -1), (-11.4, -1), (-11.4, -1.4)])]
    # Its mark: the dome over the garden front.
    mark = ['....###....',
            '...#####...',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, looking south-west at the dome and the arcade.
    return {'o': o, 'p': p, 'v': 212, 'g': mark}
