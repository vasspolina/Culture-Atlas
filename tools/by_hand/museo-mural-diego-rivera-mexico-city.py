"""Museo Mural Diego Rivera, Colon and Balderas, Mexico City (Jose Luis Benlliure Galan, begun 1986 round Rivera's mural,
which had been moved here from the Hotel del Prado after the 1985 earthquake).

A closed block on Plaza de la Solidaridad: a tall upper box faced in pinkish stone, with one deep window with a balcony,
set on a ribbed grey concrete ground floor with the door under the window. Behind the entrance block stand the mural
hall and lower galleries along Colon, and a walled garden court on the east side. Photographs seen: the plaza front and
its east side (mexicocity.cdmx.gob.mx), the name wall and railing (Flickr); satellite (Esri World Imagery), from which
the roofs behind are placed.

Plan: OpenStreetMap way 217480502, 47.5 by 41.5 m. Estimated: the front block 11.2 m and its string course 4.7 m, from
the perspective of the photograph, scaled by the 22.4 m front; the mural hall (10.4), the next gallery (8.8) and the
terrace (7.4), from the short shadows between the roofs. Guesses: the low rooms on the east (4.5 to 6 m) and the
garden wall (3.2 m).

`along` runs north (bearing 7.1) along Colon from the south-west corner; `out` runs east along the plaza front. The frame
is the one of the Laboratorio Arte Alameda, which adjoins on the north, moved 47.5 m south.
"""


def draw(h):
    f = h.site(7.1, 19.4364558, -99.1469739)
    lon, lat = f.at(-47.5, 0)
    s = h.site(7.1, lat, lon)
    P = h.part
    i = 0.25                                                         # the ground floor stands a little behind the box
    return {
        'o': [s.ring([(0, 0), (0, 22.4), (8.8, 22.4), (8.9, 41.5), (45.8, 41.7), (50.3, 41.6), (50.4, 12.8), (47.4, 12.8), (47.5, 0)])],
        'p': [
            P(s.box(i, 9, i, 22.4 - i), 0, 4.7),                       # entrance block, ground floor
            # its upper box, open at the balcony window
            P(s.box(1.2, 9, 0, 22.4), 4.7, 11.2),
            P(s.box(0, 1.2, 0, 14.6), 4.7, 11.2),
            P(s.box(0, 1.2, 17.2, 22.4), 4.7, 11.2),
            P(s.box(0, 1.2, 14.6, 17.2), 4.7, 5.1),
            P(s.box(0, 1.2, 14.6, 17.2), 9.0, 11.2),
            P(s.box(0, 0.12, 14.6, 17.2), 5.1, 6.1),                   # the balcony rail
            P(s.box(9, 27.3, 0, 20), 0, 10.4),                         # the mural hall
            P(s.box(27.3, 40, 0, 13), 0, 8.8),                         # the gallery north of it
            P(s.box(40, 47.4, 0, 12.8), 0, 7.4),                       # terrace
            P(s.box(36, 50.4, 12.8, 21), 0, 5.5),
            P(s.box(24, 31, 21, 35), 0, 4.5),                          # room between the courts
            P(s.box(38.5, 50.3, 21, 41.5), 0, 5),                      # east rooms
            P(s.box(39, 48, 22.5, 33.5), 5, 6),                        # their glazed roof
            P(s.box(8.8, 9.2, 22.4, 41.5), 0, 3.2),                    # garden wall
        ],
        'v': 330,
        'g': [
            '###########',
            '######..###',
            '######..###',
            '######..###',
            '###########',
            '...........',
            '#.#.#...#.#',
            '#.#.#...#.#',
        ],
    }
