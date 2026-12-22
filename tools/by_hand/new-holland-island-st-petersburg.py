"""New Holland Island, St Petersburg: the Bottle (Butylka), the round former naval prison on the island's west tip.

The island holds several buildings (the 18th-century timber warehouses, the Commandant's House, the Kuznya, the arch
over the canal). The record's pin (59.928889, 30.29) falls on the middle of the island, on the southern warehouse
range beside the arch, not on any one building; the drawing is the island's signature building, the Bottle, which
stands about 130 m west-north-west of the pin (Wikidata Q115362684: 59.92948, 30.28778).

The Bottle: naval prison by A. E. Staubert, 1823-1829, a ring of three storeys around an open round courtyard,
restored and reopened in 2017 (cafes, shops, studios). Brick walls, a light cornice, a flat roof with a railing.

Sources: OpenStreetMap relation 1404157 ("Бутылка", 3 levels) for the plan: outer ring about 59 m across, courtyard
about 35 m, with a stair block pushing into the court on its north and south sides; Russian Wikipedia (architect,
dates, three storeys); the Commons photograph "New Holland SPB The Bottle (img1).jpg" (three storeys, cornice, flat
roof with railing). Published: three storeys, the plan as mapped. Estimated: wall height 13.5 m to the cornice
(about 4.5 m a storey from the photograph), cornice to 14.2 m, the court stair blocks to 14.5 m.

Frame: centred on the ring; `along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 59.929391, 30.287827)
    R, r = 29.4, 17.5
    p = []
    # the ring, in four quarters so no piece wraps on itself
    for d in (0, 90, 180, 270):
        p.append(h.part(s.arc(0, 0, r, R, d, d + 90, 12), 0, 13.5))
        # the cornice: a thin band a little wider than the wall, under the flat roof
        p.append(h.part(s.arc(0, 0, r - 0.3, R + 0.5, d, d + 90, 12), 13.5, 14.2))
    # stair blocks pushing into the courtyard, north and south (seen in the mapped inner ring)
    p.append(h.part(s.box(-5, 8, -17.0, -12.8), 0, 14.5))
    p.append(h.part(s.box(-4, 8.5, 12.8, 17.0), 0, 14.5))
    outer = s.circle(0, 0, R, 36)
    court = s.circle(0, 0, r, 36)
    mark = [
        '..#######..',
        '.#.......#.',
        '###########',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.###.#.#',
        '#....#....#',
        '###########',
    ]
    return {'o': [outer, court], 'p': p, 'v': 270, 'g': mark}
