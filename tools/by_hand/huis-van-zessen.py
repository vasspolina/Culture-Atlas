"""Huis van Zessen, West Kinderdijk 89, Alblasserdam (Cornelis van Eesteren, 1923, built by his father's firm; colour
scheme by Theo van Doesburg; restored by Bertus Mulder around 1990, now a house museum of the EFL Stichting).

A small brick house of flat-roofed blocks set into the inner slope of the river dike: two storeys show on the dike road
(West Kinderdijk, its south-west side), three on the polder side, where the ground falls to a pond. Each block carries a
thin roof slab that overhangs its walls. The front block, on the road and to the right as seen from it, stands highest;
the narrower recessed entrance strip to its left (porch canopy over the door) and the rear block stand a step lower.

Sources: the OpenStreetMap / BAG footprint (way 281932442, named Huis van Zessen, 54 m2), which the plan follows; the
three Rijksdienst voor het Cultureel Erfgoed photographs on Wikimedia Commons (front from the road, the south-east side
from the road, the south-east side and back from the polder); the house's own site (flat roof). No heights are
published: all are estimated from the photographs (brick courses, doors and storeys), measured from the polder level,
with the road about 2.7 m higher. The rear block's ring is the mapped one, slightly skewed.

`along` runs north-west, with the road and the front; `out` runs north-east, from the road towards the back.
"""


def draw(h):
    s = h.site(318)
    P = h.part
    rear = [(-2.5, 0.3), (3.0, 0.3), (3.7, 4.6), (-1.9, 5.5)]
    grown = [(-2.9, -0.1), (3.4, -0.1), (4.1, 5.0), (-2.3, 5.9)]
    o = s.ring([(-3.1, -4.7), (1.4, -4.8), (1.5, -2.5), (3.1, -2.5), (3.0, 0.3), (3.7, 4.6), (-1.9, 5.5),
                (-2.5, 0.3), (-2.9, 0.3)])
    p = [
        P(s.box(-3.1, 1.4, -4.8, 0.3), 0, 9.0),            # front block on the road, highest
        P(s.box(-3.5, 1.8, -5.2, 0.7), 9.0, 9.3),          # its overhanging roof slab
        P(s.box(1.4, 3.1, -2.5, 0.3), 0, 8.4),             # recessed entrance strip
        P(s.box(1.4, 3.5, -2.9, 0.3), 8.4, 8.7),           # its roof slab
        P(s.ring(rear), 0, 8.4),                           # rear block, three storeys to the polder
        P(s.ring(grown), 8.4, 8.7),                        # its roof slab
        P(s.box(1.4, 3.4, -3.3, -2.5), 5.0, 5.15),         # porch canopy over the front door
        P(s.box(1.5, 2.4, -4.8, -3.3), 0, 3.6),          # low wall beside the entrance steps
        P(s.box(1.0, 1.7, 3.2, 3.9), 8.4, 9.5),            # chimney on the rear block
    ]
    g = [
        '...........',
        '...########',
        '....#....#.',
        '###.#....#.',
        '.#.#######.',
        '.#.#######.',
        '.#.##.#.##.',
        '.#.##.#.##.',
        '.#.#######.',
        '.##########',
        '...........',
    ]
    return {'o': [o], 'p': p, 'v': 48, 'g': g}
