"""Walter Rozsi Villa, Bajza utca 10, Budapest (Jozsef Fischer, reinforced concrete by Eszter Pecsi, built 1936;
restored by Laszlo Kokas, Kokas Studio, 2020 to 2022, and since 2022 the exhibition house of MEM MDK).

A small white modernist house of three storeys and a roof room. On the garden side (west-south-west) the main floor
stands on round pilotis in front of a recessed lower storey, the top floor is set back behind a terrace with a glass
rail, and an open concrete stair climbs from the lawn to a balcony at the south-south-east end. The street side
(east-north-east) carries the staircase bay with its tall window, rounded at the roof edge, and the entrance under a
canopy. On the roof stands a small room with an open frame and a chimney.

Sources: the OpenStreetMap outline (way 1054240860, "Walter Rozsi-villa", 4 levels, flat roof), kept as it is; the
Wikimedia Commons photographs "Walter rozsi villa kertbol nappal.jpg" (the garden front, straight on) and "Walter
rozsi villa bajza utca.jpg" (from above, the street side and the roof). No dimensions are published: plan sizes come
from the mapped outline (about 16.5 by 13.7 m, the staircase bay 7 m wide); heights are estimated from the garden
photograph, scaled by the lower storey at about 2.9 m: main floor slab 3.0 m, its parapet 6.8 m, top floor 10.2 m,
roof room 12.8 m, chimney 13.6 m. The roof room's position is estimated from the high photograph.

`along` runs south-south-east (bearing 147) with the street and the garden front, from the north-north-west end of
the house; `out` runs west-south-west, so the garden front is at out = 0 and the street front at out = -13.7 (the
staircase bay to -14.9). The pin stands on the building.
"""


def draw(h):
    s = h.site(147, 47.5076581, 19.0756597)
    o = [(16.5, -4.4), (14.5, -4.4), (14.5, 0), (0, 0), (0, -13.7), (3.3, -13.7), (3.3, -14.1), (4.0, -14.9),
         (9.5, -14.9), (10.4, -14.2), (10.4, -13.7), (16.4, -13.7)]
    ring = s.ring(o)
    bay = [(3.3, -13.7), (3.3, -14.1), (4.0, -14.9), (9.5, -14.9), (10.4, -14.2), (10.4, -13.7)]
    P = h.part
    p = [
        # lower storey, recessed behind the pilotis on the garden side
        P(s.ring([(0.6, -1.0), (14.5, -1.0), (14.5, -4.4), (16.5, -4.4), (16.4, -13.7), (0, -13.7), (0, -1.0)]), 0, 3.0),
        # main floor over the whole house, terrace parapet on top
        P(s.ring([(16.5, -4.4), (14.5, -4.4), (14.5, 0), (0, 0), (0, -13.7), (16.4, -13.7)]), 3.0, 6.8),
        # top floor, set back behind the garden terrace
        P(s.ring([(0, -1.8), (16.5, -1.8), (16.5, -4.4), (16.4, -13.7), (0, -13.7)]), 6.8, 10.2),
        # staircase bay on the street side, full height, rounded corners
        P(s.ring(bay + [(10.4, -12.5), (3.3, -12.5)]), 0, 10.4),
        # roof room and its chimney
        P(s.box(1.0, 7.0, -9.5, -3.5), 10.2, 12.8),
        P(s.box(1.2, 2.2, -10.5, -9.5), 10.2, 13.6),
        # entrance canopy on the street side
        P(s.box(10.4, 13.0, -15.2, -13.7), 2.7, 2.9),
        # balcony at the south-south-east end of the garden front, with the open stair down to the lawn
        P(s.box(13.0, 16.5, 0, 1.6), 3.0, 3.3),
        P(s.box(10.0, 13.0, 0.3, 1.5), 2.0, 2.3),
        P(s.box(7.0, 10.0, 0.3, 1.5), 1.0, 1.3),
        P(s.box(4.5, 7.0, 0.3, 1.5), 0.1, 0.4),
    ]
    for a in (0.3, 4.2, 10.9):
        p.append(P(s.circle(a, -0.3, 0.2, 12), 0, 3.0))
    mark = [
        '...........',
        '..#######..',
        '..#.##.##..',
        '#########..',
        '#..###..#..',
        '#.......###',
        '#########.#',
        '.#..#.#.#..',
        '.#..#.##...',
        '.#..#.#....',
        '...........',
    ]
    return {'o': [ring], 'p': p, 'v': 57, 'g': mark}
