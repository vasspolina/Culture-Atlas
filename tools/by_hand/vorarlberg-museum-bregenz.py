"""vorarlberg museum, Bregenz (Cukrowicz Nachbaur Architekten; the old office building on the lake side kept and raised).

One block with five walls: on the Kornmarktplatz a sheer front over a glazed ground floor, on the lake side the old
building's walls up to their cornice, with the new top storeys flush above. Measured, from Austria's open 1 m laser surface
model (BEV, ALS DSM 2023) counted from the square at 397.7 m: roof 23.0, raised frame of the light court 24.2 to 25. Plan:
OpenStreetMap's outline, corrected to the same model by up to 2 m on the square. From photographs (cn-architekten.at,
afasiaarchzine.com) in proportion to the measured height, so estimates: old cornice 14.6 m, glazed floor 4 m, entrance
canopy 3.1 to 4.4 m and its depth. The four big windows and the pattern of bottle bases on the walls are left out.
`along` runs south-west with the front on the square, `out` north-west toward the lake.
"""


def draw(h):
    s = h.site(231.4, 47.5044, 9.74667)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    wall = [(-27.4, -4.3), (8.9, -7.2), (10.2, 11), (2.6, 38.4), (-4.6, 37.9), (-4.6, 39.0), (-19.2, 38.2), (-19.2, 37.1), (-24.6, 36.7)]
    # Above the glass the front stands sheer; the glass itself is set a little back and turns the corner to the old wall.
    add([(-27.4, -4.3), (-20, -4.9), (-20, -3.9), (-13.6, -4.4), (8.3, -6.2), (9.6, 11), (10.2, 11), (2.6, 38.4), (-4.6, 37.9), (-4.6, 39.0),
         (-19.2, 38.2), (-19.2, 37.1), (-24.6, 36.7)], 0, 4)
    add(wall, 4, 23)
    add([(-20, -4.9), (-13.6, -5.4), (-13.75, -7.2), (-20.15, -6.7)], 3.1, 4.4)      # entrance canopy
    # The old building's cornice round the lake side.
    add([(-24.9, 36.0), (-25.0, 37.3), (-19.8, 37.7), (-19.8, 38.8), (-4.0, 39.7), (-4.0, 38.6), (3.1, 39.0), (10.7, 11.4), (9.6, 11), (2, 37.4)], 14.1, 14.7)
    add([(-19.5, 9.3), (2.2, 8.1), (-2.7, 28.9), (-18.7, 28.4)], 23, 24.8)           # frame of the light court
    mark = ['###########',
            '#.........#',
            '#..##.....#',
            '#..##..##.#',
            '#......##.#',
            '#.........#',
            '#...##....#',
            '###########',
            '#.#.#.#...#',
            '#.#.#.#...#']
    # From the square, looking north-west by north: the sheer front and the side street's wall.
    return {'o': [s.ring(wall)], 'p': p, 'v': 345, 'g': mark}
