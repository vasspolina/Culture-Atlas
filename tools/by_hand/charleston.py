"""Charleston, the farmhouse at Firle, near Lewes, East Sussex (a Sussex farmhouse of the 17th and 18th centuries, home of
Vanessa Bell and Duncan Grant from 1916; the house of the Charleston Trust, open since 1986).

The record stands for Charleston, and its building is the farmhouse, OpenStreetMap way 140979049 "Charleston House"
(tourism=museum, wikidata Q493543). The record's pin (50.843263, 0.116469) is about 90 m north-east of it, in the field
beyond the pond; the house stands at about 50.84269, 0.11556. The Charleston venue in Lewes and the 2018 galleries
and barns in the farmyard south-west of the house are not drawn.

The house is a plain double-depth block of two storeys under one tiled hipped roof with dormers, its walls flint,
brick and render. Photographs seen: Wikimedia Commons "Charleston, Firle.jpg" (the south front from the south-east:
the long side with three dormers and two tall rendered chimney stacks, the low west wing at its left),
"Charleston Farmhouse, Sussex.jpg" (the east face across the pond: one dormer over a central door) and geograph
1382261 (the south front close up). Published: nothing beyond the plan. The footprint is OpenStreetMap's (about 21 m by
16.5 m, square-cornered), which fits the photographs' proportion of five bays by four. The lower west range is
OpenStreetMap way 140979076 (now the house cafe), joined to the house at its west end. Estimated from the photographs:
eaves 6 m, the roof rising 5.5 m to about 11.5 m, the chimneys about 14 m, the dormers and the west range (eaves 3.5 m,
hipped roof to 6 m).

Frame: h.site(108) at the house's south-west corner (0.1154542, 50.8426316): `along` runs east-south-east along the
south front, `out` runs south-south-west, so the house lies at negative `out`. In metres.
"""

LAT, LON = 50.8426316, 0.1154542


def draw(h):
    s = h.site(108, LAT, LON)
    part = h.part
    house = s.box(-1.1, 19.9, -16.5, 0)
    wing = s.ring([(-10.5, -11.3), (-4.5, -11.4), (-4.5, -7.7), (-1.1, -7.8), (-1.1, 0.0), (-10.4, 0.1)])
    p = [
        part(s.box(-1.1, 19.9, -16.5, 0), 0, 11.5, 5.5, 'hipped'),       # the house
        part(wing, 0, 6, 2.5, 'hipped'),                              # low west range (cafe)
        part(s.box(4.2, 5.6, -9.2, -8.2), 9, 14.2),                   # west chimney stack, on the ridge
        part(s.box(14.6, 15.9, -7.8, -6.8), 9, 14.5),                 # east chimney stack
    ]
    for a in (3.6, 10.0, 16.4):                                       # three dormers on the south roof
        p.append(part(s.box(a - 1.1, a + 1.1, -2.6, -0.7), 6, 8.3, 0.9, 'gabled'))
    p.append(part(s.box(17.6, 19.4, -9.4, -7.2), 6, 8.3, 0.9, 'gabled'))   # dormer on the east roof, over the door
    return {
        'o': [house, wing],
        'p': p,
        'v': 330,
        'g': [
            '...#....#..',
            '...#....#..',
            '..#######..',
            '.#.#..#.##.',
            '###########',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
