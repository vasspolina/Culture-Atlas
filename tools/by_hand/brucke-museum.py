"""Brücke-Museum, Bussardsteig 9, Berlin-Dahlem.

Werner Düttmann, 1966-67 (opened 15 September 1967), planned with Karl Schmidt-Rottluff and Leopold Reidemeister;
a listed building. A single-storey group of white rendered cubes with flat roofs, its rooms grouped around a small
inner courtyard, four large galleries among them; black brick at the entrance, which faces the end of Bussardsteig
(a dead-end street laid out for it) to the south-east.

Sources: the OpenStreetMap multipolygon (relation 7868401, Geoportal Berlin house outline, with the courtyard as its
inner ring), German Wikipedia and the museum's architecture page (one storey, cubes, courtyard, four galleries,
skylights), and the Commons photograph "Brücke-Museum.jpg" from Bussardsteig (tall white wall on the left, a lower
entrance block, a further tall cube on the right).

Published: one storey, the plan (house outline). Estimated: the heights, about 5.5 m for the four gallery cubes and
3.6 to 4 m for the entrance, the ring of rooms round the courtyard and the offices; which cubes are the galleries is
read from the plan's four large rooms and the street photograph.

Frame: `along` runs 113° (east-south-east, with the long walls of the plan), `out` runs 203° (south-south-west);
origin at the pin, which sits inside the building. Bussardsteig ends at about along +35, out +22.
"""

G_HI = 5.5    # gallery cubes (estimate)
LOW = 4.0     # rooms round the courtyard, offices (estimate)
ENTRY = 3.6   # entrance block (estimate)

OUTLINE = [(-1.6, 22.0), (-1.6, 23.9), (-11.6, 23.8), (-11.6, 16.0), (-6.8, 16.0), (-6.8, 6.4), (-14.0, 6.5),
           (-13.9, 1.3), (-16.3, 1.3), (-16.3, -11.7), (-14.1, -11.7), (-14.0, -19.2), (5.4, -19.2), (5.4, -11.5),
           (13.0, -11.5), (13.0, -6.5), (15.3, -6.4), (15.3, 1.7), (10.3, 1.7), (10.2, 4.5), (4.5, 4.5), (4.5, 7.5),
           (4.6, 10.7), (6.1, 10.7), (6.1, 22.0)]
COURT = [(-8.1, -11.2), (-8.1, -2.1), (0.0, -2.0), (0.0, -11.2)]


def draw(h):
    s = h.site(113.3)
    P = h.part
    parts = [
        # the four gallery cubes
        P(s.box(-14.0, 5.4, -19.2, -11.5), 0, G_HI),                     # north
        P(s.box(-16.3, -8.1, -11.7, 1.3), 0, G_HI),                      # west
        P(s.box(-6.8, 6.1, 10.7, 22.0), 0, G_HI),                        # south, the tall wall seen from the street
        P(s.ring([(5.4, -11.5), (13.0, -11.5), (13.0, -6.5), (15.3, -6.4), (15.3, 1.7), (5.4, 1.7)]), 0, G_HI),  # east
        # lower rooms round the courtyard and to the west
        P(s.box(0.0, 5.4, -11.5, -2.0), 0, LOW),
        P(s.box(-8.1, 5.4, -2.0, 4.5), 0, LOW),
        P(s.box(-14.0, -6.8, 1.3, 6.5), 0, LOW),
        P(s.box(-6.8, 4.5, 4.5, 10.7), 0, LOW),
        # offices at the south-west corner
        P(s.ring([(-11.6, 16.0), (-6.8, 16.0), (-6.8, 22.0), (-1.6, 22.0), (-1.6, 23.9), (-11.6, 23.8)]), 0, LOW),
        # entrance block, towards Bussardsteig
        P(s.box(4.5, 10.3, 1.7, 4.5), 0, ENTRY),
    ]
    return {
        'o': [s.ring(OUTLINE), s.ring(COURT)],
        'p': parts,
        'v': 330,
        'g': [
            '...........',
            '...........',
            '...........',
            '...........',
            '#####......',
            '#####...###',
            '#####...###',
            '#####.#####',
            '###########',
        ],
    }
