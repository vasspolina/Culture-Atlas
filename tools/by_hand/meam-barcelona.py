"""MEAM, Museu Europeu d'Art Modern, Barcelona: the Palau Gomis, between Carrer de la Princesa and the lane Carrer de la
Barra de Ferro (made a museum by Garces - De Seta - Bonet, architects, as divisare.com credits).

A town palace of four storeys in two ranges, one on each street, joined across the middle by a tall hall under a
gabled roof, with the entrance court beside it and two small light wells.
Published: the courts, roofs, stairs and heights, from the architects' plans and sections on divisare.com (levels
100.00 street, 117.42 roof; the scale is set by the cadastre's street front). Measured: the walls, from the Spanish
cadastre (parcel 1520804DF3812B, Princesa 16 and Barra de Ferro 3 to 5); the state lidar gives 17.5 to 18.3 m for the
main roofs and 19 to 21 m for the stair heads, which agrees. Seen: Carrer de la Princesa, in the museum's photograph.
Estimated: the narrow west end (its roofs from lidar and aerial only). The building is one with its west end on the
street and in the cadastre, so all of it is drawn, though the museum's rooms fill mainly the east part.
Left out: the pilasters, balconies and glazed bay of the Princesa front, and the terrace's fittings.

`along` runs north-east (bearing 51.1) with the Barra de Ferro front, from its east corner; `out` runs south-east, so
the building lies at negative `out` and Carrer de la Princesa at about -20.
"""


def draw(h):
    s = h.site(51.1, 41.385024, 2.180519)
    part = h.part

    def street(a):      # the Princesa front, slanting
        return -19.6 - (a + 27.0) * 3.9 / 27.5

    p = [
        part(s.ring([(-39.3, -5.6), (0, -5.3), (0, 0), (-43.1, 0), (-43.2, -5.6)]), 0, 17.6),      # range on the lane
        part(s.ring([(-43.1, -0.4), (0, -0.4), (0, 0), (-43.1, 0)]), 17.6, 18.7),                  # its parapet
        # The range on Carrer de la Princesa: a roof rising from the street towards the court.
        [[s.ring([(-26.8, street(-26.8)), (0.5, street(0.5)), (0.4, -11.7), (-26.7, -11.7)])], 0, 18.3, 1.1, 'skillion', 321, 0],
        part(s.ring([(-34.8, -18.5), (-26.8, -19.6), (-26.7, -10.4), (-34.1, -10.4)]), 0, 17.7),   # its west bay
        part(s.ring([(-34.8, -18.5), (0.5, street(0.5)), (0.5, street(0.5) + 0.4), (-34.8, -18.1)]), 17.2, 18.5),
        [[s.box(-17.5, -8.6, -14.7, -5.2)], 0, 18.3, 1.2, 'gabled', None, 0],                      # the hall
        part(s.box(-26.7, -22.3, -11.7, -8.3), 0, 21.5),                                           # stair head
        part(s.box(-22.3, -20.3, -11.7, -8.3), 0, 17.6),
        part(s.box(-22.0, -17.0, -8.3, -5.3), 0, 20.2),                                            # room by the terrace
        part(s.box(-3.0, 0.2, -11.7, -5.3), 0, 21.3),                                              # stair in the court
        part(s.ring([(-34.1, -10.4), (-26.7, -10.4), (-26.6, -5.6), (-34.1, -5.6)]), 0, 17.4),
        part(s.ring([(-39.5, -8.6), (-34.1, -9.2), (-34.1, -5.6), (-39.3, -5.6)]), 0, 7.6),        # west light well
        part(s.ring([(-43.4, -8.8), (-39.5, -9.0), (-39.3, -5.6), (-43.2, -5.6)]), 0, 19.0),
        part(s.box(-42.6, -34.2, -5.6, -2.8), 17.6, 19.2),                                         # white roof room
    ]
    outline = [s.ring([(0, 0), (-43.1, 0), (-43.4, -8.8), (-34.1, -9.2), (-34.8, -18.5), (-26.8, -19.6), (0.5, -23.5)])]
    # The Princesa front: tall windows between pilasters over the arches.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..##.##..#',
            '#..##.##..#',
            '#..##.##..#']
    # From Carrer de la Princesa, looking south-east.
    return {'o': outline, 'p': p, 'v': 155, 'g': mark}
