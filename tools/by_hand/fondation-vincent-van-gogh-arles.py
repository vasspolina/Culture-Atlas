"""Fondation Vincent van Gogh Arles, 35 ter rue du Docteur-Fanton: the Hotel Leautaud de Donines (a fortified town
house of the 15th century, offices of the Banque de France from 1924), restored and extended as a museum by Fluor
Architecture, opened April 2014; on the roof of the glass entrance pavilion stand Raphael Hefti's 78 dichroic glass
plates (La Maison violette bleue verte jaune orange rouge, 2014).

Sources: Wikidata Q17076145 (coordinates and address); OpenStreetMap, which maps the foundation as an area (way
546307525, building=no) holding the old bank block (way 102113242, building=museum, old_name Banque de France), the
block of the large hall (1179800632), the glass entrance roof (1179800633) and two street houses on the west; an Esri
aerial view of the block (the blue glass roof behind the forecourt, the rows of sheds on the large hall, a light well in
the east block); the Commons photograph "ArlesFondVanGogh-160726.jpg" from the street (Bertrand Lavier's "Vincent"
gate, the glass pavilion behind it with the coloured plates standing on its roof, plain stone walls of three storeys
either side); Architectural Record and e-architect on the project.

Published: the gate is 39 ft (12 m) long; a "four-story stone manor house"; a two-storey steel, wood and glass
addition in the courtyard; 78 plates in 52 sizes, the largest just over 9 ft (2.8 m); the large hall is roofed by 27
wooden sheds, 21 glazed to the north, with a walkable roof deck beside them. Estimated: the old house 16 m (four
storeys), the hall block 12 m with sheds 1.8 m high, the west street houses 12 m, the glass pavilion 8 m, the gate 3 m,
the plates standing 1.2 to 2 m above the pavilion roof. Plan positions are OpenStreetMap's, which fit the aerial view.

`along` runs east, along the rue du Docteur-Fanton; `out` runs south, into the block. The origin is the Wikidata point;
the street front and the gate are at out = -8 to -9.
"""

LAT, LON = 43.678131, 4.625651

AREA = [(-16.2, -8.7), (-3.4, -7.8), (-4.1, 11.8), (-4.1, 12.2), (-0.4, 12.1), (5.9, 12.3), (5.9, 33.1), (-5.4, 33.6),
        (-5.3, 36.5), (-8.1, 36.4), (-21.0, 36.5), (-21.0, 11.9), (-21.0, 6.7), (-21.0, -1.4), (-21.0, -9.1)]
OLD_HOUSE = [(5.9, 12.3), (-0.4, 12.1), (-4.1, 12.2), (-4.1, 11.8), (-6.4, 11.8), (-6.3, 30.8), (-8.1, 30.8),
             (-8.1, 36.4), (-5.3, 36.5), (-5.4, 33.6), (-1.0, 33.4), (0.2, 33.4), (5.8, 33.2), (5.9, 33.1), (5.9, 31.4),
             (5.8, 30.5), (6.1, 22.3)]
HALL = [(-6.4, 11.8), (-21.0, 11.9), (-21.0, 36.5), (-8.1, 36.4), (-8.1, 30.8), (-6.3, 30.8)]
PAVILION = [(-16.3, 11.9), (-16.3, 3.9), (-12.9, 3.9), (-7.7, 3.9), (-3.9, 3.8), (-3.9, 5.9), (-4.1, 11.8)]
WEST_SOUTH = [(-21.0, 11.9), (-21.0, 6.7), (-16.3, 6.7), (-16.3, 11.9)]
WEST_1 = [(-21.0, 6.7), (-16.3, 6.7), (-16.3, 1.0), (-16.6, 1.0), (-21.0, 0.9)]
WEST_2 = [(-21.0, 0.9), (-16.6, 1.0), (-16.6, -1.7), (-17.1, -1.8), (-16.9, -6.0), (-17.8, -5.9), (-17.7, -8.8),
          (-21.0, -9.1)]


def draw(h):
    s = h.site(90, LAT, LON)
    P = h.part
    parts = [
        P(s.ring(OLD_HOUSE), 0, 16),                 # the old house and bank block, four storeys
        P(s.box(1.5, 4.0, 18.0, 25.0), 16, 17.5),     # roof housing over the light well side
        P(s.ring(HALL), 0, 12),                      # the block of the large hall
        P(s.ring(WEST_SOUTH), 0, 12),                # the west range beside the pavilion
        P(s.ring(WEST_1), 0, 12),                    # west street houses, the left wall seen from the gate
        P(s.ring(WEST_2), 0, 12),
        P(s.ring(PAVILION), 0, 8),                   # the two-storey glass entrance pavilion
        P(s.ring([(-16.0, -8.6), (-3.6, -7.8), (-3.6, -7.4), (-16.0, -8.2)]), 0, 3),   # Lavier's "Vincent" gate
    ]
    # the sawtooth: rows of sheds on the hall, deck left round them
    for i in range(5):
        o0 = 15.0 + i * 3.6
        for a0 in (-18.5, -15.0, -11.5):
            parts.append(P(s.box(a0, a0 + 3.0, o0, o0 + 3.0), 12, 13.8, 1.8, 'skillion'))
    # Hefti's coloured plates standing upright on the pavilion roof
    for a, o, ln, top in [(-15.0, 5.0, 2.8, 10.0), (-12.5, 7.0, 2.0, 9.6), (-10.0, 5.5, 2.6, 9.9), (-8.0, 8.5, 1.8, 9.4),
                          (-6.0, 5.2, 2.4, 9.8), (-14.0, 9.5, 2.2, 9.5), (-10.5, 10.2, 1.6, 9.2), (-6.5, 10.0, 2.0, 9.6)]:
        parts.append(P(s.box(a, a + ln, o, o + 0.25), 8, top))
    return {
        'o': [s.ring(AREA)],
        'p': parts,
        'v': 180,
        'g': ['.#.#..#.#..',
              '.#.#..#.#..',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '...........',
              '###########',
              '#.#.##..#.#',
              '#..#.#.##.#',
              '###########'],
    }
