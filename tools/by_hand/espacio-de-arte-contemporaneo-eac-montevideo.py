"""Espacio de Arte Contemporáneo (EAC), Arenal Grande 1930, Montevideo: the former Miguelete prison (Cárcel de Miguelete,
Juan Alberto Capurro, opened 1888), a radial-plan prison whose wing towards Arenal Grande ("radio 1") the EAC has used
since 2010; the other wings are shared with the Museo Nacional de Historia Natural, entered from Miguelete.

OpenStreetMap maps the whole star as one building (way 1182255478, tagged with the prison's Wikidata item, Q112032693)
with no height, and the pin sits at the tip of the south-west wing, the EAC's. So the whole radial plan is drawn, from
that outline: five wings run from a central hub, four of them about 56 m long and 60 to 90 degrees apart, and a short
one (33 m) to the south-east, towards Miguelete. The wings' widths (14.2 to 15.3 m) and the hub's place come from the
outline: the hub is where the wings' axes meet, and its corners lie about 9 m from it. The entrance pavilion in front of
the hub, facing Miguelete (its own building in OpenStreetMap, way 785687886, linked to the south-east wing by a wall),
is drawn too, since the EAC's banner hangs on it beside the museum's: about 10.5 m to the cornice, with a pedimented
middle bay (estimated).
Heights are estimated from photographs on Wikimedia Commons ("Espacio de Arte Contemporáneo EAC.jpg", the grey-painted
wing end with the EAC's door; "Ex prisión de Miguelete, Uruguay 01.jpg" and "Espacio de Arte Contemporáneo 01/02.jpg",
the courtyards; "19FMCMRTELM.jpg", the Miguelete front with the hub's dome behind it): the wings have three storeys of
barred windows, walls about 13 m with low hipped tile roofs; the hub rises a few metres above them under a low ribbed
dome. No published heights were found. Positions are in metres east (`out`) and north (`along`) of the pin.
"""
import math


def draw(h):
    s = h.site(0)
    part = h.part

    def en(e, n):
        return s.at(n, e)

    def ring(pts):
        r = [en(e, n) for e, n in pts]
        return r + [r[0]]

    hub = (44.3, 34.7)
    # Each wing: compass bearing from the hub, length from the hub to the middle of its end wall, width.
    wings = [(235.2, 56.4, 14.6),   # south-west: the EAC, its end facing Arenal Grande
             (295.5, 55.6, 15.3),   # west
             (355.7, 56.4, 14.2),   # north
             (54.8, 57.4, 15.2),    # east-north-east
             (144.6, 33.2, 15.0)]   # south-east, towards Miguelete
    p = []
    for bearing, length, width in wings:
        b = math.radians(bearing)
        u = (math.sin(b), math.cos(b))
        w = (u[1], -u[0])
        corners = []
        for t, side in ((6.0, -1), (length, -1), (length, 1), (6.0, 1)):
            corners.append((hub[0] + u[0] * t + w[0] * side * width / 2, hub[1] + u[1] * t + w[1] * side * width / 2))
        p.append(part(ring(corners), 0, 15.8, 2.8, 'hipped'))
    # The hub: an octagon where the wings meet, a little taller, under a low dome.
    octagon = [(hub[0] + 10.0 * math.sin(math.radians(22.5 + 45 * i)), hub[1] + 10.0 * math.cos(math.radians(22.5 + 45 * i)))
               for i in range(8)]
    p.append(part(ring(octagon), 0, 17.0))
    p.append(part(ring([(hub[0] + 8.0 * math.sin(math.radians(22.5 + 45 * i)),
                         hub[1] + 8.0 * math.cos(math.radians(22.5 + 45 * i))) for i in range(8)]), 17.0, 21.5, 4.5, 'dome'))
    # The entrance pavilion in front of the hub, linked to the south-east wing by a wall: a raised front with a pediment,
    # which carries the EAC's banner beside the museum's. Its outline is OpenStreetMap's (way 785687886); front to the south-east.
    front = [(41.8, 12.1), (50.2, -1.2), (39.5, -8.0), (31.1, 5.4)]
    p.append(part(ring(front), 0, 10.5))
    def mix(a, b, f):
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    p.append(part(ring([mix(front[1], front[2], 0.3), mix(front[1], front[2], 0.7),
                        mix(front[0], front[3], 0.7), mix(front[0], front[3], 0.3)]), 0, 12.8, 2.3, 'gabled'))
    # The ground the building stands on, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(57.4, 3.3), (63.7, 7.7), (69.7, 11.9), (52.4, 36.5), (59.1, 41.1), (61.4, 37.7), (95.6, 61.5), (86.9, 74.0),
               (52.7, 50.3), (55.1, 46.8), (49.0, 42.5), (46.1, 43.1), (45.5, 51.4), (50.4, 51.8), (47.2, 91.4), (33.0, 90.3),
               (36.2, 50.5), (40.1, 50.8), (40.6, 43.6), (37.4, 41.0), (31.2, 44.0), (33.2, 48.1), (-2.5, 65.5), (-9.2, 51.7),
               (26.6, 34.3), (28.9, 39.1), (35.0, 36.2), (35.4, 32.7), (29.7, 28.8), (27.6, 31.9), (-6.1, 8.5), (2.2, -3.5),
               (35.6, 19.6), (32.9, 23.5), (39.9, 28.4)]
    # Its mark on the map: the radial plan from above, north up, the EAC's wing reaching down to the left.
    mark = ['....##.....',
            '.....#...#.',
            '.#...#..##.',
            '.###.####..',
            '...#####...',
            '...####....',
            '..###.#....',
            '.##...##...',
            '.#.........']
    # The camera looks north-east along the EAC's wing, from Arenal Grande towards the hub.
    return {'o': [ring(outline), ring(front)], 'p': p, 'v': 55, 'g': mark}
