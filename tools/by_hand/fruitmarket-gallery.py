"""Fruitmarket, 45 Market Street, Edinburgh. Contemporary art gallery opened in 1974 in the city's fruit and vegetable
market of the 1930s (dated 1938 on Wikipedia, 1931 by Reiach and Hall), remodelled by Richard Murphy Architects in
the 1990s with a new top-lit roof; extended in 2018-21 by Reiach and Hall Architects (reopened July 2021) into the
neighbouring 1889 market warehouse, later the Electric Circus nightclub, so the gallery now fills one long frontage on
the north side of Market Street, its back standing over the tracks of Waverley Station.

Two buildings in a row along the street: to the west the stone warehouse of 1889, two storeys with a flat roof edged
by an iron railing; to the east, at the corner, the 1930s market, two storeys of stone under a broad low-pitched
glazed roof that oversails its walls. Market Street is a bridge here, and the back of both buildings drops to the
station floor; the model stands everything on the street level.

Sources: the OpenStreetMap outline (way 70826506, "Fruitmarket", 45 Market Street, Q4402028), which covers both the
old gallery and the warehouse; Wikipedia; Reiach and Hall's project page and its photographs (the warehouse front
looking east along Market Street with the old gallery and North Bridge beyond; the corner seen from the east with the
glazed roof; interiors showing the warehouse's steel trusses and brick walls). No heights are published. Estimated
from the photographs: warehouse 9 m to its parapet, old gallery 9.5 m to its stone parapet, its roof rising to about
13 m.

Frame: along runs east-north-east along the Market Street front (bearing 75.4) from the mapped south-west corner of
the warehouse; out runs to the south-south-east, so the building lies at negative out (out = minus the depth from
the street). The warehouse covers along 0 to 28.5, the old gallery 28.5 to 60.6.
"""

BEARING = 75.4
A = [-3.1901373, 55.9511256]   # mapped corner: street front, south-west


def draw(h):
    s = h.site(BEARING, A[1], A[0])
    pts = [(-3.1897236, 55.9512437), (-3.1896843, 55.9512493), (-3.1897145, 55.9513256), (-3.1895384, 55.9513493),
           (-3.1892547, 55.9513876), (-3.1891979, 55.9512628), (-3.1893208, 55.9512423), (-3.1896591, 55.9511859),
           (-3.1896617, 55.9511924), (-3.1897014, 55.9511863), (-3.1896988, 55.9511796), (-3.1901006, 55.9511301),
           (-3.1901373, 55.9511256), (-3.1901994, 55.9512614), (-3.1897534, 55.9513208)]
    outline = [list(p) for p in pts] + [list(pts[0])]

    p = []
    # 1889 warehouse (the 2021 extension): two storeys of stone, flat roof behind a railing.
    p.append(h.part(s.ring([(0.0, 0.0), (28.0, 0.3), (28.3, -6.2), (28.6, -15.0), (0.1, -15.6)]), 0, 9.0))
    # A thin railing band on its roof edge, along the street.
    p.append(h.part(s.box(0.2, 28.0, -0.6, 0.0), 9.0, 10.0))
    # 1930s market (the old gallery): stone walls to the parapet.
    p.append(h.part(s.ring([(28.0, 1.1), (30.5, 1.0), (52.5, 0.3), (60.5, 0.0), (60.6, -14.4), (42.4, -14.7),
                            (31.1, -14.9), (30.8, -6.2), (28.3, -6.2)]), 0, 9.5))
    # Its broad low-pitched glazed roof, ridge along the street, oversailing the walls a little.
    p.append(h.part(s.box(29.0, 60.2, -15.3, 1.4), 9.5, 13.0, 3.5, 'gabled'))
    # A low raised strip along the ridge (the top light).
    p.append(h.part(s.box(32.0, 58.0, -7.9, -6.0), 12.4, 13.4))

    g = [
        "...........",
        "......#####",
        ".....######",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#..##..#..#",
        "#..##..#..#",
    ]
    return {'o': [outline], 'p': p, 'v': 345, 'g': g}
