"""Marcel Breuer House at Pocantico, 200 Lake Road, Pocantico Hills (Marcel Breuer, 1949, built as the House in the
Museum Garden at MoMA; cut into four sections and re-erected here in 1950; staff annex 1952).

Sources: the Historic American Buildings Survey record HABS NY-6334-G (2010): its written data and its drawings
on Wikimedia Commons (sheet 1, site plan; sheet 3, elevations). Coordinates from the house's Wikipedia article.
Published (HABS): a rectangle 78'-2 1/2" x 24'-2 1/2" (23.84 x 7.38 m); butterfly roof 10'-6" at the south end, its
valley 9'-0" at 24'-3" from the south end, 14'-10 1/4" at the north end; chimney 17'-1 1/4"; the annex 14'-6" x 26'-0".
Heights here are from the ground, which lies 6 1/2" below the floor at the south end and up to 2'-7" below it at the
north end; I added about 0.15 to 0.35 m for that (an estimate). The chimney's place is read off the site plan and the
east elevation (about 19.4 m from the south end, 3.5 m in from the west wall). The roof is drawn as 1 m strips, each
flat at the roof's height over it.
Position: OpenStreetMap's footprints (Westchester County GIS) for the house (23.2 x 8.0 m) and the annex. The house
runs about 50 degrees east of north; HABS calls its long sides east and west, the high end north. `along` runs the
west wall from the south end to the north end; `out` runs across it towards the entrance (east) side and the annex.
"""


def draw(h):
    # the house's southwest corner on its west side, from the mapped outline
    s = h.site(49.7, 41.0924441, -73.8398409)
    part = h.part
    a0, a1 = -0.34, 23.50          # 23.84 m, centred on the mapped 23.16 m
    o0, o1 = 0.31, 7.69            # 7.38 m, centred on the mapped 8.01 m
    valley = a0 + 7.39
    south, low, north = 3.35, 2.90, 4.85

    def roof(a):
        if a <= valley:
            return south + (low - south) * (a - a0) / (valley - a0)
        return low + (north - low) * (a - valley) / (a1 - valley)

    p = []
    # the butterfly roof: strips across the house, short ones near the valley
    cuts = [a0, a0 + 1.2, a0 + 2.4, a0 + 3.6, a0 + 4.8, a0 + 5.9, a0 + 6.8, valley, valley + 0.9, valley + 1.9]
    a = valley + 1.9
    while a < a1 - 0.5:
        a = min(a + 1.05, a1)
        cuts.append(a)
    if cuts[-1] < a1:
        cuts.append(a1)
    for x0, x1 in zip(cuts, cuts[1:]):
        p.append(part(s.box(x0, x1, o0, o1), 0, round(max(roof(x0), roof(x1)), 2)))
    # the stone chimney beside the stair, north of the entrance
    p.append(part(s.box(19.1, 19.86, 3.15, 3.76), 0, 5.55))
    # the staff annex, 1952, flat-roofed, to the east of the south end
    annex = [[-73.8396435, 41.0923638], [-73.8396985, 41.0923297], [-73.8397624, 41.0923884],
             [-73.8397074, 41.0924225], [-73.8396435, 41.0923638]]
    p.append([[annex], 0, 3.0, 0, '', None, 0])

    outline = [s.box(a0, a1, o0, o1), annex]
    return {
        'o': outline,
        'p': p,
        'v': 160,
        'g': [
            '..........#',
            '........###',
            '#.....#####',
            '###..######',
            '###########',
            '###########',
            '###########',
        ],
    }
