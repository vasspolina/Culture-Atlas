"""Musée municipal Ducastel-Vera (Espace Paul et André Vera), 2 rue Henri IV, Saint-Germain-en-Laye.

The former veterinary stable of the Gramont cavalry quarter (the museum's page on the city's site): one long, narrow, single-storey
range under a pitched roof, 67 m by 7 m, standing free on all sides. OpenStreetMap names it for the museum (way 132253072).

Sources: IGN LiDAR HD for the heights, the mapped outline for the walls (they agree), the IGN aerial, and photographs: the west gable
with the name painted on it, the long sides and the door (culture.saintgermainenlaye.fr, realjourneytravels.com, visitparisregion.com).
Measured above the pavement on the north side: eaves 6.0, ridge 8.3, the same from end to end (the ground falls half a metre to the
south-east, the roof does not). The fifteen roof dormers on the south slope stand in the scan too: 4.4 m apart, tops at 7.3; their
width is read from a photograph. Left out: the two small chimneys, lamps and banners.

`along` runs east, `out` south, from the pin, which is in the middle of the building.
"""


def draw(h):
    s = h.site(87.76, 48.8962559, 2.0970957)
    ring = s.box(-33.3, 33.3, -3.65, 3.65)
    p = [h.part(ring, 0, 8.3, 2.3, 'gabled')]
    for n in range(15):
        a = -30.5 + 4.43 * n
        p.append(h.part(s.box(a - 0.8, a + 0.8, 1.4, 3.1), 6, 7.3, 0.35, 'hipped'))
    return {'o': [ring], 'p': p, 'v': 45, 'g': [
        '...#.......',
        '..###......',
        '.#########.',
        '###########',
        '###########',
        '###########',
        '##.#.#.#.#.',
        '##.#.#.#.#.',
    ]}
