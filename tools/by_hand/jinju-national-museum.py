"""Jinju National Museum, inside Jinju Fortress, Namgang-ro 626-35, Jinju (Kim Swoo-geun; opened November 1984).

A wide hall under tiled roofs that rise in tiers to a small lantern, after the outline of a wooden pagoda, on walls of rough
grey stone; low flat-roofed stone blocks stand round it, and a lower tiled porch faces the lawn on the east.
Plan: OpenStreetMap (way 458947906) for the outline and the low blocks, the Esri picture for the tiers. No height is published: they are
estimated from the photographs in the Jeonbuk Ilbo's article on the building (31 March 2025: front, front from the lawn, and a
raised view of the back), scaled by the width of the roof: porch eave 3.6 m, main eave 5.6 m, top 17 m. The small folds
at the corners of the tiers are left out, and so are the white building to the south and the other houses in the fortress.
Architect, date and the pagoda idea: the same article.
`along` runs from the back to the front (bearing 74), `out` to its right, south-south-east.
"""


def draw(h):
    s = h.site(74, 35.188922, 128.076955)
    part, box = h.part, s.box
    p = []
    A, O = -6.5, -9

    def tier(r0, r1, eave, top, lip=0.5):
        """One tier of roof: four slopes from a half-width r0 up to r1."""
        q = lambda r: [(A - r, O - r), (A + r, O - r), (A + r, O + r), (A - r, O + r)]
        lo, hi = q(r0), q(r1)
        for i, to in enumerate((344, 74, 164, 254)):
            j = (i + 1) % 4
            p.append([[s.ring([lo[i], lo[j], hi[j], hi[i]])], eave, top, round(top - eave - lip, 2), 'skillion', to, 0])
        p.append(part(s.ring(hi), eave, round(top - 0.3, 2)))

    p.append(part(box(A - 19.5, A + 19.5, O - 19.5, O + 19.5), 0, 5.6))
    tier(22.5, 16.6, 5.6, 8.2)
    p.append(part(box(A - 16.4, A + 16.4, O - 16.4, O + 16.4), 7.4, 8.6))
    tier(17.4, 13.2, 8.4, 10.5)
    p.append(part(box(A - 13, A + 13, O - 13, O + 13), 9.8, 10.9))
    tier(13.8, 5, 10.7, 13.4)
    tier(4.9, 1.5, 12.9, 16.9, 0.3)
    # The porch on the east, its roof lower than the rest, on posts.
    p.append(part(box(13, 17.5, -18, 2), 0, 3.8))
    p.append([[box(13, 22, -19.5, 3.5)], 3.6, 6, 2, 'skillion', 74, 0])
    for o in (-18, -11.2, -4.8, 2):
        p.append(part(box(19.6, 20.4, o - 0.4, o + 0.4), 0, 3.8))
    # The stone blocks: north, west, south, and the glass-roofed room.
    p.append(part(box(-15, 10.6, -43, -28), 0, 4))
    p.append(part(box(-27.5, -15, -38.6, -28), 0, 4))
    p.append(part(box(-67, -26, -20, 0), 0, 6))
    p.append(part(box(-32.5, -26, -24.5, 0), 0, 4.6))
    p.append(part(box(-22.8, -8.6, 10, 26.6), 0, 5))
    p.append(part(box(1.4, 17.4, 10, 21.4), 0, 5))
    o = s.ring([(-67, -20), (-32.5, -21), (-32.5, -24.5), (-27.5, -24.5), (-27.5, -38.6), (-15, -38.8), (-15, -42.6), (10.6, -43), (10.6, -31.7), (17.5, -31.7),
                (17.8, -19), (20, -19), (20.6, 3), (17, 3), (17.4, 21.4), (1.4, 21.6), (1.4, 13.8), (-8.6, 14), (-8.4, 26.2), (-22.8, 26.6), (-23, 13),
                (-27.5, 13), (-28, -0.4), (-67, 0.4)])
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '..#######..',
            '###########',
            '.#.......#.',
            '.#.#.#.#.#.']
    # The front, seen from the lawn and a little to the south.
    return {'o': [o], 'p': p, 'v': 275, 'g': mark}
