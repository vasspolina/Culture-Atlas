"""Ethnological Museum, Institute of Ethiopian Studies, Addis Ababa: the former palace of Haile Selassie on the main
campus of Addis Ababa University.

From four photographs of the east front (three on Wikimedia Commons, one on Flickr) and Esri World Imagery for the plan
and the roofs. OpenStreetMap's outline is right for the front and the two wings; it sets the rear hall about 4 m too far
south and west, so the hall is placed from the imagery, and the outline here is corrected to match. No height is published:
those of the front are measured off the photographs against its mapped width, to about a metre (cream middle block 13.6 m,
its crest 14.6 m, wings' cornice 11.6 m). The rear hall and the links behind the front are seen from above only and their
heights are estimates. Points are (north, east) in metres of 9.04672, 38.75764; the front faces east.
"""


def draw(h):
    s = h.site(0, 9.04672, 38.75764)
    p = []

    def box(n0, n1, e0, e1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(n0, n1, e0, e1), z0, z1, roof, shape))

    # The middle block: walls, a cornice, the parapet and its stepped crest.
    box(-10.2, 9.2, 18, 31.3, 0, 12.2)
    box(-10.7, 9.7, 18, 31.8, 12.2, 12.8)
    box(-10.0, 9.0, 18, 31.1, 12.8, 13.6)
    box(-4.7, 3.7, 27, 31.6, 0, 13.8)
    box(-3.7, 2.7, 28.5, 31.4, 13.8, 14.6)
    # The steps, the porch on two piers, and the balcony on it.
    for i in range(4):
        box(-9.6 + 0.4 * i, 8.6 - 0.4 * i, 31.3, 39.5 - 1.1 * i, 0, 0.4 * (i + 1))
    for n in (-3.9, 2.0):
        box(n, n + 0.9, 34.6, 35.5, 1.6, 6.6)
    box(-4.3, 3.3, 31.3, 35.8, 6.6, 7.6)
    box(-3.6, 2.6, 31.6, 35.2, 7.6, 8.9)
    # The wings either side: a cornice line, three hipped roofs side by side behind it.
    box(9.2, 26.5, 10.5, 26.5, 0, 11.6)
    box(17.0, 29.5, 2.0, 10.8, 0, 11.6)
    box(-26.0, -10.2, 9.0, 24.4, 0, 11.6)
    box(-28.5, -10.2, 0, 9.0, 0, 11.6)
    for n0, n1, e0, e1 in ((17.5, 29.2, 2.3, 10.7), (15.6, 26.2, 10.9, 18.4), (10.2, 26.2, 18.6, 26.2),
                           (-28.2, -12.6, 0.3, 8.7), (-25.7, -14.0, 9.1, 16.4), (-25.7, -10.6, 16.6, 24.1)):
        box(n0, n1, e0, e1, 11.6, 14.2, 2.6, 'hipped')
    # The stair bays on the front of the wings, a little proud of them.
    for n in (15.5, -18.8):
        box(n - 1.9, n + 1.9, 24, 27.0 if n > 0 else 25.0, 0, 12.0)
    # The terrace across the south end, two storeys.
    box(-34.0, -26.0, 0.6, 22.6, 0, 7.5)
    # Behind the middle block: the cross roof, the long rear hall, and the flat links beside them.
    box(-8.5, 10.5, 10, 18.3, 0, 14.4, 2.8, 'hipped')
    box(-6.3, 12.6, -28.3, 10, 0, 12.2, 3.2, 'hipped')
    box(9.5, 17.2, 4.0, 10.6, 0, 8.5)
    box(12.6, 16.4, -5.2, 1.4, 0, 6)
    box(-13.4, -6.3, -6, 9, 0, 8.5)
    ring = [(9.4, 26.5), (9.2, 31.5), (-10.4, 31.5), (-10.4, 24.4), (-26, 24.4), (-34, 22.6), (-34, 0.6), (-28.5, 0), (-13.4, 0),
            (-13.4, -6), (-6.3, -6), (-6.3, -28.3), (12.6, -28.3), (12.6, 4), (17, 4), (17, 2), (29.5, 2), (29.5, 10.8), (26.5, 10.8),
            (26.5, 26.5)]
    # The front: the middle block with its crest and porch, a lower wing with tall stair windows on each side.
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '#.#######.#',
            '#.##...##.#',
            '####...####',
            '#.##...##.#',
            '###########',
            '..#######..']
    return {'o': [s.ring(ring)], 'p': p, 'v': 270, 'g': mark}
