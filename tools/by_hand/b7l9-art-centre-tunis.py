"""B7L9 Art Centre (B7L9 Art Station), Rue Jaber Ibn Hayen, Bhar Lazreg, La Marsa, Tunis (Kamel Lazaar Foundation,
opened March 2019 in an existing two-storey building; architect not recorded).

The centre is a plain two-storey block with a flat roof on Rue Jaber Ibn Hayen, its street front painted in black and
white stripes (The Art Newspaper, 22 March 2019, says local residents helped paint it). The front has a raised end
bay at each corner above a lower middle, an upper floor that oversails the ground floor a little, and a roller door
and a side door at the ground; behind it the building runs back from the street under a flat roof terrace (a rooftop
cafe is listed among its rooms).

Where it stands: the record's pin (36.884, 10.317) is about 3 km east of it, in the middle of La Marsa. The address
(Rue Jaber Ibn Hayen, listed by xhbt.org and Petit Fute) and the Google Maps point on the centre's Exhibo listing
(36.8791777, 10.2829396, 6 m from that street as OpenStreetMap maps it) put it on the north-west side of the street,
where the Esri aerial view shows a bright white flat roof, the only white-painted block on that stretch. OpenStreetMap
maps no building there, so the outline is traced from the aerial view (corners good to a metre or two).

Sources: the Kamel Lazaar Foundation's photograph of the street front (kamellazaarfoundation.org, "thumbnail_2.jpg",
taken straight on); the Esri World Imagery tiles at zoom 19. Published: the floor area, given as 550 to 600 m2 by
most sources (The Art Newspaper says about 1,500 m2). Measured from the aerial view: 18.8 m of street front, 28.4 to
29.2 m deep, the back wall 20.5 m. Estimated from the photograph, with the roller door taken as 3 m high: ground floor 4.1 m,
the middle of the front 8.4 m, the end bays 9.0 m; the end bays 4.5 m wide (from the photograph) and 6 m deep (not
seen from the side; a guess); the ground floor set in 0.7 m at the sides and 0.6 m at the front under the upper floor.

`along` runs south-west along the street front from the east corner; `out` runs north-west, from the street front
into the block.
"""


def draw(h):
    # The east corner of the street front, traced from the aerial view.
    s = h.site(239.45, 36.8792973, 10.2830786)
    part = h.part
    # The four corners of the roof as the aerial view shows it (east, south, west, north).
    corners = [[10.2830786, 36.8792973], [10.2828968, 36.8792115], [10.2827299, 36.8794285], [10.2829236, 36.8795286]]
    ring = corners + [corners[0]]
    p = []
    # The ground floor, set in under the upper floor at the sides and the front.
    p.append(part(s.ring([(0.7, 0.6), (18.1, 0.6), (18.6, 27.8), (-0.4, 28.6)]), 0, 4.1))
    # The ledge at the first floor, across the street front.
    p.append(part(s.box(0, 18.8, 0, 0.9), 3.9, 4.3))
    # The upper floor over the whole plan, its flat roof the terrace.
    p.append(part(ring, 4.1, 8.4))
    # The raised end bays at the two corners of the street front.
    p.append(part(s.box(0, 4.5, 0, 6.0), 8.4, 9.0))
    p.append(part(s.box(14.3, 18.8, 0, 6.0), 8.4, 9.0))
    # Its mark: the striped street front, the two raised end bays, the roller door.
    mark = ['...........',
            '...........',
            '###.....###',
            '#.##.#.#.##',
            '##.#.#.#.#.',
            '#.#.#.#.#.#',
            '###########',
            '.#.#....#.#',
            '#.#.#..#.#.',
            '.#.#....#.#',
            '#.#.#..#.#.']
    # Looking north-west across Rue Jaber Ibn Hayen at the striped front.
    return {'o': [ring], 'p': p, 'v': 329, 'g': mark}
