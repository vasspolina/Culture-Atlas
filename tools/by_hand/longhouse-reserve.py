"""LongHouse, Jack Lenor Larsen's house at LongHouse Reserve, 133 Hands Creek Road, East Hampton (Charles Forberg, built
1986-1992, after the shrine at Ise).

From the view across the lotus pond to the south-east end (Wikimedia Commons, "Longhouse-ehampton1.jpg", November 2012):
a tall gabled hall with its gable end to the pond, crossed rafters standing over the ridge, a balcony on the first
floor and an open, posted ground floor under it, and lower flat-roofed wings to either side. Published: 13,000 sq ft on
four levels, a 65-foot glazed strip along the ridge (Dwell). The plan is OpenStreetMap's outline (way 472768011, named
LongHouse Reserve), whose sides run square to a bearing of 302 degrees. Estimated from the photograph: eaves at 8 m,
ridge at 13.5 m, the wings at 7 m and 4 m. Which wing is which behind the gable is read from the outline, not seen.
`along` runs up the hall's axis from the pond end (south-east) to the north-west; `out` runs square to it, to the
north-east; the pond lies off the along = -22.6 end.
"""


def draw(h):
    s = h.site(302, 40.981198, -72.200779)
    part = h.part
    p = []
    # The hall: one long gabled volume, its gable end to the pond; the front bay stands on posts.
    p.append(part(s.box(-22.6, 19.4, -8.2, 4.0), 3.2, 13.5, 5.5, 'gabled'))
    p.append(part(s.box(-17.5, 19.4, -8.2, 4.0), 0, 3.2))
    p.append(part(s.box(-21.0, -17.5, -6.0, 2.0), 0, 3.2))              # the glazed ground room behind the posts
    for o in (-7.8, -2.1, 3.6):
        p.append(part(s.box(-22.6, -22.0, o - 0.3, o + 0.3), 0, 3.2))   # posts
    # The glazed strip along the ridge, and the crossed rafters at each gable.
    p.append(part(s.box(-12.0, 8.0, -2.9, -1.3), 13.0, 13.9))
    for a in (-22.8, 19.2):
        p.append(part(s.box(a, a + 0.4, -3.4, -0.8), 13.0, 15.2))
    # The wider bays at mid-length, and the flat-roofed wings to the north-east.
    p.append(part(s.box(-8.7, 0.5, -10.1, -8.2), 0, 7.0))
    p.append(part(s.box(-8.4, 0.3, 4.0, 7.3), 0, 7.0))
    p.append(part(s.box(0.3, 8.1, 4.0, 4.7), 0, 7.0))
    p.append(part(s.box(10.4, 22.5, 0.8, 7.2), 0, 7.0))
    # The north-west end, wider than the hall, and the low wing that runs south-west from it.
    p.append(part(s.box(19.4, 23.9, -10.6, 0.9), 0, 8.0))
    p.append(part(s.box(13.2, 23.5, -18.3, -10.6), 0, 4.0))
    p.append(part(s.box(14.4 - 2.7, 14.4, -11.3, -8.1), 0, 4.0))
    # A garden wall that runs out to the north-east.
    p.append(part(s.box(-4.8, -2.6, 7.3, 18.5), 0, 2.5))
    ring = [(-22.6, 3.9), (-22.6, -8.2), (-8.7, -8.2), (-8.7, -10.1), (0.5, -10.0), (0.5, -8.1), (8.4, -8.0), (8.3, -4.5),
            (11.7, -4.5), (11.7, -8.1), (14.4, -8.1), (14.4, -11.3), (13.2, -11.3), (13.2, -18.3), (23.5, -18.2),
            (23.5, -10.6), (19.4, -10.6), (19.4, -7.9), (22.3, -7.8), (22.3, -3.7), (23.9, -3.7), (23.9, 0.9),
            (22.5, 0.9), (22.5, 7.2), (10.4, 7.1), (10.4, 0.8), (8.1, 0.8), (8.1, 4.7), (0.3, 4.6), (0.3, 7.3),
            (-2.6, 7.3), (-2.6, 18.5), (-4.8, 18.5), (-4.8, 6.9), (-8.4, 6.9), (-8.4, 4.0)]
    # Its mark: the gable end with the crossed rafters over the ridge, the balcony and the posts under it.
    mark = ['....#.#....',
            '.....#.....',
            '....#.#....',
            '...#...#...',
            '..#.....#..',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#..#..#.#.',
            '.#..#..#.#.']
    # Seen from across the pond, as in the photograph: the camera looks north-west at the gable end.
    return {'o': [s.ring(ring)], 'p': p, 'v': 302, 'g': mark}
