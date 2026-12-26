"""Chester Beatty, Dublin Castle: the three-storey Clock Tower Building of about 1820, built as garrison offices round three
sides of a court, and the gallery block added to its south about 1995, joined by the glazed entrance on the castle garden
(dates and the older building's plan from the National Inventory of Architectural Heritage, no. 50910294; the inventory
gives Francis Johnston only as a tentative attribution).

The footprint is OpenStreetMap's. Heights are not published: they were scaled against that footprint from a view of the whole
garden side on Wikimedia Commons (Chester Beatty Library, Dublin Castle - geograph.org.uk - 1839693) and the inventory's
photograph of the north front (eaves 12.4 m, clock tower about 19 m). The gallery's stepped upper walls follow the same
views and the inventory's photograph of its south end. The width of the glazed court and everything on the gallery's roof
are estimates: no aerial view was seen.
`along` runs from the gallery block north to the clock tower (bearing 338.4), `out` towards the garden.
"""


def draw(h):
    s = h.site(338.4, 53.342, -6.267)
    b, part = s.box, h.part
    p = [
        # The old building: two long ranges, the north front with its parapet, and the glass over the court.
        part(b(28.9, 58.8, -12.9, -5.3), 0, 12.4),
        part(b(28.9, 58.8, -28.3, -20.7), 0, 12.4),
        part(b(50.6, 58.8, -20.7, -12.9), 0, 12.4),
        part(b(28.5, 57.4, -13.2, -4.9), 12.4, 15.2, 2.6, 'hipped'),
        part(b(28.5, 57.4, -28.7, -20.4), 12.4, 15.2, 2.6, 'hipped'),
        part(b(50.2, 57.4, -26.0, -7.6), 12.4, 15.2, 2.6, 'hipped'),
        part(b(28.9, 50.6, -20.7, -12.9), 0, 12.6, 2.0, 'gabled'),
        part(b(57.4, 58.9, -28.5, -5.1), 12.4, 13.3),
        part(b(56.6, 59.0, -20.0, -13.6), 13.3, 13.9),
        # The clock tower with its copper cap and vane.
        part(b(54.6, 57.9, -18.5, -15.1), 12.4, 14.2),
        part(b(54.8, 57.7, -18.3, -15.3), 14.2, 17.0),
        part(s.circle(56.25, -16.8, 1.75, 8), 17.0, 18.7, 1.5, 'onion'),
        part(s.circle(56.25, -16.8, 0.15, 6), 18.5, 19.9),
        # The entrance: a glass link with a small glass pyramid, and the porch.
        part(b(23.7, 28.9, -26.9, -7.1), 0, 12.0),
        part(b(23.9, 28.7, -12.6, -7.8), 12.0, 13.7, 1.6, 'pyramidal'),
        part(b(23.0, 29.6, -7.1, -4.0), 0, 3.6),
        # The gallery block: limestone by the door, brick beside it, higher walls stepping up behind.
        part(b(17.3, 23.7, -11.0, -4.9), 0, 13.0),
        part(b(-3.3, 17.3, -9.0, -4.7), 0, 12.4),
        part(b(-4.2, 22.5, -28.0, -24.6), 0, 12.0),
        part(b(-7.0, 23.7, -24.6, -9.0), 0, 14.2),
        part(b(13.0, 23.2, -15.0, -8.4), 13.0, 15.8),
        part(b(-7.6, -2.8, -19.4, -12.4), 0, 15.4),
    ]
    # The chimney stacks standing on the ridges.
    for a, o in ((35.4, -9.1), (45.4, -9.1), (35.4, -24.5), (45.4, -24.5), (54.6, -9.1), (54.6, -24.5)):
        p.append(part(b(a - 0.6, a + 0.6, o - 1.2, o + 1.2), 13.6, 16.8))
    outline = s.ring([(58.8, -5.3), (28.9, -5.3), (28.9, -7.1), (23.7, -7.1), (23.7, -4.9), (-3.3, -4.7), (-3.1, -7.0), (-7.3, -6.9), (-6.9, -24.6),
                      (-4.2, -24.6), (-4.2, -27.2), (17.1, -27.9), (22.5, -28.0), (22.5, -26.9), (28.7, -26.9), (28.8, -28.2), (59.1, -28.3)])
    # The garden side: the gallery block, the glass entrance, the old building and its clock tower.
    mark = ['..........#',
            '......#...#',
            '......#..##',
            '####..#####',
            '####.######',
            '#######.#.#',
            '####.######',
            '#######.#.#',
            '####.######',
            '###########']
    return {'o': [outline], 'p': p, 'v': 248, 'g': mark}
