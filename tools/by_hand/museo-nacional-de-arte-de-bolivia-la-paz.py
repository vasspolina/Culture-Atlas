"""Museo Nacional de Arte, La Paz: the Palacio Diez de Medina (also called the palace of the Condes de Arana), built
in 1775 for Francisco Tadeo Diez de Medina, at the corner of Calle Socabaya and Calle Comercio, across Socabaya from
the cathedral on Plaza Murillo.

Sources: OpenStreetMap relation 9596750 (named Museo Nacional de Arte, wikidata Q10333587), whose outline and inner
court are used as they are; the Spanish Wikipedia article (three levels, the main court with stone arcades on all
three, the carved baroque portal on Calle Socabaya, a stone loggia at the corner); the Commons photographs
"Museo_Nacional_de_Arte_Bolivia.jpg" (the red Socabaya front: a stone plinth, two tall storeys, a tiled roof on
deep eaves that lifts into a curved hood over the portal, an arcaded loggia at the upper floor towards Comercio) and
"Museo_Nacional_de_Arte3.jpg" (the court's arcades). No dimensions are published: the eaves at 12 m, the 3 m roof,
the hood over the portal and the loggia's depth are estimated from the photographs. The building is about 33 m along
Socabaya and 26.5 m along Comercio (from the mapped outline).

Frame: h.site(35) at the outline's south corner on Calle Socabaya: `along` runs north-east up Socabaya towards
Comercio (the Comercio front is at along = 31 to 33), `out` runs square to it, negative into the block; the Socabaya
front is at out = 0, the back wall at out = -26.
"""

LAT, LON = -16.496078, -68.1344113


def draw(h):
    s = h.site(35, LAT, LON)
    part = h.part
    eave, top = 12.0, 15.0
    p = []
    # The four wings round the court (court: along 9.5 to 20.7, out -10.8 to -17), each under a hipped tiled roof.
    # The Socabaya wing: the ground storey full length; the upper storey set back for the loggia near Comercio.
    p.append(part(s.box(0, 33.2, -10.8, 0), 0, 6.5))
    p.append(part(s.box(0, 24.5, -10.8, 0), 6.5, top, top - eave, 'hipped'))
    p.append(part(s.box(24.5, 33.2, -10.8, -2.4), 6.5, top, top - eave, 'hipped'))
    p.append(part(s.box(24.5, 33.2, -2.4, -0.2), 11.0, 12.0))           # the loggia's eave beam over its arches
    for a in (25.0, 27.8, 30.6, 32.9):                                    # its piers
        p.append(part(s.box(a - 0.3, a + 0.3, -0.6, 0), 6.5, 11.0))
    # The Comercio wing, north of the court.
    p.append(part(s.ring([(20.7, -10.8), (33.2, -10.8), (31.2, -26.5), (20.7, -26.9)]), 0, top, top - eave, 'hipped'))
    # The south wing, against the neighbour, with the small step the outline makes at its back corner.
    p.append(part(s.ring([(0, -10.8), (9.5, -10.8), (9.5, -25.7), (-0.3, -25.2), (0, -19.7), (-1.8, -19.5), (0, -17)]), 0, top, top - eave, 'hipped'))
    # The back wing, west of the court.
    p.append(part(s.box(9.5, 20.7, -26.4, -17.0), 0, top, top - eave, 'hipped'))
    # The curved hood the eaves make over the portal, and the portal's stone frame standing proud of the wall.
    p.append(part(s.box(9.8, 15.2, -1.6, 0.6), 11.0, 14.6, 2.2, 'round'))
    p.append(part(s.box(10.6, 14.4, 0, 0.5), 0, 11.0))
    # The stone plinth the red walls stand on, where the street falls towards Comercio.
    p.append(part(s.box(14.4, 33.2, 0, 0.3), 0, 1.6))
    o = s.ring([(31.2, -26.5), (26.7, -26.7), (17.0, -26.2), (4.7, -25.8), (-0.3, -25.2), (0.0, -19.7), (-1.8, -19.5),
                (0.0, 0.0), (33.2, 0.0)])
    # Its mark: the Socabaya front, the roof lifting into the hood over the tall portal, the loggia's arches at right.
    mark = ['....###....',
            '..##...##..',
            '###########',
            '#...#.#.#.#',
            '#...###...#',
            '#...#.#...#',
            '#...###...#',
            '#...#.#...#',
            '###.#.#.###',
            '###########']
    # Seen from Calle Socabaya: the front faces east-south-east, so the camera looks west-north-west.
    return {'o': [o], 'p': p, 'v': 305, 'g': mark}
