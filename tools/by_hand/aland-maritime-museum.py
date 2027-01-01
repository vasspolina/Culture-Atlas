"""Åland Maritime Museum (Ålands sjöfartsmuseum), Hamngatan 2, Mariehamn (Jonas Cedercreutz, opened 1954; the
stone-clad extension to the north and the glass pavilions on the harbour side opened 2012).

From the museum's own panorama of the west (harbour) front, shown in its 2012 Rotary talk (slideshare, "En ny
början"), its "Om museet" picture from the quay looking south, a visitor's view across the lawn from the north, and
Esri's aerial view. The white hall of eleven tall windows stands on a stone terrace above the quay road, under a
glazed band and a flat roof; the tower with its low hipped roof closes its north end; north of that the 2012 wing in
stone with the glazed restaurant before it; three glass pavilions step out of the terrace wall to the road.

Plan: OpenStreetMap's outline (way 345813234, unnamed, at the pin) for the hall, tower and 2012 wing; the terrace,
restaurant and pavilions from the aerial view (zoom 18, so 2 or 3 m either way). Heights are read from the panorama,
scaled by the mapped length of hall and tower (35.7 m): the white wall 9.2 m and the glazed band 2.4 m above the
terrace, the tower's eaves 13.9 m; the terrace about 3.3 m above the quay road (the pavilions' lower storey), which
is the ground here, so seen from Hamngatan behind, where the street lies near terrace level, it stands that much too
tall. The 2012 wing's 10 m and the restaurant's height are estimates from the same picture.
`along` runs south with the harbour front, `out` west towards the quay.
"""


def draw(h):
    s = h.site(174.5)
    part = h.part
    T = 3.3
    p = [
        part(s.box(0, 25.5, -7.8, 7.2), 0, T + 9.2),                    # the hall
        part(s.box(0.4, 25.1, -7.4, 6.8), T + 9.2, T + 11.3),           # its glazed band
        part(s.box(-0.2, 26.0, -8.3, 7.9), T + 11.3, T + 11.6),         # and roof
        part(s.box(-10.2, 0.1, -11.2, 7.2), 0, 18.0, 0.8, 'hipped'),    # the tower
        part(s.box(-20, -10.2, -9.7, 5.2), 0, 10),                      # 2012 wing
        part(s.box(-36, -20, -10, 5), 0, 10),
        part(s.box(-32.5, -13, 5, 12), 0, 10),
        part(s.box(-34, 26, 5.2, 16), 0, T),                            # the terrace
        part(s.box(-34, -16, 16, 19), 0, T),
        part(s.box(-34, -16, 12, 19), T, T + 3.3),                      # the restaurant on it, before the wing
        part(s.box(-34.4, -15.6, 12, 19.6), T + 3.3, T + 3.6),
        part(s.box(-11.4, -5.8, 16, 23), 0, 5.0),                       # the three glass pavilions
        part(s.box(1.4, 6.4, 16, 23), 0, 5.9),
        part(s.box(10.3, 17.3, 16, 23), 0, 5.9),
    ]
    o = s.ring([(-36, -10), (-20, -10), (-20, -12.8), (-14.6, -12.8), (-14.6, -9.7), (-10.2, -9.7), (-10.2, -11.2),
                (0.1, -11.2), (0.1, -7.8), (25.5, -7.8), (25.5, 7.2), (26, 7.2), (26, 16), (17.3, 16), (17.3, 23),
                (10.3, 23), (10.3, 16), (6.4, 16), (6.4, 23), (1.4, 23), (1.4, 16), (-5.8, 16), (-5.8, 23),
                (-11.4, 23), (-11.4, 16), (-16, 16), (-16, 19), (-34, 19), (-34, 5), (-36, 5)])
    mark = ['...##......',
            '...##......',
            '...########',
            '...#.#.#.##',
            '####.#.#.##',
            '####.#.#.##',
            '###########',
            '##.###.##.#',
            '##.###.##.#']
    return {'o': [o], 'p': p, 'v': 85, 'g': mark}
