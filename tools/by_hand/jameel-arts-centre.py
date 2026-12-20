"""Jameel Arts Centre, Jaddaf Waterfront, Dubai (Serie Architects, opened November 2018; gardens Anouk Vogel).

From Serie's drawings as published by ArchDaily (site/roof plan, third-floor plan, long section), Rory Gardiner's views
across Dubai Creek and from above (ArchDaily), and the Dezeen and Art Jameel descriptions: white aluminium-clad boxes of
one to three storeys in two clusters, galleries to the west and the library, studios and offices to the east, tied
together by a single-storey concrete colonnade that wraps the whole site, with an open entrance passage between the
clusters and a long triangular garden on the south side. Published: about 10,000 m2 over three storeys, a site about
130 m by 60 m. Estimated: every height, read from the section (scaled on the colonnade, about 4.2 m) and the creek
photographs: the three tallest gallery boxes 17 to 19 m, two-storey boxes about 12 m, the east stair tower 15 m.
The plan positions are corners read off the roof plan in pixels and fitted to OpenStreetMap's outline of the centre
(relation 10547409; its corners agree with the plan within about 2 m); `px` turns a plan pixel into metres east (along)
and south (out) of the pin, with the plan's west tip on OpenStreetMap's west corner.
"""


def draw(h):
    s = h.site(90)                # along = east, out = south
    part = h.part

    def px(x, y):
        return (-31.6 + (x - 390) / 11.6, -(14.1 - (y - 488) / 11.6))

    def poly(*pts):
        return s.ring([px(x, y) for x, y in pts])

    p = []
    col = 4.2
    # The colonnade's roof: the west podium round the gallery cluster, the strip along the triangular garden, and the
    # east podium; the entrance passage between them and the garden itself stay open.
    p.append(part(poly((390, 488), (700, 228), (1095, 275), (1068, 550), (812, 768), (878, 962)), 0, col))
    p.append(part(poly((878, 962), (1160, 597), (1132, 582), (858, 936)), 0, col))
    p.append(part(poly((1245, 290), (1670, 368), (1812, 528), (1772, 602), (1228, 522)), 0, col))
    # The gallery boxes (west cluster), each slightly askew, as on the roof plan.
    boxes = [
        (((785, 293), (975, 300), (972, 402), (785, 395)), 12.5),   # north box on the creek
        (((703, 378), (838, 388), (825, 535), (690, 525)), 18.5),   # the tall three-storey gallery stack
        (((588, 438), (697, 445), (688, 598), (575, 590)), 19.0),   # west box with the plant level on top
        (((808, 462), (955, 470), (940, 647), (803, 638)), 17.0),   # middle box, three storeys
        (((955, 373), (1088, 383), (1072, 550), (945, 540)), 12.0), # beside the entrance passage
        (((655, 595), (810, 602), (803, 712), (648, 705)), 9.0),    # south box
        (((592, 590), (635, 592), (633, 630), (590, 628)), 6.0),    # small annex
        # east cluster: library, studios, offices
        (((1240, 330), (1365, 342), (1358, 463), (1230, 455)), 8.5),
        (((1355, 405), (1488, 415), (1478, 522), (1345, 512)), 15.0),  # stair and lift tower
        (((1488, 357), (1668, 375), (1650, 530), (1478, 520)), 10.5),
        (((1665, 445), (1745, 455), (1728, 580), (1645, 570)), 8.0),
    ]
    for pts, top in boxes:
        p.append(part(poly(*pts), 0, top))
    outline = [(390, 488), (700, 228), (1095, 275), (1245, 290), (1670, 368), (1812, 528), (1772, 602), (1228, 522),
               (1160, 597), (878, 962)]
    o = poly(*outline)
    # Its mark: the creek view, a cluster of stacked white boxes over the low colonnade.
    mark = ['...........',
            '..###......',
            '..###......',
            '.#####.##..',
            '.#####.##..',
            '########...',
            '########.##',
            '###########',
            '#.#.#.#.#.#']
    # Seen from across the creek: the camera looks south.
    return {'o': [o], 'p': p, 'v': 180, 'g': mark}
