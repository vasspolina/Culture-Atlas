"""Tikotin Museum of Japanese Art, Haifa: the closed stone-clad box of the newer wing, held over an open parking level on
HaNassi Avenue, a wide stair to the entrance at its left, and the old one-storey hall behind the trees.

The hall opened in 1960; the wing, by Junzo Yoshimura and Al Mansfeld, in 1995, with an auditorium added upstairs in 2000
(Wikipedia). The fan-ribbed roof in the satellite view is taken to be that auditorium.
Sources: OpenStreetMap way 135405901 (outline, 37 by 24.7 m), the Esri satellite view (the wing's roof and its fan; moved
about 6 m north to fit the outline), photographs of the street front and its south corner (tmja.org.il, Gilad's Origami
page). Measured: the plan of the wing and the fan. Estimated: heights, from the storeys and the entrance steps (parking 2.2 m,
wing 10 m, old hall 5.8 m), and the fan's rise of 0.8 m. The old hall lies under trees in the satellite view: its
place is the rest of the mapped outline, and its shape is a guess.
`along` runs north-west with the avenue from the south corner, `out` runs north-east, away from the avenue.
"""


def draw(h):
    s = h.site(325.2, h.pin[0] - 16.8 / 111320, h.pin[1] - 1.0 / 93560)
    wing = [(0, 0), (19, 0), (19, 12), (23.6, 12), (23.6, 24.7), (0, 24.7)]
    p = [
        h.part(s.ring([(1.5, 3.5), (19, 3.5), (19, 12), (23.6, 12), (23.6, 24.7), (0, 24.7), (0, 9), (1.5, 9)]), 0, 2.2),   # parking level, set back
        h.part(s.ring(wing), 2.2, 10.0),
        h.part(s.box(10.2, 15.6, -0.3, 0), 4.4, 9.2),             # tall louvred window
        h.part(s.ring([(6.3, 24.2), (23.2, 24.2), (17.1, 6.8), (7.2, 6.3), (5.4, 8.9)]), 10.0, 10.8),   # fan roof
        h.part(s.ring([(19, 6.5), (37, 6.5), (37, 24.7), (23.6, 24.7), (23.6, 12), (19, 12)]), 0, 5.8),   # old hall
        h.part(s.box(19, 26, 3.2, 6.5), 5.0, 5.8),                # entrance roof
        h.part(s.box(19, 26, 3.2, 6.5), 0, 2.6),                  # landing
    ]
    for i in range(6):
        p.append(h.part(s.box(20, 25, 3.2 - (i + 1) * 0.8, 3.2 - i * 0.8), 0, round(2.6 * (6 - i) / 7, 2)))
    for a, b in ((-0.0, 0.8), (8.2, 9.0)):
        p.append(h.part(s.box(a, b, 0.3, 3.5), 0, 2.2))           # ends of the open parking front
    o = s.ring([(0, 0), (19, 0), (20, -1.6), (25, -1.6), (26, 3.2), (26, 6.5), (37, 6.5), (37, 24.7), (0, 24.7)])
    return {'o': [o], 'p': p, 'v': 40, 'g': [
        '...########',
        '...########',
        '...#.#.####',
        '...#.#.####',
        '####.#.####',
        '####.#.####',
        '#..########',
        '#..########',
        '###.###...#',
        '###.###...#',
    ]}
