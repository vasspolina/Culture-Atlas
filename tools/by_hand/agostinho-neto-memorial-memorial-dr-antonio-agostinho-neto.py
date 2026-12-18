"""Memorial Dr. Antonio Agostinho Neto, Praia do Bispo, Luanda (Soviet design begun 1980, first stones 1982; finished
2005 to 2011 by Mansudae Overseas Projects; opened 17 September 2012).

The mausoleum is the building OpenStreetMap names "Mausoleu Antonio Agostinho Neto" (way 303576831), but there it is a
flat outline with no height. Its place and plan come from Esri World Imagery (zoom 19): a low podium shaped like an arrow
pointing east-south-east down the memorial's axis, toward the two pools and the half-round plaza, about 60 m along the
axis and 52 m across, with the tower at its middle. Wikipedia puts the tower at 8.82365 S, 13.21896 E, which agrees
with the aerial to 3 m. The record's pin (8.824 S, 13.219 E) is on the forecourt about 40 m south of the tower.

The tower's height, 120 m, is published (Wikipedia). Everything else is estimated from that height and from photographs
on Wikimedia Commons: two profiles from a distance ("2008 Luanda Angola 3005107443 (cropped).jpg",
"2011 Luanda Angola 6177835985.jpg"), the view along the street ("Mausoleu Agostinho Neto Luanda.JPG") and the
close view up the tower ("Memorial Antonio Agostinho Neto (19882325368).jpg"). Read off those: a stone truncated
pyramid about 26 m square to 12.5 m; on it a block on each face (12.5 to 20.5 m) and four corner legs that climb
steeply into a ribbed shaft at about 33 m; the wide body, about 9 m, from 44 m to 87 m, its foot flared like a
rocket's; above it blades to 108, 113 and 120 m. The podium's heights (terraces 5 m, the west hall 7 m, steps to the
east) are guesses from its shadows.

`along` runs east-south-east (bearing 102) along the memorial's axis, from the avenue behind the tower toward the
plaza; `out` runs south-south-west, across it. The tower stands at along = 0, out = 0.
"""


def draw(h):
    s = h.site(102, -8.823655, 13.218932)
    part = h.part
    p = []

    # The podium, from the aerial: an arrow pointing down the axis, chamfered back toward the avenue.
    podium = [(-32, -17), (-14, -23), (1, -26.5), (28, -5), (28, 5), (1, 27), (-14, 23), (-32, 17)]
    p.append(part(s.ring(podium), 0, 5.0))
    # The hall on the avenue side, a little higher, and the steps that come down to the plaza.
    p.append(part(s.ring([(-32, -17), (-14, -23), (-12, -23), (-12, 23), (-14, 23), (-32, 17)]), 5.0, 7.0))
    p.append(part(s.box(28, 33, -2.5, 2.5), 0, 2.0))
    p.append(part(s.ring([(14, -16), (28, -5), (28, 5), (14, 16)]), 0, 3.0))

    # The truncated pyramid round the sarcophagus: 26 m square at the ground to 18 m at 12.5 m, in steps.
    steps = [(0.0, 5.0, 13.0), (5.0, 7.5, 12.0), (7.5, 10.0, 11.0), (10.0, 12.5, 10.0)]
    for lo, hi, half in steps:
        p.append(part(s.box(-half, half, -half, half), lo, hi))

    # A block on each face, standing out over the pyramid's slope.
    for a, o in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if a:
            p.append(part(s.box(a * 4.5 if a > 0 else -10.5, 10.5 if a > 0 else -4.5, -3.5, 3.5), 12.5, 20.5))
        else:
            p.append(part(s.box(-3.5, 3.5, o * 4.5 if o > 0 else -10.5, 10.5 if o > 0 else -4.5), 12.5, 20.5))

    # The four corner legs, climbing steeply from the pyramid's corners into the shaft.
    legs = [(8.5, 12.5, 17.0), (7.2, 17.0, 21.0), (6.0, 21.0, 25.0), (4.8, 25.0, 29.0), (3.6, 29.0, 33.0)]
    for r, lo, hi in legs:
        for da in (1, -1):
            for do in (1, -1):
                a, o = da * r, do * r
                p.append(part(s.box(a - 1.6, a + 1.6, o - 1.6, o + 1.6), lo, hi))

    # The ribbed shaft between the legs and the body: a core with four fins.
    p.append(part(s.box(-2.8, 2.8, -2.8, 2.8), 12.5, 44.0))
    p.append(part(s.box(-3.6, 3.6, -1.0, 1.0), 20.0, 44.0))
    p.append(part(s.box(-1.0, 1.0, -3.6, 3.6), 20.0, 44.0))

    # The body: a flared foot, then the long slab with its side ribs to 87 m.
    p.append(part(s.box(-5.2, 5.2, -5.2, 5.2), 44.0, 47.0))
    p.append(part(s.box(-4.5, 4.5, -3.6, 3.6), 47.0, 87.0))
    p.append(part(s.box(-3.4, 3.4, -4.5, 4.5), 47.0, 84.0))

    # The top: a core and three blades of different heights, the tallest to 120 m.
    p.append(part(s.box(-3.0, 3.0, -3.0, 3.0), 87.0, 95.0))
    p.append(part(s.box(-1.6, 1.6, -3.2, 0.2), 87.0, 120.0, 13.0, 'pyramidal'))
    p.append(part(s.box(-1.4, 1.4, 0.6, 3.4), 87.0, 108.0, 8.0, 'pyramidal'))
    p.append(part(s.box(-3.6, -1.0, -1.4, 1.4), 87.0, 113.0, 9.0, 'pyramidal'))

    # Its mark: the rocket, two points at the top, the body, the legs and the stepped base.
    mark = ['....#......',
            '....#.#....',
            '....###....',
            '....###....',
            '....###....',
            '....###....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '.#########.']
    # Seen from the plaza: the camera looks back up the axis, west-north-west, at the steps and the tower.
    return {'o': [s.ring(podium)], 'p': p, 'v': 282, 'g': mark}
