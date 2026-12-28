"""Museum JAN, Dorpsstraat 50, Amstelveen (until 2020 the Museum Jan van der Togt).

A low museum of grey brick with dark bands by Hoogeveen architects, opened in 1991 (museumjan.nl, "About"), built around
the museum house next door (no. 44), which visitors can enter, and joined in 2010-11 to the old
house at no. 40-42. On the street the front has a taller block with a sloping roof, a curved wall and a cone behind it;
the exhibition halls lie behind, one storey high, with flat roofs and long rooflights.

Measured: outlines from BAG (buildings 0362100001109777, 0362100001109792 and 0362100001072015), heights from the 3DBAG
roof faces (2023) checked against the 0.5 m AHN surface model: taller block 10.3 m falling to 9.4 m, front rooms 7.0 m,
cone about 10 m, halls 5.5 m, the two old houses 6.4 and 7.8 m at the ridge. Ground at NAP -0.7 m.
Estimated: the cone as a full round one (its foot joins the taller block), and its radius.
Seen: a photograph of the west half of the street front (whichmuseum.co.uk, 2010) and the PDOK aerial. The east half of
the front, the old houses and the back have been seen from the air only.
Not drawn: Dorpsstraat 54, an office in the south half of the same corner building (BAG 0362100001109780).

Frame: h.site(107.5, 52.30215, 4.84695): `along` runs east-south-east along the street front, `out` runs away from the
street to the south. The front wall is at out -18 to -19. The museum's record pin lay on no. 54, so the place is fixed here.
"""

LAT, LON, B = 52.30215, 4.84695, 107.5
CURVE = [(-23.8, -11.3), (-19.6, -11.2), (-16.4, -10.1), (-15.0, -10.0), (-11.3, -10.5)]
OUTLINE = [(-33.9, -19.4), (-18.0, -18.9), (-16.3, -18.2), (-13.0, -17.7), (-10.9, -18.6), (3.2, -17.9), (21.3, -17.0), (20.7, -5.8),
           (23.0, -5.7), (23.2, -9.3), (33.1, -9.2), (33.2, -7.3), (36.9, -7.5), (36.9, -5.4), (36.6, -5.4), (36.3, 0.9), (22.9, 0.3),
           (22.8, 4.3), (13.5, 3.9), (13.0, 16.8), (-13.6, 15.5), (-13.6, 14.4), (-15.1, 14.3), (-15.0, 10.9), (-18.4, 10.8),
           (-18.3, 1.1), (-11.9, 1.3), (-11.3, -10.5), (-15.0, -10.0), (-16.4, -10.1), (-19.6, -11.2), (-22.7, -11.4),
           (-23.8, -10.7), (-33.3, -10.8), (-33.6, -15.0)]


def draw(h):
    s = h.site(B, LAT, LON)

    def P(ring, base, top, roof=0, shape='', fall=None):
        return [[s.ring(ring)], base, top, roof, shape, None if fall is None else round((B + fall) % 360), 0]

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    return {
        'o': [s.ring(OUTLINE)],
        'p': [
            # street front, west to east
            P([(-33.9, -19.4), (-28.4, -19.2), (-30.0, -10.8), (-33.3, -10.8), (-33.6, -15.0)], 0, 7.0),
            P([(-28.4, -19.2), (-22.2, -19.0), (-23.8, -10.7), (-30.0, -10.8)], 0, 10.3, 0.9, 'skillion', 90),
            P([(-22.2, -19.0), (-18.0, -18.8), (-16.3, -18.2), (-13.0, -17.7), (-10.9, -17.6)] + CURVE[::-1], 0, 7.0),
            P([(-22.4, -18.0), (-20.2, -16.4), (-19.6, -14.4), (-22.9, -14.6)], 7.0, 9.3),
            [[s.circle(-19.2, -14.6, 2.1)], 7.0, 10.1, 3.1, 'cone', None, 0],
            # wing east of it: terrace-side slope, flat roof, ridge with its rooflight
            P([(-10.9, -18.6), (3.2, -17.9), (3.1, -15.9), (-10.9, -16.5)], 0, 7.0, 3.4, 'skillion', 270),
            P([(-10.9, -16.5), (3.1, -15.9), (2.9, -10.7), (-11.3, -11.4)], 0, 7.0),
            P([(-11.3, -11.4), (2.9, -10.7), (2.8, -9.8), (-11.3, -10.2)], 0, 9.0, 2.0, 'skillion', 270),
            P([(-11.3, -10.2), (2.8, -9.8), (2.7, -7.5), (-11.5, -7.5)], 0, 9.0, 3.6, 'skillion', 90),
            # Dorpsstraat 44, the museum house
            P([(3.2, -17.9), (8.9, -17.7), (8.5, -7.4), (6.3, -7.3), (6.3, -10.5), (2.9, -10.6)], 0, 3.0),
            P([(8.9, -17.7), (14.4, -17.4), (13.9, -5.6), (8.4, -5.6)], 0, 6.4, 3.3, 'gabled', 0),
            P([(8.4, -5.6), (13.9, -5.6), (13.7, -1.9), (8.3, -1.9)], 0, 5.5),
            # Dorpsstraat 40-42
            P([(14.4, -17.4), (21.2, -17.0), (20.6, -4.8), (13.9, -4.9)], 0, 7.8, 4.4, 'gabled', 0),
            # behind: roof terrace, link, halls
            P([(-11.5, -7.5), (2.7, -7.5), (2.5, -2.0), (8.5, -1.9), (8.6, 3.6), (-2.2, 3.0), (-2.4, 5.3), (-10.3, 5.6), (-10.6, 1.4), (-11.9, 1.3)], 0, 3.7),
            P([(8.5, -1.9), (13.8, -2.6), (13.6, 3.8), (8.6, 3.9)], 0, 7.0),
            P([(13.9, -4.9), (22.5, -4.6), (22.4, -2.5), (13.8, -2.6)], 0, 3.6),
            P([(-18.3, 1.1), (-10.6, 1.4), (-10.3, 5.6), (-2.4, 5.3), (-2.2, 3.0), (8.6, 3.6), (13.5, 3.9), (13.0, 16.8), (-13.6, 15.5), (-13.6, 14.4),
               (-15.1, 14.3), (-15.0, 10.9), (-18.4, 10.8)], 0, 5.5),
            P([(13.8, -2.6), (22.4, -2.5), (22.9, -9.3), (33.1, -8.9), (32.8, 0.7), (22.9, 0.3), (22.8, 4.3), (13.5, 3.9)], 0, 5.5),
            P([(33.1, -7.3), (36.9, -7.5), (36.4, 0.9), (32.8, 0.7)], 0, 3.6),
            # rooflights over the halls
            P(box(-10.6, 0.3, 8.6, 13.5), 5.5, 7.2, 1.7, 'gabled', 90),
            P(box(-16.6, -14.0, 3.5, 9.3), 5.5, 6.5, 1.0, 'gabled', 0),
            P(box(6.6, 9.8, 6.4, 11.8), 5.5, 6.4, 0.9, 'round', 0),
            P([(2.4, 14.1), (13.1, 14.5), (13.0, 16.8), (2.2, 16.3)], 5.5, 7.2, 1.7, 'skillion', 270),
        ],
        'v': 198,
        'g': [
            '......####.',
            '......####.',
            '...#..#..#.',
            '..###.#..#.',
            '.#########.',
            '###########',
            '#.#.#.#..##',
            '###########',
            '###########',
            '#.#...#...#',
            '#.#...#...#',
        ],
    }
