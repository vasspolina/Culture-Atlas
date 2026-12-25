"""Drents Museum, Brink 1, Assen: the Koetshuis entrance and Erick van Egeraat's underground wing (2009 to 2011).

The museum fills a group of old buildings on the Brink (the Provinciehuis, the Ontvangershuis, the Drostenhuis and the
Abdijkerk), joined underground. Since the 2011 reopening its entrance has been the Koetshuis, the Drostenhuis's coach
house, which Van Egeraat lifted onto a glass plinth so daylight reaches the rooms below. South of it the new wing
(2,400 m2, all below ground) lies under a terraced garden that steps up to the south and ends in a glass wall over a
sunk pond. The record's pin and OpenStreetMap's museum node (Brink 1) sit on the Koetshuis, so that is what is drawn,
with the garden roof of the new wing. The older museum buildings to the north are not drawn.

Sources: OpenStreetMap ways 732180507-9 (the Koetshuis as three hipped parts, 8, 9 and 10 m high) and 272027506 (the
underground wing, BAG 2011); the Esri World Imagery aerial, on which the Koetshuis matches the mapped parts to about
a metre and the garden's terraces, pond and glass wall can be measured; ArchDaily's photographs (the aerial from the
south with the pond, the glass wall and the Koetshuis's dark roof over its black glass base; a ramp on the terraces);
nl.wikipedia (the Koetshuis as entrance); the museum's page (the plinth 65 cm high).
Published: the plinth's 65 cm (rounded up here to 0.8 m), the wing's area. Mapped: the Koetshuis's heights and roof
heights. Estimated from the aerial: the garden's outline and five terraces; from the photographs: the terraces rising
from 0.4 to 2.8 m above the street, highest at the glass wall over the pond.

Frame: h.site(90) at the pin: `along` runs east, `out` runs south, in metres; P(east, north) turns the aerial's
east/north measurements into that frame.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def P(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # The glass plinth under the coach house.
    p.append(part(P([(5.0, 4.7), (-1.2, 4.2), (-0.4, -13.3), (11.4, -12.5), (10.7, 5.1)]), 0, 0.8))
    # The coach house as mapped, standing on the plinth: the tall western half and the lower eastern wing in two.
    p.append(part(P([(5.2, 5.1), (6.0, -5.0), (6.7, -13.2), (-0.1, -13.7), (-0.9, -3.8), (-1.6, 4.6)]), 0.8, 10, 6.5, 'hipped'))
    p.append(part(P([(5.2, 5.1), (9.8, 5.5), (10.3, 5.5), (11.1, -4.6), (6.0, -5.0)]), 0.8, 9, 5.5, 'hipped'))
    p.append(part(P([(6.7, -13.2), (6.0, -5.0), (11.1, -4.6), (11.8, -12.8)]), 0.8, 8, 4.5, 'hipped'))

    # The garden roof over the underground wing, in five terraces stepping up to the south.
    def east(n):     # the garden's eastern edge, along the canal path
        return 52 + (-17 - n) * 15 / 38
    bands = [(-17, -26, 0.4), (-26, -36, 0.9), (-36, -46, 1.5), (-46, -56, 2.1)]
    for n0, n1, top in bands:
        p.append(part(P([(2, n0), (east(n0), n0), (east(n1), n1), (2, n1)]), 0, top))
    # The last terrace ends over the pond in the glass wall; the pond (15 to 38 m east) lies below it.
    p.append(part(P([(2, -56), (east(-56), -56), (50, -66), (2, -66)]), 0, 2.8))

    garden = P([(2, -17), (52, -17), (east(-56), -56), (50, -66), (2, -66)])
    koets = P([(-1.6, 4.6), (5.2, 5.1), (10.3, 5.5), (11.8, -12.8), (-0.1, -13.7)])
    return {
        'o': [koets, garden],
        'p': p,
        'v': 345,
        'g': ['....###....',
              '...#####...',
              '..#######..',
              '.#########.',
              '.#########.',
              '.#########.',
              '...........',
              '.#.#.#.#.#.',
              '###########'],
    }
