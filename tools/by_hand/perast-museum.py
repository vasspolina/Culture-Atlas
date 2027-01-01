"""Perast Museum (Muzej grada Perasta), on the waterfront of Perast: the Bujović Palace (1694, by tradition to a design of
Giovanni Battista Fonta; the museum has been here since 1957).

A stone block of three storeys, four bays to the sea and two to the sides, under a low hipped tile roof; before the whole
sea front a loggia of five arches one storey high, its flat top a terrace for the first floor. From photographs of the
sea front and of both corners captioned as the museum or the palace (wevotravel.com, kasadoo.com, adria.fun, sr.wikipedia;
MVSEVM is cut over the loggia's side arch) and OpenStreetMap's outline (way 164382485, named Palata Bujovic), taken as
the roofed block. Esri World Imagery is too coarse here to check more than its place. Heights are read from the front
photograph against the mapped front of 15.4 m: terrace about 4 m, eaves about 12.5 m; the ridge (about 15 m) and the
loggia's depth (3 m) are estimates.
The frame runs along the shore to the east-south-east (`along`) and out to the sea (`out`), its middle the record's pin.
"""


def draw(h):
    s = h.site(117, 42.4879507, 18.6957129)
    block = [(5.2, 6.4), (-9.9, 9.3), (-11.5, 0.7), (3.5, -2.2)]
    loggia = [(-9.9, 9.3), (5.2, 6.4), (5.8, 9.3), (-9.3, 12.2)]
    p = [h.part(s.ring(block), 0, 12.5),
         h.part(s.ring(block), 12.5, 15.0, 2.5, 'hipped'),
         h.part(s.ring(loggia), 0, 4.0)]
    mark = ['...#####...',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#']
    o = [s.ring([(3.5, -2.2), (5.2, 6.4), (5.8, 9.3), (-9.3, 12.2), (-9.9, 9.3), (-11.5, 0.7)])]
    return {'o': o, 'p': p, 'v': 27, 'g': mark}
