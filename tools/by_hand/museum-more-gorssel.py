"""Museum MORE, Gorssel (former town hall, A. J. Jansen, 1914; extension Hans van Heeswijk architecten, 2012 to 2015).

The record's pin is on the bus stop called "Museum MORE", about 180 m south of the building. The museum stands at
Hoofdstraat 28, 52.19947 N, 6.20058 E (OpenStreetMap node "MORE Gorssel"), on OpenStreetMap way 259838560
(building=museum, two levels, BAG 0262100000000301). That outline matches the PDOK aerial photograph (2025 ortho) and is
kept here as the footprint; there was no mapped file, so it was read from the OpenStreetMap API.

What it is: the brick town hall of 1914, two storeys under a near-square hipped roof, at the south-west corner; east of
it a glass-roofed lobby strip; and north-east of that seven galleries in pale French limestone, flat-roofed boxes
whose north-west faces step forward one after another, so the front reads as a row of staggered stone blocks with tall
glass slits between them (photographs by the architect on e-architect.com, front at dusk, entrance, garden side,
lobby; aerial photograph from PDOK). Published: about 4,800 m2 floor area, town hall about 700 m2, seven galleries on
two floors. Estimated from the photographs: town hall eaves 9.5 m and roof 15.5 m; stone boxes 11 m; lobby and back
strip 10.5 m; rooflight bands 0.7 m above the gallery roofs.

`along` runs east-north-east (bearing 72) along the building's south side, from the town hall's west wall (along = 0);
`out` runs south-south-east, so the stepped front towards the north-west has negative `out` (-29 to -50).
"""


def draw(h):
    s = h.site(72, 52.1993802, 6.2005703)
    part = h.part
    outline = s.ring([
        (22.0, -29.1), (26.8, -29.2), (26.8, -37.3), (37.0, -36.7), (37.0, -43.8), (47.3, -43.2), (47.3, -50.3),
        (58.1, -50.3), (58.1, -46.3), (60.1, -46.3), (60.1, -30.3), (58.2, -30.5), (58.2, -13.5), (52.6, -14.1),
        (52.5, -6.1), (53.0, -6.1), (53.0, 7.5), (16.6, 7.5), (16.6, -0.9), (15.5, 0.0), (0.0, 0.0), (0.0, -17.1),
        (15.4, -17.1), (16.9, -17.8), (16.9, -23.0), (20.7, -23.0), (20.7, -28.0)])
    p = []
    # The 1914 town hall: brick walls to the eaves, a hipped roof with a short ridge running north-south.
    p.append(part(s.box(0, 15.5, -17.1, 0), 0, 15.5, 6.0, 'hipped'))
    p.append(part(s.box(9.5, 10.6, -12.0, -10.8), 13.0, 17.0))          # chimney
    # The entrance hall between the town hall and the first gallery (glass front, stone frame).
    p.append(part(s.ring([(16.6, -0.9), (16.6, -17.8), (16.9, -17.8), (16.9, -23.0), (20.7, -23.0), (20.7, -28.0),
                          (22.0, -29.1), (22.0, -13.3), (16.6, -13.3)]), 0, 11.0))
    # The glass-roofed lobby strip along the town hall's east side and the back (south) strip of offices and stores.
    p.append(part(s.box(16.6, 52.6, -13.3, -6.5), 0, 10.5))
    p.append(part(s.ring([(16.6, -6.5), (52.5, -6.5), (52.5, -6.1), (53.0, -6.1), (53.0, 7.5), (16.6, 7.5)]), 0, 10.5))
    # Four stone boxes stepping forward to the north-west, each a pair of galleries, with rooflight bands.
    boxes = [(22.0, 26.8, -29.1), (26.8, 37.0, -37.0), (37.0, 47.3, -43.5), (47.3, 58.1, -50.3)]
    for a0, a1, front in boxes:
        p.append(part(s.box(a0, a1, front, -13.3), 0, 11.0))
        m = (a0 + a1) / 2
        p.append(part(s.box(m - 0.6, m + 0.6, front + 1.5, -14.5), 11.0, 11.7))
    # The last box runs back to the lobby; the narrow strip along the east end is lower.
    p.append(part(s.box(52.6, 58.2, -50.3, -13.5), 0, 11.0))
    p.append(part(s.box(58.1, 60.1, -46.3, -30.3), 0, 8.0))
    # Its mark: the hipped town hall at the right, the stepped stone blocks to its left.
    mark = ['........#..',
            '.......###.',
            '......#####',
            '#.##.######',
            '##.##.#####',
            '##.##.#.#.#',
            '##.##.#####',
            '##.##.#.#.#',
            '###########']
    # Seen from the street to the north-west, looking south-south-east at the stepped front and the town hall.
    return {'o': [outline], 'p': p, 'v': 162, 'g': mark}
