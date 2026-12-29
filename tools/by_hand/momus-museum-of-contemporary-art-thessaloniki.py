"""MOMus Museum of Contemporary Art (formerly Macedonian Museum of Contemporary Art), in the trade fair grounds, Thessaloniki.

A long white building against the side of Exhibition Hall 13: a glazed storey along the garden, white boxes set back above
it with a glass bay over the entrance, two rooflights set cornerwise, and a round room out in the garden.
Seen: photographs from the garden (greeka.com, two) and from the entrance path (momus.gr), and the building from above
(Esri World Imagery). Measured: the footprint is OpenStreetMap's (way 162198041); the upper boxes are placed from the
aerial, good to about a metre and a half. Estimated: all heights, scaled off the entrance doors: low roof 5.5 m, the
boxes 9.6 to 10.4 m. The round room and the south-west wing were seen only from above; they are drawn at the height of
the low roof. Hall 13 is not the museum and is left out; the plant on the back roof is left out too.
`along` runs south-south-east down the side of Hall 13 from the museum's north tip, `out` runs from the hall to the garden.
"""


def draw(h):
    s = h.site(161.2, 40.627726, 22.954782)
    part = h.part
    LOW = 5.5
    drum = s.circle(67.4, 36.6, 7.8, 28)
    # The glazed storey: the mapped outline, held 2.5 m off the hall, with the wings that reach into the garden.
    low = [(0.4, 2.5), (0.1, 5.6), (1.4, 8.3), (3.1, 10.2), (5.2, 11.6), (7.8, 12.4), (18.6, 12.6), (18.4, 26.3), (40.3, 26.3),
           (40.4, 28.9), (47.6, 28.7), (47.4, 22.1), (64.5, 22.2), (64.3, 31), (71.0, 31), (71.2, 24.2), (75.8, 24.4), (75.8, 29.3),
           (79.3, 29.3), (79.3, 50.6), (89.6, 50.7), (90.8, 30.7), (88.4, 30.7), (88.4, 22.2), (94.6, 20.7), (96.2, 23.4),
           (95.2, 25.5), (108.8, 25.3), (108.7, 11.7), (110.0, 8.8), (109.3, 4.2), (108.4, 2.5)]
    p = [part(s.ring(low), 0, LOW), part(drum, 0, LOW)]
    up = lambda a0, a1, o0, o1, top: p.append(part(s.box(a0, a1, o0, o1), LOW, top))
    # The upper floor along the hall, with its rounded north end.
    p.append(part(s.ring([(0.4, 2.5), (0.1, 5.6), (1.4, 8.3), (3.1, 10.2), (5.2, 11.6), (7.8, 12.4), (22.5, 12.4), (22.5, 2.5)]), LOW, 9.2))
    up(22.5, 94.3, 2.5, 11.8, 9.2)
    for a in (11.5, 15.5):                                   # two glazed monitors near the north end
        up(a, a + 2.2, 7.5, 12.4, 10.6)
    up(22.8, 34.6, 11.8, 21.2, 9.8)                          # white box with the small windows
    up(34.6, 38.4, 11.8, 20.2, 9.5)                          # glass bay over the entrance
    up(38.4, 43.0, 11.8, 20.9, 10.4)                         # white box beside it
    up(50.9, 64.6, 11.8, 21.4, 10.2)                         # white box above the garden front, with a rooflight
    up(77.0, 90.0, 11.8, 30.5, 10.2)                         # south box, with a rooflight
    p.append(part(s.ring([(94.3, 2.5), (94.3, 16.8), (105.5, 16.8), (109.0, 11.4), (109.6, 7.5), (108.4, 2.5)]), LOW, 10.6))
    for a, o in ((57.0, 16.0), (83.4, 23.5)):                # the two rooflights, set cornerwise
        p.append(part(s.ring([(a - 3, o), (a, o - 3), (a + 3, o), (a, o + 3)]), 10.2, 11.8, 1.6, 'pyramidal'))
    outline = low[1:-1] + [(107.3, 0.1), (0.0, 0.0)]
    # The garden front: white boxes and the glass bay above one long glazed storey.
    mark = ['....#...###',
            '###.#...###',
            '###.#.#####',
            '#.#.#.#####',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(outline), drum], 'p': p, 'v': 71, 'g': mark}
