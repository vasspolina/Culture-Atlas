"""Museo Civico Basilio Cascella, Viale Marconi 45, Pescara: the Cascella family's printing works of 1895 and later house, a low brick
front at the back of an entrance court, a one-storey wing of rooms behind it, a tall sheet-roofed hall at the end, and a narrow store wing.

Plan: the city's accessibility project of January 2024 (TAV04, 1:100, on museocascella.it), which shows every room of the museum. Its length
(41.9 m) and hall (18.7 by 15.9 m) agree with OpenStreetMap's outline (way 697394847) and the Esri aerial; positions follow the map.
The single-storey shop building in the corner to the left of the front is a neighbour and is not drawn.
Read off photographs of the front, scaled by the plan's door opening (1.89 m): cornice 5.5 m, parapet 6.9 and 7.3 in the middle; the front
block to the right 6.3. Main wing 5.5: the cornice's height, and the plan's note that a room is 4.3 m high inside.
Read off the aerial's shadows, set against the neighbours' surveyed heights (region of Abruzzo: 18.7 m casts 6.3 m): hall 11 m at the eaves.
The region gives the whole lot one measured height, 12.7.
Estimated: hall ridge (1 m over the eaves), store wing 8.5 (it stands clear of the hall's shadow, so at least 8). Left out: the boiler
house under the tree beside the store, which no picture shows.

`along` runs from the street to the back (bearing 48.8), `out` to the right, south-east; the pin is 0, 0, in the entrance court.
"""


def draw(h):
    s = h.site(48.8, 42.461567, 14.216634)
    part, box = h.part, s.box
    wing = [(2.9, -6.4), (10.4, -6.4), (10.4, -12.3), (26, -12.3), (26, .3), (7, .3), (7, 1.2), (2.9, 1.2)]
    p = [
        part(s.ring(wing), 0, 5.5),
        part(box(2.9, 3.4, -6.4, 1.2), 5.5, 6.9),                    # parapet of the front
        part(box(2.7, 3.4, -4.3, -.8), 0, 7.3),                      # its raised middle, with the door
        part(box(-.4, 7, 1.2, 4.4), 0, 6.3),                         # front block beside the court
        part(box(26, 44.7, -12.3, 3.5), 0, 11),                      # hall, and the two slopes of its roof
        s.slope(((26, -12.3), (44.7, -12.3)), ((26, -4.4), (44.7, -4.4)), 11, 12),
        s.slope(((26, 3.5), (44.7, 3.5)), ((26, -4.4), (44.7, -4.4)), 11, 12),
        part(box(44.7, 50.6, -25, -10.9), 0, 8.5),                   # store and workshop
    ]
    o = [(2.9, -6.4), (10.4, -6.4), (10.4, -12.3), (44.7, -12.3), (44.7, -25), (50.6, -25), (50.6, -10.9), (44.7, -10.9), (44.7, 3.5), (26, 3.5),
         (26, .3), (7, .3), (7, 4.4), (-.4, 4.4), (-.4, 1.2), (2.9, 1.2)]
    # The brick front with its raised middle and arched door.
    mark = ['...#####...',
            '...#...#...',
            '####...####',
            '#.#.....#.#',
            '###########',
            '#.........#',
            '#...###...#',
            '#...#.#...#',
            '#...#.#...#',
            '#####.#####']
    return {'o': [s.ring(o)], 'p': p, 'v': 65, 'g': mark}
