"""Museo Nacional de Antropologia, Mexico City (Pedro Ramirez Vazquez with Jorge Campuzano and Rafael Mijares, 1963-64).

Two storeys of halls round a long patio in Chapultepec park. The patio runs west-north-west from the entrance block on
Paseo de la Reforma to the Mexica hall at its far end; its eastern part is covered by El Paraguas, a roof of 82 by
54 m on one column, and its western part holds the pond. OpenStreetMap maps the halls as one U-shaped ring at two
levels (way 433753690), the entrance block apart (way 433753691) and the umbrella as a roof (relation 17310243);
all three sit on the Esri aerial image, so their outlines are kept here as mapped.

Sources: the umbrella's 82 x 54 m and the 44,000 m2 of covered building are published (Arquitectura no. 77, 1965);
the column is given as 11 m (La Jornada) or 12 m (Mexico Desconocido, Sopitas). The rest is estimated from
photographs on Wikimedia Commons (ProtoplasmaKid's drone views of the entrance and of the umbrella from above and
from the east, the patio looking east under the umbrella, the pond and the Mexica hall's end wall, the entrance
facade from the plaza): the halls 15 m (the Mexica end wall measured against people at its door), the entrance block
13 m, the umbrella's deep fascia standing about 3 m above the hall roofs with its underside falling to the column at
12 m, and the mast that carries the umbrella's cables about 14 m above it.

`along` runs east-south-east with the patio, from the Mexica hall towards the entrance and Reforma; `out` runs
south-south-west, square to it. The frame is centred on the umbrella's column.
"""


ENTRANCE = [[-99.1856735, 19.4266641], [-99.1852665, 19.4266026], [-99.185212, 19.4265944], [-99.1852755, 19.4262205],
            [-99.1852986, 19.4260843], [-99.1853056, 19.4260427], [-99.185313, 19.4259991], [-99.1853143, 19.4259913],
            [-99.1853341, 19.4258748], [-99.1853544, 19.4257556], [-99.1854175, 19.4253833], [-99.1855136, 19.4253979],
            [-99.1858793, 19.4254531], [-99.1858392, 19.425689], [-99.1858329, 19.4257262], [-99.1858132, 19.425842],
            [-99.185783, 19.4260199], [-99.1857593, 19.4261593], [-99.1856735, 19.4266641]]


def draw(h):
    part = h.part
    # Centre of El Paraguas (OpenStreetMap relation 17310243); along with its long side.
    s = h.site(99.26, 19.4259935, -99.186123)
    halls = h.mapped['o'][0]
    p = [
        part(halls, 0, 15.0),            # the ring of halls round the patio, with the Mexica hall at its west end
        part(ENTRANCE, 0, 13.0),         # the entrance block on the plaza: vestibule, temporary halls, library
    ]
    # El Paraguas: the roof slab with its deep fascia, 82 x 54 m, and under it an upturned pyramid of steps down to the
    # column (its underside falls from about 15 m at the edges to 12 m at the column head).
    L, W = 41.0, 27.0
    p.append(part(s.box(-L, L, -W, W), 15.0, 18.0))
    for f, lo, hi in ((0.75, 14.25, 15.0), (0.5, 13.5, 14.25), (0.25, 12.75, 13.5)):
        p.append(part(s.box(-L * f, L * f, -W * f, W * f), lo, hi))
    p.append(part(s.circle(0, 0, 2.2, 24), 0, 12.75))         # the column, carved by Chavez Morado, with its fountain
    p.append(part(s.circle(0, 0, 1.1, 16), 18.0, 32.0))       # the mast above the roof, from which its cables hang
    g = [
        '.....#.....',
        '.....#.....',
        '###########',
        '.#########.',
        '...#####...',
        '.....#.....',
        '.....#.....',
        '.....#.....',
        '.....#.....',
        '....###....',
        '###########',
    ]
    return {'o': [halls, ENTRANCE], 'p': p, 'v': 279, 'g': g}
