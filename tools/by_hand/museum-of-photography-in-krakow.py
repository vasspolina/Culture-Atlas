"""Museum of Photography in Krakow (MuFo), ul. Rakowicka 22A: the former armoury of the Austrian barracks, rebuilt and
extended for the museum in 2019 to 2021 (concept Marek Pabich, Lachman Pabich Architekci; design Kontrapunkt).

A long, low brick armoury with a slightly wider and deeper middle, under tiled hipped roofs that the rebuilding lifted on a
strip of glazing set back above the brick cornice. From its middle a glass passage runs towards the street and ends in a
wider glass entrance hall. At the south-west end stands a slatted dark enclosure for the building's plant.

Sources: OpenStreetMap ways 1230690077 (walls), 131342422 and 341533955 (the enclosure): they agree with the lidar to
about half a metre; the Polish state surface model (0.5 m lidar, geoportal.gov.pl) for the heights; the Esri aerial for
the roofs; photographs of the street front, both garden sides and the back (bankfoto.info, krakow.pl, the press).

Measured, above the garden round the building (213.35 m above sea; the street is about 1 m lower): eaves 7.4 m, ridges
11.6; the top of the glass walls 6.4; the enclosure 6.1. Estimated from photographs: the brick walls' top at 6.1 m
and how far the glazed strip stands back (half a metre). Left out: the skylights in the roofs and in the lawn, the plant on
the glass hall's roof, the few steps at the entrance.

`along` runs north-north-east (bearing 24.9), the length of the armoury; `out` runs east-south-east to ul. Rakowicka.
"""

BRICK = 6.1     # top of the brick walls
EAVES = 7.4     # the lifted roofs' eaves
RIDGE = 11.6    # both ridges meet at one height
GLASS = 6.4     # top of the glass walls


def draw(h):
    s = h.site(24.9, 50.070474, 19.953623)
    part = h.part
    p = [
        # The armoury: brick walls, the strip of glazing, the roof.
        part(s.box(-33.8, 36.5, -30.6, -12.8), 0, BRICK),
        part(s.box(-33.3, 36.0, -30.1, -13.3), BRICK, EAVES),
        part(s.box(-34.2, 37.0, -31.1, -12.4), EAVES, RIDGE, RIDGE - EAVES, 'hipped'),
        # Its middle, which stands forward on both sides, with a cross roof.
        part(s.box(-7.6, 10.5, -32.0, -11.4), 0, BRICK),
        part(s.box(-7.1, 10.0, -31.5, -11.9), BRICK, EAVES),
        part(s.box(-8.0, 10.9, -32.5, -11.0), EAVES, RIDGE, RIDGE - EAVES, 'hipped'),
        # The glass passage and the entrance hall.
        part(s.box(-3.5, 6.2, -11.4, 5.8), 0, GLASS),
        part(s.box(-6.1, 8.7, 5.8, 21.4), 0, GLASS),
        # The plant enclosure at the south-west end.
        part(s.ring([(-41.7, -31.0), (-35.7, -31.0), (-35.7, -28.6), (-33.8, -28.6), (-33.8, -15.1), (-35.7, -15.1),
                     (-35.7, -12.6), (-41.7, -12.6)]), 0, 6.1),
    ]
    o = s.ring([(-33.8, -30.6), (-7.6, -30.6), (-7.6, -32.0), (10.5, -32.0), (10.5, -30.6), (36.5, -30.6),
                (36.5, -12.8), (10.5, -12.8), (10.5, -11.4), (6.2, -11.4), (6.2, 5.8), (8.7, 5.8), (8.7, 21.4),
                (-6.1, 21.4), (-6.1, 5.8), (-3.5, 5.8), (-3.5, -11.4), (-7.6, -11.4), (-7.6, -12.8), (-33.8, -12.8),
                (-33.8, -15.1), (-35.7, -15.1), (-35.7, -12.6), (-41.7, -12.6), (-41.7, -31.0), (-35.7, -31.0),
                (-35.7, -28.6), (-33.8, -28.6)])
    g = ['...#######.',
         '.##########',
         '###########',
         '...........',
         '##.#####.##',
         '##.#.#.#.##',
         '##.#.#.#.##',
         '##.#####.##',
         '...#.#.#...',
         '...#.#.#...',
         '...#####...']
    return {'o': [o], 'p': p, 'v': 270, 'g': g}
