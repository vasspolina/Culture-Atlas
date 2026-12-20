"""Raven Row, 56 and 58 Artillery Lane, Spitalfields (houses of the 1690s, remodelled by Huguenot silk merchants about
1754-57, with the rococo shopfronts; merged after the Second World War; converted into a gallery by 6a architects, 2009).

From 6a architects' project page (street photograph, location plan, ground floor plan and long section) and the
Wikipedia article on 56 Artillery Lane. Two brick terrace houses of three bays each on the south side of the lane:
four storeys (a cornice over the second floor, a plainer third floor above it), a slate mansard with dormers, chimney
stacks on the party walls, and the shopfronts across the ground floor. Behind them the 2009 galleries are low, in a
semi-basement dug about 1.5 m down (published), lit from the courtyard roof. No heights are published: estimated from
the section, taking a Georgian floor at about 3.5 m: the parapet at 14.2 m, the mansard to 17 m, the stacks to 18.5 m,
the rear galleries about 4.5 m above the lane. The ground is OpenStreetMap's way 107796312 (4 levels), which matches the
location plan's frontage of about 15 m and the houses' depth in the section (about 11 m). The block runs on south to
Frying Pan Alley; the tall flats there (20 Frying Pan Alley) are mapped separately and are left out.
`along` runs east along Artillery Lane from the party wall with No. 54 (56 is the western house, 58 the eastern);
`out` runs south into the block from the frontage.
"""


def draw(h):
    s = h.site(79.2, 51.5181684, -0.076904)
    part = h.part
    p = []
    # The two houses: 56 to the west, 58 to the east, brick to the parapet, then the mansard with its dormers.
    for a0, a1 in ((0.0, 7.8), (7.8, 15.6)):
        p.append(part(s.box(a0, a1, 0, 10.8), 0, 14.2))
        p.append(part(s.box(a0 + 0.2, a1 - 0.2, 0.6, 10.2), 14.2, 17.0, 2.8, 'mansard'))
        # three dormers each on the street slope
        for i in range(3):
            c = a0 + 1.4 + i * 2.5
            p.append(part(s.box(c - 0.6, c + 0.6, 0.9, 2.2), 14.2, 16.1, 0.4, 'gabled'))
    # The chimney stacks on the party walls, and the tall brick party wall at the western end.
    p.append(part(s.box(7.2, 8.4, 4.4, 6.0), 16.5, 18.5))
    p.append(part(s.box(0.0, 0.9, 1.0, 9.8), 14.2, 17.6))
    p.append(part(s.box(14.8, 15.6, 4.6, 6.2), 16.5, 18.3))
    # The shopfronts across the ground floor, standing a little proud of the brick.
    p.append(part(s.box(0.4, 15.2, -0.5, 0.0), 0, 4.0))
    # Behind: the 2009 galleries, low, with the courtyard gallery's raised rooflight; the closet wing to the east.
    p.append(part(s.ring([(0.2, 9.0), (0.2, 10.8), (5.4, 10.8), (5.4, 15.0), (0.1, 15.2)]), 0, 4.5))
    p.append(part(s.box(1.2, 4.4, 11.4, 14.4), 4.5, 5.6, 1.1, 'skillion'))
    p.append(part(s.ring([(11.5, 10.8), (15.6, 10.8), (15.6, 11.8), (11.5, 12.0)]), 0, 4.5))
    # The ground, as OpenStreetMap outlines it.
    o = s.ring([(15.6, 0.0), (14.6, 0.0), (9.9, 0.0), (4.9, 0.0), (1.8, 0.0), (0.0, 0.0), (0.2, 9.0), (0.1, 15.2),
                (5.4, 15.0), (5.4, 10.8), (11.5, 10.8), (11.5, 12.0), (15.6, 11.8)])
    # Its mark: the two houses from the lane, the dormered mansard, six windows a floor, the shopfront below.
    mark = ['..#..#..#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#.#..#.#',
            '#..#.#..#.#']
    # The frontage faces north-northwest onto the lane: the camera looks south-southeast at it.
    return {'o': [o], 'p': p, 'v': 169, 'g': mark}
