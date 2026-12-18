"""Art Institute of Chicago, 111 South Michigan Avenue (Shepley, Rutan and Coolidge, 1893; Modern Wing and Nichols
Bridgeway Renzo Piano, 2009).

OpenStreetMap outlines the whole complex well, on both sides of the railway tracks, with McKinlock Court open in the
east half, but stands all of it at 8 m (the Modern Wing at 9.6 m), with no pediment, no sunshade roof and no bridge.
Here the mapped outline is kept as the low ground of the complex, and on it stand: the 1893 building on Michigan Avenue
with its pedimented middle, the steps and the two lions; the two long wings beside the tracks (Morton to the south,
Ferguson to the north); Gunsaulus Hall across the tracks; the buildings east of the tracks round McKinlock Court, with
the Rice Building to the south and the Columbus Drive front; and the Modern Wing, its east pavilion under the thin
"flying carpet" held clear of the roof, Griffin Court, the west pavilion, and the Nichols Bridgeway falling north over
Monroe Street to Millennium Park.

Sources: the front view from Michigan Avenue and a view of the Bridgeway (Wikimedia Commons, "20070622 Art Institute of
Chicago Front View.JPG", "Nichols Bridgeway 090516.JPG") and the Wikipedia articles on the building and the Bridgeway.
Published: the Bridgeway's length, 190 m, and that it lands on the west pavilion's third floor. Every plan position is
OpenStreetMap's. Every height is an estimate, read from the front view against its doors and people (wings about 18 m
to the cornice, the pediment's peak about 25 m) or, east of the tracks, from the number of storeys; the Bridgeway's
line (straight north from the west pavilion) and its width are estimates too.

`along` runs north up Michigan Avenue; `out` runs east, away from the avenue, over the tracks to Columbus Drive. The
frame's origin is the pin, which lies in Gunsaulus Hall. The avenue front is at out = -78 (the middle at -81), the
tracks lie between out = -5 and 54, Columbus Drive is at out = 165.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    m = h.mapped
    # The ground of the whole complex as mapped (with McKinlock Court open), one low storey everywhere.
    p = [[m['p'][0][0], 0, 9.0, 0, '', None, 0]]

    # The 1893 building: a long block to the cornice under a low hipped roof, the middle standing forward and higher
    # under the pediment (the part runs back through the block so that its gable faces the avenue).
    p.append(part(s.box(-53.9, 44.5, -77.9, -21.9), 0, 20.5, 2.5, 'hipped'))
    p.append(part(s.box(-19.5, 9.1, -81.4, -30), 0, 25.0, 5.5, 'gabled'))
    # The steps, and the two lions on their plinths at the steps' ends.
    p.append(part(s.box(-21, 10.6, -89, -81.4), 0, 1.2))
    p.append(part(s.box(-17, 6.6, -85, -81.4), 0, 2.4))
    for a in (-27.5, 14.1):
        p.append(part(s.box(a, a + 3, -91, -86), 0, 2.0))
        p.append(part(s.box(a + 0.8, a + 2.2, -90.3, -86.7), 2.0, 4.0))
    # The two wings along the west side of the tracks.
    p.append(part(s.box(-116, -53.9, -22.4, -5), 0, 15.0))
    p.append(part(s.box(44.5, 109.4, -24.9, -8.3), 0, 15.0))
    # Gunsaulus Hall, the galleries that bridge the tracks.
    p.append(part(s.box(-12.1, 6.9, -21.9, 56), 0, 14.0))

    # East of the tracks: the ranges round McKinlock Court (open from along -15.9 to 13.8, out 81.2 to 120.3).
    p.append(part(s.box(-24.3, 58.8, 54.5, 81.2), 0, 14.0))        # west range
    p.append(part(s.box(-24.3, -15.9, 81.2, 120.3), 0, 12.0))      # south range
    p.append(part(s.box(13.8, 58.8, 81.2, 120.3), 0, 13.0))        # north range
    p.append(part(s.box(-24.3, 58.8, 120.3, 154), 0, 13.0))        # east range
    p.append(part(s.box(-12.4, 12, 154, 164.9), 0, 11.0))          # the Columbus Drive entrance
    p.append(part(s.box(22.8, 52, 93.7, 129), 13.0, 16.0))         # the hall in the north range
    # The Rice Building and the block south of it.
    p.append(part(s.box(-125.9, -24.3, 54.5, 98), 0, 17.0, 2.0, 'hipped'))

    # The Modern Wing. East pavilion: three floors of galleries, and over them the flying carpet, a thin sheet on
    # slender posts, wider than the pavilion on every side.
    p.append(part(s.box(63, 123, 86, 143), 0, 18.0))
    for a in (66, 120):
        for o in (89, 140):
            p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 18.0, 21.4))
    p.append(part(s.box(59, 127.5, 80, 147.5), 21.4, 22.2))
    # Griffin Court, the tall hall between the pavilions, and the west pavilion.
    p.append(part(s.box(60, 123, 76, 86), 0, 19.0))
    p.append(part(s.box(76.5, 117.5, 45.7, 76), 0, 14.5))
    # The Nichols Bridgeway: a thin blade from the west pavilion's third floor, falling north to the park.
    n, a0, a1 = 10, 117.5, 300.0
    for i in range(n):
        top = 11.5 - 10.3 * (i + 0.5) / n
        p.append(part(s.box(a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n, 58.5, 63), max(0, top - 1.4), top))
    for a in (150, 185, 222):                                       # its piers either side of Monroe Street
        p.append(part(s.box(a - 0.6, a + 0.6, 60, 61.5), 0, 11.5 - 10.3 * (a - a0) / (a1 - a0) - 1.4))

    # Its mark: the Michigan Avenue front, the pediment over three arches, the steps, a lion at each end.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#######.#',
            '###########']
    # Seen from Michigan Avenue at Adams Street: the camera looks east at the front.
    return {'o': m['o'], 'p': p, 'v': 90, 'g': mark}
