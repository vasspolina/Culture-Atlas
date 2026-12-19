"""MoMA PS1, 22-25 Jackson Avenue, Long Island City: the First Ward School (1892-93, Romanesque Revival, red brick and
terra cotta; a wing added 1904-05; the clock and bell tower on the southwest corner taken down in the 1970s; made an
art centre by Shael Shapiro, 1976, and Frederick Fisher, 1997).

From photographs on Wikimedia Commons ("First Ward School jeh.jpg", the 21st Street front from the 46th Avenue corner;
"MoMa PS1 - May 2026.jpg", the same corner from across 46th Avenue; "First Ward School 21 St Van Alst G sta jeh.jpg",
the 46th Avenue front) and an aerial view (Esri World Imagery). The ground plan is OpenStreetMap's (ways 281336907,
281336957, 281336948, from the city's footprints), which fits the aerial view: a range along 21st Street with a flat-topped
pavilion at each end and three tall gables between them, a block on 46th Avenue under a hipped slate roof with two gables
to the street, a flat-roofed block on 46th Road with a copper lantern, and a light court between the two blocks, open
to the east. Published: the plan, and the highest roof, 23.7 m (the city's height, carried by OpenStreetMap), and the low
buildings beside it, 10.3 m and 4.3 m. Estimated from the photographs (four storeys with a raised basement): the eaves
at 17 m, the gables' peaks at 22.5 m, the pavilions at 19.5 and 20.5 m, the 46th Road block at 20 m.
`along` runs north up 21st Street from the corner of 46th Avenue; `out` runs east from the 21st Street front, towards
the courtyard and Jackson Avenue.
"""


def draw(h):
    s = h.site(14.1, 40.7453467, -73.9481269)
    part = h.part
    eave, ridge, peak = 17.0, 23.7, 22.5
    p = []
    # The range on 21st Street, slate-roofed, its ridge along the street.
    p.append(part(s.box(0, 60.2, 0, 11.0), 0, ridge - 0.5, ridge - 0.5 - eave, 'gabled'))
    # The stair that stands out into the light court.
    p.append(part(s.box(30.7, 37.1, 10.9, 14.9), 0, eave))
    # The flat-topped pavilions at the two ends of the street front (the tower once stood on the southern one).
    p.append(part(s.box(0, 9.0, 0, 9.0), 0, 19.5))
    p.append(part(s.box(51.5, 60.2, 0, 8.7), 0, 20.5))
    # Gables to 21st Street: three tall ones and a narrow one between each pair.
    for a0, a1 in ((12.0, 21.0), (26.5, 35.5), (41.0, 50.0)):
        p.append(part(s.box(a0, a1, -0.3, 11.5), 0, peak, peak - eave, 'gabled'))
    for a0, a1 in ((21.8, 25.8), (36.3, 40.3)):
        p.append(part(s.box(a0, a1, -0.3, 6.0), 0, 21.0, 21.0 - eave, 'gabled'))
    # The block on 46th Avenue: a hipped slate roof, its ridge running east, and two gables to the avenue.
    p.append(part(s.box(0.2, 22.8, 9.0, 39.0), 0, ridge, ridge - eave, 'hipped'))
    p.append(part(s.box(4.7, 19.3, 39.0, 42.3), 0, eave))
    for o0, o1 in ((12.0, 21.0), (30.0, 39.0)):
        p.append(part(s.box(-0.3, 11.5, o0, o1), 0, peak, peak - eave, 'gabled'))
    # Its ventilator and chimneys on the ridge.
    p.append(part(s.box(10.3, 13.3, 23.5, 26.5), 18.0, 25.0))
    for o in (13.0, 32.0):
        p.append(part(s.box(11.0, 13.0, o, o + 2.0), 18.0, 24.8))
    # The block on 46th Road, flat-roofed, with a skylight and a copper lantern.
    p.append(part(s.box(42.6, 59.8, 8.7, 42.6), 0, 20.0))
    p.append(part(s.box(46.5, 53.5, 22.0, 30.0), 20.0, 22.6, 2.6, 'pyramidal'))
    p.append(part(s.box(48.5, 54.0, 12.5, 17.0), 20.0, 21.3))
    # The low buildings beside the school, as OpenStreetMap maps them: the one on the corner of 46th Avenue and Jackson
    # Avenue, and the small one at the courtyard's edge.
    annex = s.ring([(19.3, 42.3), (31.2, 42.3), (10.9, 59.0), (8.2, 61.2), (-1.1, 50.9), (-1.1, 42.3)])
    p.append(part(annex, 0, 10.3))
    small = s.box(42.6, 47.9, 42.6, 55.7)
    p.append(part(small, 0, 4.3))
    # The ground the school covers, as OpenStreetMap outlines it.
    school = s.ring([(42.6, 42.6), (42.6, 11.0), (37.1, 11.0), (37.1, 14.9), (30.7, 14.9), (30.7, 10.9), (22.9, 10.9),
                     (22.8, 38.9), (19.3, 39.0), (19.3, 42.3), (4.7, 42.3), (4.7, 39.0), (0.2, 39.0), (0.2, 7.7),
                     (0.0, 7.7), (0.0, 0.0), (60.2, 0.0), (60.2, 8.7), (59.8, 8.7), (59.8, 42.5)])
    # Its mark: the 21st Street front, a flat pavilion at each end and the gables between.
    mark = ['...#...#...',
            '#.###.###.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the corner of 21st Street and 46th Avenue, as in the photographs: the camera looks northeast.
    return {'o': [school, annex, small], 'p': p, 'v': 50, 'g': mark}
