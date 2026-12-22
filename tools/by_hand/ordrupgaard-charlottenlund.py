"""Ordrupgaard, Vilvordevej 110, Charlottenlund (manor and gallery wing Gotfred Tvede, 1916-18; wing Zaha Hadid, 2005;
underground extension Snøhetta, 2021).

Sources: the footprints OpenStreetMap maps around the pin (ways 982285345 "Herrehuset", 982285342 the gallery wing
"Ordrupgaard", 982285344 the conservatory, 982291249, 136090475 "Zaha Hadids Fløj", 982285343 and 1219938874
"Snøhettas bygning"), which agree with each other and with the published plans; photographs on Wikimedia Commons
("Ordrupgaards hovedbygning set fra parken.jpg", "Ordupgaard Copenhagen Zaha Hadid 1.jpg", "Ordrupgaard Museum
extension.jpg") and Dezeen's account of the Snøhetta extension. Published: the dates, the Hadid wing's 1,150 m², the
manor's two storeys under a steep tiled hipped roof with three wings, the gallery wing's one storey with a mansard.
Estimated from the photographs: every height (manor eaves 8 m, ridge 14 m; gallery 4.5 m eaves, 8.5 m top; Hadid wing
about 7 m at its raised glazed snout, 6 m over the main hall, 3.8 m where its shell folds down at the south end).
The Snøhetta galleries lie under the lawn; only the polished faceted steel that breaks the grass (about 1.5 m) is
drawn. Two frames: `m` runs with the manor's long axis (bearing 67, `out` towards the park, SSE), `z` runs with the
Hadid wing (bearing 337, from the gallery wing's link north to the snout's tip at along = 51).
"""


def draw(h):
    lat, lon = h.pin
    part = h.part
    m = h.site(67)
    z = h.site(337)
    s = h.site(0)
    p = []

    # The manor: the three-winged outline at two storeys, then hipped tiled roofs over the main block and the two
    # cross wings, which run out towards the entrance court on the north side.
    manor = [(-26.4, 30.1), (-26.4, 33.3), (-33.3, 33.3), (-33.3, 31.8), (-51.0, 31.8), (-51.0, 33.1), (-58.1, 33.1),
             (-58.1, 14.5), (-50.9, 14.5), (-50.9, 21.6), (-33.2, 21.6), (-33.2, 14.6), (-26.4, 14.6)]
    p.append(part(m.ring(manor), 0, 8.0))
    p.append(part(m.box(-51.0, -33.2, 21.6, 31.8), 8.0, 14.0, 6.0, 'hipped'))
    p.append(part(m.box(-58.1, -50.9, 14.5, 33.1), 8.0, 14.0, 6.0, 'hipped'))
    p.append(part(m.box(-33.3, -26.4, 14.6, 33.3), 8.0, 14.0, 6.0, 'hipped'))
    # Chimneys on the main roof.
    p.append(part(m.box(-47.5, -46.3, 25.8, 27.0), 12.0, 15.2))
    p.append(part(m.box(-37.9, -36.7, 25.8, 27.0), 12.0, 15.2))

    # Between the manor and the gallery: the glass conservatory and a low flat-roofed link (as OSM maps them, east/north
    # metres from the pin).
    def en(pts):
        return s.ring([(n, e) for e, n in pts])
    p.append(part(en([(-12.6, -38.0), (-2.5, -33.8), (-5.0, -27.9), (-15.1, -32.1)]), 0, 4.5, 1.5, 'gabled'))
    p.append(part(en([(-17.7, -25.9), (-7.6, -21.7), (-5.3, -27.2), (-15.4, -31.4)]), 0, 4.0))

    # The gallery wing for the French collection: one long storey with a mansard roof, running north-north-west.
    p.append(part(m.box(-15.5, -5.5, 3.0, 39.5), 0, 8.5, 4.0, 'mansard'))

    # Zaha Hadid's wing, in its own frame: a short link from the gallery, a low south end where the shell folds down,
    # the main hall, and the narrow glazed snout (the café) whose last metres lift off the ground.
    p.append(part(z.ring([(-39.0, 2.6), (-38.5, -1.0), (-38.5, -5.5), (-31.1, -5.5), (-30.8, -0.6)]), 0, 3.8))
    p.append(part(z.ring([(-64.4, 10.9), (-58.2, 10.4), (-50.5, 10.4), (-48.7, 10.2), (-49.1, 8.8), (-52.4, 8.3),
                          (-48.6, 2.9), (-42.0, 2.6), (-42.0, 19.5), (-62.9, 19.6)]), 0, 3.8))
    hall = [(-42.0, 2.6), (-30.8, -0.6), (-2.9, -0.7), (-3.9, 1.0), (-5.6, 3.6), (-2.7, 4.3), (0.6, 4.7), (4.7, 4.6),
            (8.6, 4.3), (9.7, 15.5), (7.0, 20.6), (-7.3, 19.9), (-13.0, 17.2), (-18.0, 15.6), (-26.7, 16.7), (-42.0, 19.5)]
    p.append(part(z.ring(hall), 0, 6.0))
    # A step in the roof as it rises from the hall to the snout.
    p.append(part(z.ring([(0.0, 4.7), (8.6, 4.3), (9.7, 15.5), (0.0, 15.8)]), 6.0, 6.6))
    p.append(part(z.ring([(8.6, 4.3), (46.0, 6.3), (46.0, 15.2), (9.7, 15.5)]), 0, 7.0))
    p.append(part(z.ring([(46.0, 6.3), (51.0, 6.6), (50.4, 15.2), (46.0, 15.2)]), 1.0, 7.0, 1.2, 'round'))

    # Snøhetta's extension: only the faceted steel that breaks the lawn west of the Hadid wing.
    p.append(part(z.ring([(13.4, -3.7), (1.6, -4.1), (1.9, -15.9), (38.3, -15.7), (38.0, -12.1)]), 0, 1.5))
    p.append(part(z.ring([(20.0, -4.0), (38.1, -10.2), (38.1, -4.3)]), 0, 1.5))

    # The ground covered: the OpenStreetMap outlines of each building.
    o = [m.ring(manor),
         m.ring([(-15.5, 3.0), (-5.5, 3.0), (-5.5, 39.5), (-15.5, 39.5)]),
         en([(-12.6, -38.0), (-2.5, -33.8), (-5.0, -27.9), (-15.1, -32.1)]),
         en([(-17.7, -25.9), (-7.6, -21.7), (-5.3, -27.2), (-15.4, -31.4)]),
         en([(16.9, -35.2), (14.1, -35.8), (10.0, -37.6), (7.1, -30.8), (11.5, -28.6), (0.5, -2.9), (2.4, -3.2),
             (5.5, -3.7), (5.0, -0.8), (4.1, 2.4), (2.4, 6.1), (0.6, 9.6), (-4.3, 23.1), (-13.8, 49.5), (-5.7, 52.3),
             (10.5, 15.0), (16.2, 14.5), (21.2, 1.1), (20.9, -5.3), (21.4, -10.5), (25.8, -18.1), (34.7, -31.7),
             (42.6, -50.3), (35.2, -55.0), (32.3, -49.5), (29.3, -42.4), (28.4, -40.8), (27.3, -41.8), (28.1, -45.0),
             (21.7, -43.6), (20.4, -41.1), (18.7, -37.4)]),
         en([(-8.7, 10.9), (-4.4, -0.1), (-15.4, -4.5), (-29.4, 29.1), (-26.0, 30.2)]),
         en([(-11.5, 16.9), (-24.3, 31.1), (-18.9, 33.4)])]

    # Its mark: the manor's steep hipped roof on the left, Hadid's raised snout on the right.
    mark = ['...........',
            '.###.......',
            '#####......',
            '#####..####',
            '#.#.#.#####',
            '#####.#####',
            '#.#.#.####.',
            '#####......']
    # From the park to the south-south-east, looking north-north-west at the manor's garden front with the Hadid wing
    # to its right.
    return {'o': o, 'p': p, 'v': 337, 'g': mark}
