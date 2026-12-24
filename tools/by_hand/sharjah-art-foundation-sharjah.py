"""Sharjah Art Foundation: Al Mureijah Art Spaces, Al Mureijah Square, Heart of Sharjah (Mona El Mousfy with Sharmeen
Azam Inayat, opened with Sharjah Biennial 11 in March 2013; shortlisted for the Aga Khan Award for Architecture 2019).

The foundation works across many venues in the emirate (Bait Al Serkal and the old SAF house on Arts Square, the Flying
Saucer, the Rain Room, Kalba Ice Factory and others). The record stands for its head venue, Al Mureijah Square, where
its information centre, galleries, shop and cafe are (sharjahart.org, "Our venues"). There five new galleries were
built on the plots and foundations of five ruined old houses (AKDN, Archnet), low flat-roofed blocks in the colour and
scale of the old town, with narrow lanes and courtyards kept between them and the roofs joined into terraces.

Where it stands: OpenStreetMap maps the site as "Al Mureijah Art Spaces" (way 1428277278, operator Sharjah Art
Foundation) at about 25.3570, 55.3822, between the Heart of Sharjah heritage area and the Corniche. The record's pin
(25.3463, 55.4209) is about 4 km to the east-south-east of it and on no SAF building.

Sources: the OpenStreetMap footprints inside that site (relation 19548803, the three linked gallery blocks round a
courtyard; way 1107640603, the square gallery with four roof lights; way 463221469, a small L-shaped house), which
match the Esri World Imagery tiles at zoom 19; Wikimedia Commons photographs (Category:Al Mureijah Square: the lane
between the blocks, the walled courtyard seen from above, a gallery interior). Published: the five galleries and the
2013 date (AKDN); no heights are published. Estimated from the photographs (doors and window rows) and the aerial
view: the blocks 6.5 m, the larger galleries 7 to 7.5 m, the raised roof-light boxes and roof monitors 8.5 to 8.7 m,
the small house 4.5 m. A wind tower seen in one photograph is left out: the aerial view does not show where it stands.

`along` runs north-north-west (bearing 347) with the long sides of the blocks; `out` runs east-north-east, towards the
square gallery and the Corniche garden.
"""


def draw(h):
    s = h.site(347, 25.35698, 55.3822)
    part = h.part
    # The three linked gallery blocks (south, middle, north round its courtyard) as OpenStreetMap maps them.
    blocks = [[55.382173, 25.3569997], [55.3822477, 25.356823], [55.3821612, 25.3567891], [55.3821671, 25.356778],
              [55.3822171, 25.3567982], [55.3823282, 25.3564802], [55.3821109, 25.3564099], [55.3820814, 25.3564702],
              [55.3820647, 25.3565114], [55.3820221, 25.3567576], [55.3820915, 25.3567738], [55.3821004, 25.356751],
              [55.3821421, 25.3567679], [55.3821284, 25.3567984], [55.3820953, 25.3567864], [55.3820248, 25.3569927],
              [55.3820098, 25.3569869], [55.3819943, 25.3570287], [55.3821455, 25.3570622], [55.3821628, 25.3570229],
              [55.3821857, 25.3570287], [55.3821635, 25.3570798], [55.3821139, 25.3572581], [55.3821646, 25.3572764],
              [55.3821818, 25.3572357], [55.3821994, 25.357243], [55.38219, 25.3572679], [55.3822964, 25.3573126],
              [55.382287, 25.3573344], [55.3823247, 25.3573478], [55.3823342, 25.3573261], [55.3824006, 25.3573497],
              [55.3825634, 25.3570718], [55.3825072, 25.3570437], [55.3824985, 25.3570552], [55.3823016, 25.357003],
              [55.3822879, 25.3570377], [55.3822678, 25.357032], [55.3822822, 25.3569979], [55.3822082, 25.3569783],
              [55.3821954, 25.3570059], [55.382173, 25.3569997]]
    court = [[55.3822565, 25.3570562], [55.3821891, 25.3572156], [55.3822069, 25.3572222], [55.3822118, 25.3572125],
             [55.3823291, 25.3572563], [55.3823967, 25.3571084], [55.3822565, 25.3570562]]
    square = [[55.3823768, 25.356721], [55.3822977, 25.3568156], [55.3823873, 25.3568701], [55.3823093, 25.3569832],
              [55.3824768, 25.3570255], [55.3826008, 25.3568666], [55.3823768, 25.356721]]
    house = [[55.3819669, 25.3570917], [55.382022, 25.3571053], [55.3820018, 25.3571728], [55.3820912, 25.3571947],
             [55.3820738, 25.3572505], [55.3819055, 25.3572036], [55.3819314, 25.3571181], [55.381957, 25.3571244],
             [55.3819669, 25.3570917]]
    p = []
    # All three blocks at the height of the old houses, the north one round its open courtyard.
    p.append([[blocks, court], 0, 6.5, 0, '', None, 0])
    # The south block, the longest gallery, a little higher, with three roof monitors across its south end.
    p.append(part(s.ring([(-57.1, 0.0), (-59.8, -23.0), (-47.8, -25.0), (-20.1, -23.0), (-20.1, -2.9)]), 6.5, 7.5))
    for a in (-55.5, -52.5, -49.5):
        p.append(part(s.box(a, a + 1.2, -22.5, -1.0), 7.5, 8.5))
    # The middle block's raised roof-light box.
    p.append(part(s.box(-12.0, 5.0, -14.5, -5.0), 6.5, 8.5))
    # The north block's east wing, the larger gallery beyond the courtyard, and its glazed monitor.
    p.append(part(s.ring([(1.4, 22.5), (31.5, 21.0), (34.5, 21.8), (35.6, 28.9), (1.7, 37.9), (0.0, 31.7)]), 6.5, 7.5))
    p.append(part(s.box(3.0, 31.0, 24.5, 26.5), 7.5, 8.7))
    # The square gallery to the east, with its raised box of four roof lights.
    p.append(part(square, 0, 7.0))
    sq = [s.of(c) for c in square[:-1]]
    ca, co = sum(a for a, o in sq) / len(sq), sum(o for a, o in sq) / len(sq)
    p.append(part(s.ring([(ca + (a - ca) * 0.5, co + (o - co) * 0.5) for a, o in sq]), 7.0, 8.5))
    # The small L-shaped house at the north-west corner of the site.
    p.append(part(house, 0, 4.5))
    # Its mark: low flat-roofed blocks with a raised monitor and the arched niches of the lane walls.
    mark = ['...........',
            '...........',
            '...........',
            '.....####..',
            '.....####..',
            '###########',
            '#.........#',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '###########']
    # From the Corniche garden to the south-east, looking north-west across the square gallery to the blocks.
    return {'o': [blocks, square, house], 'p': p, 'v': 300, 'g': mark}
