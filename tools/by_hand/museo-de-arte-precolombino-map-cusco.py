"""Museo de Arte Precolombino (MAP), Cusco: the Casa Cabrera, a colonial house of two tall storeys round one court on Plaza Nazarenas.

Plan: OpenStreetMap's outline and court, which agree with the Esri satellite view once its lean is allowed for. The roofs are read
from that view: ridges run round the court, the east wing's ends in a gable on the plaza, the north wing falls in one slope to the
court. Photographs (Flickr) show the plaza front with the taller gabled end at the street corner, its balcony and
the stone doorway, the court with its arches, and the glass room of the restaurant in it. Heights are estimates scaled from a van at the door:
eaves 8 m on the plaza, 9 m on the east wing, its ridge 12 m. The west and north wings have been seen only from the court and
above. The small building at the north-east corner is left out: nothing shows that it is the museum's.
`along` runs with the plaza front (bearing 64), `out` towards the plaza.
"""


def draw(h):
    s = h.site(64)
    p = []

    def add(ring, base, top, roof=0, shape='', face=None):
        p.append([[ring], base, top, roof, shape, face, 0])

    b = s.box
    add(b(-9.5, 6, -29, 4.9), 0, 12.0, 3.0, 'gabled')           # east wing, gable to the plaza
    add(b(-35, -9.5, -10.3, 4.9), 0, 10.6, 2.6, 'gabled')       # the plaza wing
    add(b(-34.3, -23.8, -26.8, -10.3), 0, 10.2, 2.2, 'gabled')  # west wing
    add(b(-34, -6.8, -37.4, -26.8), 0, 10.2, 2.4, 'skillion', 154)
    add(b(-22.4, -15.2, -20.8, -16.6), 0, 3.4)                  # the glass restaurant in the court
    add(b(-13.8, -11.8, -20, -18), 0, 1.2)                # fountain
    add(b(-27, -23, 4.9, 5.25), 0, 4.2)                         # stone doorway
    add(b(-1.6, 1.2, 4.9, 5.7), 4.3, 5.4)                       # balcony
    add(b(-1.8, 1.4, 4.9, 5.4), 7.3, 7.9)
    outline = [s.ring([(-35, 4.9), (6, 4.9), (5.4, -29), (-6.8, -29), (-6.8, -37.4), (-34, -37.4)]),
               b(-23.8, -9.5, -26.8, -10.3)]
    # Its mark: the long wall with its door, the gable at the corner with its balcony.
    mark = ['........#..',
            '.......###.',
            '......#####',
            '###########',
            '#######...#',
            '#######...#',
            '###########',
            '##..#######',
            '##..#######']
    return {'o': outline, 'p': p, 'v': 326, 'g': mark}
