"""Maritime Museum of Montenegro, Trg od muzeja, Kotor: the Grgurina Palace (Baroque, early 18th century; museum since 1952).

A stone block of three storeys under a low hipped tile roof, its five-bay front with two stone balconies to the small
square on the south; a lower wing behind at the north-east corner. From photographs of the front captioned as the
Grgurina Palace and the Maritime Museum (kofer.info, montenegrofortravellers.com, sr.wikipedia; the word MUSEUM is cut
over the door), OpenStreetMap's outline (way 197926373, named Palata Grgurina) and Esri World Imagery. Heights are read
from the photographs against the mapped front of 16.7 m: eaves about 11.5 m, three storeys; the ridge (about 14.5 m)
and the rear wing (two storeys, about 8 m, seen only from above) are estimates.
The frame is east (`along`) and south (`out`), its middle the record's pin.
"""


def draw(h):
    s = h.site(90, 42.42505605, 18.77140479)
    main = [(-8.8, -13.8), (-10.4, 4.1), (6.2, 5.5), (8.9, -8.2), (2.2, -11.5)]
    wing = [(8.9, -8.2), (11.5, -7.8), (13.8, -17.6), (7.5, -19.1), (6.6, -15.7), (3.2, -16.4), (2.2, -11.5)]
    p = [h.part(s.ring(main), 0, 11.5),
         h.part(s.ring(main), 11.5, 14.5, 3.0, 'hipped'),
         h.part(s.ring(wing), 0, 7.0),
         h.part(s.ring(wing), 7.0, 8.5, 1.5, 'hipped')]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    o = [s.ring([(-8.8, -13.8), (-10.4, 4.1), (6.2, 5.5), (8.9, -8.2), (11.5, -7.8), (13.8, -17.6), (7.5, -19.1), (6.6, -15.7),
                 (3.2, -16.4), (2.2, -11.5)])]
    return {'o': o, 'p': p, 'v': 0, 'g': mark}
