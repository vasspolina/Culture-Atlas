"""Museo Civico Archeologico, Palazzo Galvani, Via dell'Archiginnasio 2, Bologna (the former Ospedale di Santa Maria della
Morte, 15th century on, its front part of the long Portico del Pavaglione, 1560s; a museum since 1881).

Plan: OpenStreetMap maps the palace and the Archiginnasio next to it as one building (relation 2010436); only its northern
part, the palace, is drawn, cut at the gap between the two on Via de' Foscherari, with its courts as mapped. The ranges,
their ridges, the green front roof and the glass pyramid over the east court are placed from the straight-down aerial (Esri
World Imagery), whose roofs lean a few metres north of the mapped walls. Heights are estimated: the front, about 16 m to the
cornice, from the people under the portico in "The Archaeological Civic Museum of Bologna - Joy of Museums.jpg" (Wikimedia
Commons); the ranges behind it from the aerial alone. `along` runs up the portico, bearing 11; `out` runs back from the
street, whose arcade stands at out = 0.
"""


def draw(h):
    s = h.site(11, 44.4932, 11.3437)
    p = []
    ring = s.ring

    def block(pts, base, top, roof=0, shape='', holes=()):
        p.append([[ring(pts)] + [ring(q) for q in holes], base, top, roof, shape, None, 0])

    outer = [(-2.2, -1.0), (-2.4, 5.0), (-3.3, 33.1), (-5.1, 72.7), (-19.8, 72.4), (-19.9, 74.7), (-11.6, 75.0), (-12.7, 99.5),
             (-20.3, 99.9), (-58.8, 98.8), (-58.6, 80.3), (-58.1, 28.4), (-58.0, 19.7), (-49.9, 19.8), (-49.6, 11.9),
             (-57.9, 11.7), (-57.8, 9.6), (-62.0, 9.7), (-62.5, -1.5)]
    court = [(-41.5, 24.7), (-41.7, 43.7), (-31.7, 43.7), (-31.7, 24.9)]
    second = [(-45.3, 56.2), (-45.3, 64.5), (-28.4, 64.4), (-28.3, 56.3)]
    glazed = [(-42.6, 73.7), (-42.6, 83.6), (-28.7, 83.5), (-28.8, 73.8)]
    well = [(-19.3, 36.4), (-19.4, 43.9), (-16.2, 43.9), (-16.0, 36.5)]
    # The front over the portico, under one long green roof; the palace behind it.
    body = [(-2.4, 11.0)] + outer[2:15] + [(-57.9, 11.0)]
    block([(-2.2, -1.0), (-2.4, 11.0), (-62.0, 11.0), (-62.5, -1.5)], 0, 18.8, 2.8, 'hipped')
    block(body, 0, 13.5, holes=[court, second, glazed, well])
    # Its ranges, each with a tiled roof.
    block([(-3.0, 11.2), (-3.6, 33.0), (-5.2, 72.0), (-15.8, 72.0), (-15.0, 11.2)], 13.5, 17.5, 3.0, 'gabled')
    block([(-19.6, 21.0), (-19.6, 55.8), (-31.4, 55.8), (-31.4, 21.0)], 13.5, 16.8, 3.0, 'gabled')
    block([(-15.2, 11.2), (-15.2, 20.8), (-49.4, 20.8), (-49.4, 11.2)], 13.5, 17.0, 3.0, 'gabled')
    block([(-42.0, 20.8), (-45.6, 24.0), (-45.6, 98.6), (-58.6, 98.4), (-57.9, 20.8)], 13.5, 17.5, 3.5, 'gabled')
    block([(-31.8, 44.2), (-31.8, 55.8), (-45.2, 55.8), (-45.2, 44.2)], 13.5, 16.8, 3.0, 'gabled')
    block([(-20.4, 65.0), (-20.4, 73.4), (-45.2, 73.4), (-45.2, 65.0)], 13.5, 17.5, 3.0, 'gabled')
    block([(-12.4, 84.2), (-13.0, 99.0), (-45.4, 98.6), (-45.4, 84.2)], 13.5, 17.5, 3.5, 'gabled')
    # The east court, roofed over, with its glass pyramid.
    block(glazed, 0, 9.0)
    block([(-41.0, 74.8), (-41.0, 82.4), (-30.2, 82.4), (-30.2, 74.8)], 9.0, 12.5, 3.0, 'pyramidal')

    # Its mark: the front, windows under the cornice over the tall arches of the portico.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '###########',
            '##..###..##',
            '#....#....#',
            '#....#....#',
            '#....#....#']
    # Seen from Piazza Maggiore's corner, along the portico.
    return {'o': [ring(outer), ring(court), ring(second)], 'p': p, 'v': 125, 'g': mark}
