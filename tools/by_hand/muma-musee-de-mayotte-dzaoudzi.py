"""MuMa, Musée de Mayotte, Dzaoudzi: the old barracks, "1845" on its front.

Measured: the footprint, 43 by 8.7 m, is OpenStreetMap's; the IGN orthophoto shows the same block under one ridge.
Seen: Flickr, "Le musée de Mayotte" (2017): the long north front on the street, three storeys marked by two string
courses, under low eaves. The other sides are known only from the orthophoto.
Estimated: the heights, from the doors and windows of the front: string courses at 3.6 and 7.3 m, eaves 9.4 m, ridge
10.8 m (IGN's database gives 6.9 m for this and for all the blocks round it, too low for three storeys).
The roof is drawn as it was before cyclone Chido tore it off in December 2024. The lower block joined to the back is
left out: no source shows that it is part of the museum.
`along` runs east down the front, `out` south, away from the street.
"""


def draw(h):
    s = h.site(87.6)
    part = h.part
    # OpenStreetMap's four corners, in metres east and north of the pin.
    a0, a1, o0, o1 = -16.4, 26.8, -4.55, 4.2
    p = []
    for z0, z1 in ((0, 3.5), (3.7, 7.2), (7.4, 9.3)):
        p.append(part(s.box(a0, a1, o0, o1), z0, z1))
    for z in (3.5, 7.2):          # the string courses
        p.append(part(s.box(a0 - 0.2, a1 + 0.2, o0 - 0.2, o1 + 0.2), z, z + 0.2))
    p.append(part(s.box(a0 - 0.4, a1 + 0.4, o0 - 0.4, o1 + 0.4), 9.3, 10.8, 1.4, 'gabled'))
    mark = ['.#########.',
            '###########',
            '#.##.##.##.',
            '###########',
            '#.##.##.##.',
            '#.##.##.##.',
            '###########',
            '#.##.##.##.',
            '#.##.##.##.']
    # From the street, off the east end, as in the photograph.
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 205, 'g': mark}
