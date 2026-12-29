"""Istanbul Naval Museum (Deniz Muzesi), Besiktas: the L-shaped building by Teget Mimarlik that opened on 4 October 2013,
joined by a glazed foyer to the older museum building on the avenue.

Measured: the plan, from the architects' ground-floor drawing (ArchDaily and Arch2O published the set), laid on
OpenStreetMap's outline of the new building (way 498861869), which it fits; the heights of the new building, from the
architects' sections and quay elevation with their scale bar: roof 15.2 m above the hall floor, the roof between the
fingers 14.1 m, the copper portals 13.5 m, the white box over the entrance hanging from 6 m up. The dashed outline of the
old building in the same section gives its eave (12.6 m) and ridge (15 m). Seen: the entrance front, the quay front, and
everything from above (Esri World Imagery). Estimated: the roof of the foyer (7.2 m), from the entrance photograph.
Heights are counted from the quay; the ground on the avenue side is about 2.7 m higher and is drawn level.

The known side is the quay: a saw-tooth of blind white fingers with copper-framed windows between them, a hall for the
imperial caiques behind each. `along` runs north-east along the quay (bearing 64), `out` runs south-east to the water, from
the west corner of the entrance front.
"""


def draw(h):
    k = 5.68                            # the plan drawing's pixels to a metre
    s = h.site(64, 41.0413801, 29.0050220)
    part = h.part

    def m(x, y):
        return ((x - 473) / k, (y - 270) / k)

    def box(x0, x1, y0, y1):
        (a0, o0), (a1, o1) = m(x0, y0), m(x1, y1)
        return s.box(a0, a1, o0, o1)

    def ring(pts):
        return s.ring([m(*q) for q in pts])

    p = [
        # The arm on the entrance court: a glass storey, and the white box hung over it, standing 3 m forward.
        part(box(473, 633, 270, 480), 0, 6),
        part(box(473, 633, 253, 480), 6, 15.2),
        # The back of the halls, across the whole width, and the offices down the west side.
        part(box(473, 979, 480, 537), 0, 15.2),
        part(box(473, 518, 537, 745), 0, 15.2),
        # The foyer that joins the old building.
        part(box(633, 745, 270, 376), 0, 7.2),
        part(box(745, 808, 270, 303), 0, 7.2),
    ]
    # The white fingers.
    for x0, x1, y1 in ((599, 633, 767), (668, 702, 731), (737, 771, 714), (805, 840, 697), (875, 910, 661), (945, 979, 645)):
        p.append(part(box(x0, x1, 537, y1), 0, 15.2))
    # The halls between them, lower, each ending in a copper portal with the glass set back in it.
    for x0, x1, g0, g1, y0, y1 in ((522, 594, 518, 599, 737, 783), (637, 662, 633, 668, 718, 748), (706, 731, 702, 737, 702, 733),
                                   (776, 801, 771, 805, 684, 713), (845, 870, 840, 875, 650, 680), (914, 940, 910, 945, 632, 662)):
        p.append(part(box(g0, g1, 537, y0), 0, 14.1))
        p.append(part(box(x0, x1, y0, y1 - 14), 0, 13))
        p.append(part(box(x0, x0 + 4, y0, y1), 0, 13))
        p.append(part(box(x1 - 4, x1, y0, y1), 0, 13))
        p.append(part(box(x0, x1, y0, y1), 13, 13.5))
    # The older building on the avenue, under a tiled hipped roof.
    old = [(757, 193), (918, 230), (932, 262), (932, 376), (757, 376), (757, 312), (806, 312), (806, 252), (745, 238)]
    p.append(part(ring(old), 0, 12.6))
    p.append(part(ring([(757, 193), (918, 230), (908, 275), (745, 238)]), 12.6, 15, 2.4, 'hipped'))
    p.append(part(box(806, 932, 252, 376), 12.6, 15, 2.4, 'hipped'))
    p.append(part(box(757, 880, 312, 376), 12.6, 14.8, 2.2, 'hipped'))

    outline = [ring([(473, 253), (633, 253), (633, 270), (808, 270), (808, 303), (745, 303), (745, 376), (633, 376), (633, 480),
                     (979, 480), (979, 645), (945, 645), (940, 662), (914, 662), (910, 661), (875, 661), (870, 680), (845, 680),
                     (840, 697), (805, 697), (801, 713), (776, 713), (771, 714), (737, 714), (731, 733), (706, 733), (702, 731),
                     (668, 731), (662, 748), (637, 748), (633, 767), (599, 767), (594, 783), (522, 783), (518, 745), (473, 745)]),
               ring(old)]
    # The quay front: the fingers stepping back, dark glass between, the widest hall on the left.
    mark = ['####.......',
            '#######....',
            '#########..',
            '###########',
            '#..#.##.#.#',
            '#..#.##.#.#',
            '#..#.##.#.#',
            '#..#.##.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 334, 'g': mark}
