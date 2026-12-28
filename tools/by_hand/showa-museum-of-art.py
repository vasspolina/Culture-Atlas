"""Showa Museum of Art, Nagoya: a two-storey red-brick museum and, across its garden, the old house Nanzan Juso.

Opened 1978. The house, moved here in 1935, was a villa of a chief retainer of the Owari domain and has a tea room set
into it at a slant (Nagoya City's heritage pages and the museum's entries). Outlines and heights are OpenStreetMap's, taken from
the city's 3D model (Project PLATEAU): the museum 9.4 m, the back wing 7.4 m, the passage 3 m, the house 11 m to its
ridge. Photographs show the museum's north front with its porch, and the house from outside its gate. Estimated: the
porch (4.2 m), the back room, the house's lower and upper eaves and the exact place of its upper floor (from the
satellite picture). The back wing was seen only from above. The arched windows, the gates, the garden and its other
small tea houses are left out.
`along` runs east (91.9 degrees); `out` runs south, away from the front.
"""


def draw(h):
    s = h.site(91.9, 35.140308, 136.948389)
    main = [(-12.2, -5.9), (16.3, -7.7), (17.1, 3.5), (-3.5, 4.9), (-3.2, 10.2), (-7.1, 10.4), (-11.1, 10.5)]
    back = [(-16.9, 10.9), (-11.1, 10.5), (-7.1, 10.4), (-6.7, 16), (-16.5, 16.6)]
    wing = [(-11.4, 19.8), (-2.8, 19.3), (-1.7, 40.1), (-10.1, 40.5)]
    porch = [(-3.2, -10.3), (0.5, -10.4), (0.7, -6.7), (-3, -6.5)]
    path = [(-4.3, 19.2), (-4.5, 14.8), (5.8, 12.8), (5.6, 9.4), (2.9, 9.5), (2.8, 8), (-2.6, 8.3), (-2.8, 5.5), (3.1, 5.1), (9.5, 5.4), (9.7, 9.2), (7.5, 9.3), (7.8, 15.7), (-2.4, 16.2), (-2.3, 19.1)]
    house = [(58.4, -5.5), (55.4, -6.3), (55.8, -7.7), (41.5, -11.4), (40.9, -9), (36.6, -7.5), (39.6, -3.7), (37.9, 0.9), (39.4, 1.4),
             (40.1, 6.3), (46.4, 5.4), (46.8, 4.1), (49.3, 4.7), (47.7, 10.8), (53.9, 12.4)]
    p = [
        h.part(s.ring(main), 0, 9.4),
        h.part(s.ring(porch), 0, 4.2),
        h.part(s.ring(back), 0, 8.4),
        h.part(s.ring(path), 0, 3),
        h.part(s.ring(wing), 0, 7.4),
        # The house: the ground floor, the south arm's roof, the upper floor under its hipped roof.
        h.part(s.ring(house), 0, 3.8),
        h.part(s.ring([(49.3, 4.7), (55.5, 6.3), (53.9, 12.4), (47.7, 10.8)]), 3.8, 5.8, 2, 'hipped'),
        h.part(s.ring([(42.1, -9.6), (55, -6.3), (53.2, 0.8), (40.3, -2.5)]), 3.8, 6.8),
        h.part(s.ring([(41.3, -10.8), (56.2, -7), (53.9, 2.1), (39, -1.7)]), 6.8, 11, 4.2, 'hipped'),
    ]
    mark = ['###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '######..###',
            '#.#.#.####.',
            '#####.#.##.',
            '#####.#.##.']
    return {'o': [s.ring(q) for q in (main, porch, back, path, wing, house)], 'p': p, 'v': 175, 'g': mark}
