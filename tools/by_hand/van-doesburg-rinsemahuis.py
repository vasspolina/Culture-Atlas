"""Van Doesburg-Rinsemahuis, Torenstraat 3, Drachten: one house of the Papegaaienbuurt terrace (Torenstraat 3-21),
middle-class houses by the municipal architect Cees Rienks de Boer, 1921-22, with Theo van Doesburg's colour scheme;
restored by Museum Dr8888 and open as a museum house since 2018.

The museum uses this one house only, so only this house is drawn, not the terrace. Its footprint is OpenStreetMap
way 291555712 (BAG, building=house, start_date 1921), which holds the Torenstraat 3 address point; the pin lies on it.
Sources: the photographs in Herenhuis, July/August 2022 (Iconic Houses reprint): the front of No. 3 (two storeys of
brick, the cubic bay window on the ground floor, the door to its left) and the terrace along Torenstraat (a long
tiled pitched roof with its ridge running with the street, chimneys at the party walls); the article says Oud and
Van Doesburg's comments added the cubic bays.

Published: two storeys, built 1921-22. From the BAG outline: frontage 6.2 m, main block 8.9 m deep, the bay 2.7 m
wide and 0.8 m deep, a one-storey back extension to 15.2 m from the street front. Estimated from the photographs:
eaves at about 6 m, ridge at about 11 m (a steep roof over the full depth), the bay about 3.2 m high, the chimney to
about 12.3 m, the back extension about 3 m.
`along` runs down Torenstraat (south, 174.5 degrees) from the north front corner of the house; `out` runs back from
the street front into the block (west).
"""


def draw(h):
    s = h.site(174.5, 53.107916, 6.1005353)   # the north front corner of No. 3
    part = h.part
    p = []
    # The two-storey house, its tiled roof with the ridge running with the street (across the long side).
    p.append(part(s.box(0, 6.25, 0, 8.9), 0, 6.0))
    roof = part(s.box(0, 6.25, 0, 8.9), 6.0, 11.0, 5.0, 'gabled')
    roof[6] = 1
    p.append(roof)
    # The chimney at the south party wall, at the ridge.
    p.append(part(s.box(5.5, 6.25, 4.0, 4.9), 9.0, 12.3))
    # The cubic bay window on the ground floor of the street front.
    p.append(part(s.box(0.78, 3.52, -0.8, 0.05), 0, 3.2))
    # The one-storey back extension.
    p.append(part(s.ring([(5.02, 8.85), (6.3, 8.85), (6.39, 15.21), (3.3, 15.22), (3.29, 11.51), (3.63, 11.51),
                          (3.63, 10.37), (5.03, 10.36)]), 0, 3.0))
    o = s.ring([(0, 0), (0.78, 0), (0.78, -0.8), (3.52, -0.8), (3.52, 0), (6.21, -0.01), (6.39, 15.21), (3.3, 15.22),
                (3.29, 11.51), (3.63, 11.51), (3.63, 10.37), (5.03, 10.36), (5.02, 8.97), (0.12, 8.89)])
    # The street front: the pitched roof and chimney, two upper windows, the door and the cubic bay below.
    mark = ['........#..',
            '....#####..',
            '..#######..',
            '.#########.',
            '###########',
            '#.........#',
            '#.##...##.#',
            '#.##...##.#',
            '#...#####.#',
            '#.#.#...#.#',
            '###########']
    # Seen from Torenstraat: the camera looks west at the street front.
    return {'o': [o], 'p': p, 'v': round((174.5 + 90) % 360), 'g': mark}
