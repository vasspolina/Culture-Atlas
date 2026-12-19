"""Teatro Español, Calle del Príncipe 25, Madrid, on the east side of the Plaza de Santa Ana (the Corral del Príncipe of
1583; theatre by Juan Bautista Sacchetti with Ventura Rodríguez from 1735; rebuilt in its present form by Román Guerrero,
1887 to 1895; reformed by Pablo Aranda, Luis Bellido and Enrique Colás, 1925 to 1929; restored after the fire of 1975).

No mapped file and no assets file: the outline is OpenStreetMap way 129446609 (building=civic, Calle del Príncipe 25,
with the node "Teatro Español", Q3891573, inside it), read from the OSM API. It fills the block between Calle del
Príncipe (west, the front on the plaza), Calle de Manuel Fernández y González (north) and Calle de Echegaray (east),
except a house at the north-east corner and the tall house at Príncipe 27 to the south. From photographs on Wikimedia
Commons of the plaza front ("Teatro Español (Madrid) 01", "095 Teatro Español ... des de la pl. Santa Ana", "Madrid -
Teatro Español", panoramio views) and the IGN PNOA orthophoto of the block. The front is ten bays, 46 m long: the
southern five under giant Corinthian pilasters, the frieze with the dramatists' names and a pediment over the middle
three, carrying the flagpole; the northern five plainer and a little lower (the door to the Sala Margarita Xirgu).
Behind the pedimented half the orthophoto shows the auditorium under a hipped tiled roof and, east of it, the stage
house with a smoke vent on its roof; a court of service roofs and a top-lit hall behind the northern half; a flat
plant roof on the east annex towards Echegaray. No heights are published; all are estimates from the photographs and
the bays (about 4.6 m each): cornice 17 m on the south half and 16 m on the north, pediment apex 20 m, auditorium ridge
22 m, stage house 23.5 m (it does not show over the front from the plaza), the north range 15.5 m, the court 13 m.
`along` runs north-north-west along Calle del Príncipe from the south-west corner of the front; `out` runs
east-north-east into the block, the front at out = 0, the back on Calle de Echegaray at out = 50.
"""


def draw(h):
    s = h.site(354.2, 40.4147028, -3.7001642)
    part = h.part
    p = []
    north = lambda o: 45.6 - 0.061 * o      # the north side, on Manuel Fernández y González, runs a little askew
    # The front range on the plaza: the pedimented southern half and the lower northern half, under slate roofs.
    p.append(part(s.box(0.0, 25.0, 0.0, 7.5), 0, 19.5, 2.5, 'hipped'))
    p.append(part(s.ring([(25.0, 0.0), (north(0), 0.0), (north(7.5), 7.5), (25.0, 7.5)]), 0, 18.0, 2.0, 'hipped'))
    # The pediment over the middle three bays of the southern half, its ridge running back.
    ped = part(s.box(5.8, 18.8, -0.4, 4.0), 17.0, 20.0, 3.0, 'gabled')
    ped[6] = 1
    p.append(ped)
    # The auditorium behind it, under a hipped tiled roof, and the stage house east of it with its smoke vent.
    p.append(part(s.box(1.0, 25.0, 7.5, 24.0), 0, 22.0, 5.0, 'hipped'))
    p.append(part(s.box(1.5, 25.0, 24.0, 37.5), 0, 23.5, 1.5, 'hipped'))
    p.append(part(s.box(12.0, 15.0, 31.0, 34.5), 23.0, 24.8))
    # The range along Manuel Fernández y González, and the court of service roofs between it and the auditorium,
    # with the top-lit hall in it.
    p.append(part(s.ring([(40.5, 7.5), (north(7.5), 7.5), (north(41.0), 41.0), (40.5, 41.0)]), 0, 17.5, 2.0, 'hipped'))
    p.append(part(s.box(25.0, 40.5, 7.5, 37.5), 0, 13.0))
    p.append(part(s.box(31.0, 40.5, 15.5, 27.0), 0, 15.5, 1.5, 'gabled'))
    # The east annex towards Calle de Echegaray, flat with plant on its roof.
    p.append(part(s.ring([(6.2, 36.9), (25.0, 37.5), (27.8, 37.5), (27.8, 50.5), (6.4, 49.2)]), 0, 15.0))
    p.append(part(s.box(12.0, 22.0, 40.0, 47.0), 15.0, 16.8))
    outline = [(43.1, 41.0), (45.6, 0.0), (36.5, 0.0), (0.0, 0.0), (0.4, 9.9), (1.4, 22.0), (1.7, 34.7), (1.8, 36.9),
               (6.2, 36.9), (6.4, 49.2), (27.7, 50.5), (27.8, 41.2)]
    # Its mark: the plaza front, the pediment over the giant pilasters, balconies over the ground floor of doors.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Plaza de Santa Ana, looking east-north-east at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 84, 'g': mark}
