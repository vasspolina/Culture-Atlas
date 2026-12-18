"""Mariinsky Theatre, Theatre Square 1, Saint Petersburg (Alberto Cavos, 1859-60; rebuilt by Victor Schröter, 1883-96,
who gave it the present front; the administrative wing on the south, 1900).

OpenStreetMap maps the theatre (relation 1690283, "Мариинский театр") as one block at 12.8 m with its parts at 3 to 13 m.
Its outline is right and is kept, with the two courtyards; the pin stands on the building, on the low roof between the
stage and the south wing. The massing is read from Wikimedia Commons: the drone view of the front ("Санкт-Петербург,
Мариинский театр, фасад (edited version).jpg", 2022), a view from Theatre Square ("Mariinsky Theatre001.jpg"), an
aerial view south along the Kryukov Canal ("Spb 06-2017 img36 Mariinsky Theatre.jpg") and Esri satellite imagery: the
five-bay front with its two corner pavilions facing the square, the round drum of the auditorium behind it with a low
dome and a lantern, the stage house behind the drum (a gable whose ridge runs along the auditorium's axis), a hipped
block on Dekabristov Street to the north, and the long south wings round a courtyard.
No heights are published. Estimated from the photographs, scaled by the front's width in the outline (34 m between the
pavilions' outer edges): the front's cornice about 18 m, its balustrade 19.5 m, the pavilions' roofs 21.5 m; the drum's
cornice 25 m, the dome 28.5 m, the lantern 31.5 m; the stage house's ridge 31 m; the wings 17 to 20 m to the cornice.
The drum's place and width (15 m radius) are the circle that the curved part in OpenStreetMap fits.
`along` runs north-north-west along the Kryukov Canal (bearing 335) from Soyuza Pechatnikov Street towards Dekabristov
Street; `out` runs east-north-east, from the canal towards Theatre Square, along the auditorium's axis. The front stands
at out = 57 to 59, from along = 8 to 42; the canal side at out = -25.
"""

# OpenStreetMap's outline of the theatre with its two courtyards, [lon, lat].
OUTLINE = [
    [[30.295815, 59.925911], [30.295634, 59.926108], [30.295084, 59.925982], [30.29523, 59.925738], [30.295166, 59.925728],
     [30.295414, 59.925315], [30.295493, 59.925327], [30.295655, 59.925066], [30.295865, 59.924844], [30.295815, 59.924831],
     [30.295888, 59.924752], [30.296256, 59.924837], [30.296237, 59.924858], [30.29627, 59.924865], [30.296303, 59.924873],
     [30.296321, 59.924852], [30.296713, 59.924943], [30.296246, 59.925458], [30.296467, 59.925509], [30.296433, 59.925546],
     [30.296669, 59.9256], [30.296644, 59.925628], [30.296671, 59.925638], [30.296685, 59.925657], [30.296676, 59.92567],
     [30.296734, 59.925683], [30.296695, 59.925727], [30.296666, 59.92572], [30.296497, 59.925906], [30.296526, 59.925912],
     [30.296485, 59.925958], [30.296421, 59.925943], [30.296402, 59.925954], [30.296361, 59.925962], [30.29633, 59.925957],
     [30.296303, 59.925987], [30.296062, 59.925931], [30.296034, 59.925962], [30.295815, 59.925911]],
    [[30.295493, 59.925875], [30.29537, 59.925844], [30.295325, 59.92589], [30.295448, 59.92592], [30.295493, 59.925875]],
    [[30.296254, 59.924928], [30.296127, 59.9249], [30.295915, 59.925142], [30.296067, 59.925175], [30.296279, 59.924933],
     [30.296254, 59.924928]],
]


def draw(h):
    s = h.site(335, 59.92539, 30.29584)
    part = h.part
    p = []
    # North: the block on Dekabristov Street, under a hipped roof (its small courtyard left out).
    p.append(part(s.ring([(49, -14), (78, -10), (77, 23), (49, 23)]), 0, 23.0, 4.0, 'hipped'))
    # The range along the canal beside the stage, flat.
    p.append(part(s.ring([(2, -25), (50, -18), (50, -14), (2, -15)]), 0, 18.0))
    # The stage house: a tall box with a gable whose ridge runs along the auditorium's axis.
    p.append([[s.box(10, 42, -15, 12)], 0, 31.0, 4.5, 'gabled', None, 1])
    # The auditorium's two side blocks, between the stage and the drum.
    p.append(part(s.box(9, 42, 12, 28), 0, 22.0))
    # The drum, its low dome and the lantern on top.
    da, do = 25.5, 27.5
    p.append(part(s.circle(da, do, 15.0), 0, 25.0))
    p.append(part(s.circle(da, do, 14.4), 25.0, 28.5, 3.5, 'dome'))
    p.append(part(s.circle(da, do, 2.4, 16), 28.5, 31.5, 1.2, 'dome'))
    # The foyers round the drum, lower, with the wings at each side of the front.
    p.append(part(s.ring([(-3, 24), (-3, 37), (2, 37), (2, 52), (49, 51), (49, 37), (53, 37), (53, 23)]), 0, 14.0))
    # The front on Theatre Square: five arched bays under a balustrade, and the two corner pavilions with curved roofs.
    p.append(part(s.box(14, 36, 40, 57), 0, 19.5))
    p.append(part(s.box(8, 14, 40, 59), 0, 21.5, 2.0, 'dome'))
    p.append(part(s.box(36, 42, 40, 59), 0, 21.5, 2.0, 'dome'))
    # South of the stage: a low roof with skylights, and the flat range along the square.
    p.append(part(s.box(-27, 10, -15, 10), 0, 11.0))
    p.append(part(s.box(-27, 9, 10, 24), 0, 17.0))
    p.append(part(s.box(-27, 2, -25, -15), 0, 17.0))
    # The south wings round the long courtyard (along -56 to -27, out -9 to 1), to Soyuza Pechatnikov Street.
    p.append(part(s.ring([(-65, -28), (-56, -28), (-56, -24), (-27, -25), (-27, -9), (-66, -9)]), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.box(-66, -27, 1, 23), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.box(-66, -56, -9, 1), 0, 17.0))
    # Its mark on the map: the front as seen from the square, the drum, dome and lantern above the pavilions.
    mark = ['.....#.....',
            '...#####...',
            '..#.#.#.#..',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from Theatre Square, as in the photographs: the camera looks west-south-west at the front.
    return {'o': OUTLINE, 'p': p, 'v': 245, 'g': mark}
