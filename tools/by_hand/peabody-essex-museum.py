"""Peabody Essex Museum, Salem (East India Marine Hall, 1825; wing and atrium Moshe Safdie, 2003; wing Ennead
Architects, 2019).

The museum fills the block between the Essex Street pedestrian mall (north), New Liberty Street (east) and Charter Street
(south). OpenStreetMap outlines it well (way 215901152, 'Peabody Essex Museum', three levels, no height), with East India
Marine Hall as a part, the 2019 wing west of it as an unnamed building (way 1578989398) and Yin Yu Tang, the Chinese
house set up in the court, as its own building (way 215901284); there is no mapped file for this record, so those rings
were taken from the OpenStreetMap API and are written out here in metres. Satellite views (Esri and Google) and
photographs on Wikimedia Commons (the Safdie entrance from East India Square, the atrium inside, the 2019 wing's glass
entry beside the brick of Marine Hall) gave the massing: Safdie's glazed atrium with its arched end on East India
Square and its glass spine running south to Charter Street, a fan-shaped glass roof where it widens, a row of six
skylit galleries with glass gables along New Liberty Street, the flat granite block along Essex Street, Marine Hall's
hipped roof, the 2019 wing in granite, and the octagonal lantern on the western galleries.

Published: the atrium is about 17 m high (Domus, 2003); the 2019 wing adds three floors (PEM). Estimated from the
photographs and the satellite views: every other height (Essex Street block 14 m, galleries 11 to 15 m, 2019 wing
16 m, Marine Hall 16 m to its ridge, Yin Yu Tang 8.5 m) and the extents of the inner parts. `along` runs east-north-east
with Essex Street (bearing 70) from the pin; `out` runs square to it, south-south-east towards Charter Street; the
Essex Street front lies at out = -36, New Liberty Street at along = 45.
"""


def draw(h):
    s = h.site(70)
    part = h.part
    museum = s.ring([(-69.7, 1.8), (-67.5, 1.9), (-67.3, -5.5), (-46.9, -2.9), (-43.0, -36.3), (-41.6, -36.4),
                     (-27.7, -35.8), (-27.9, -32.3), (-24.7, -32.2), (-24.5, -35.1), (22.2, -36.3), (22.6, -38.4),
                     (27.6, -37.3), (33.3, -35.9), (31.8, -30.0), (30.9, -26.3), (28.9, -14.7), (27.4, -4.9),
                     (46.7, -3.6), (43.8, 53.2), (27.2, 52.4), (22.1, 52.8), (21.4, 49.6), (16.3, 48.8), (15.4, 53.6),
                     (3.7, 52.3), (7.3, 23.6), (1.2, 21.8), (-3.6, 19.6), (-7.8, 16.5), (-10.0, 14.0), (-22.4, 33.6),
                     (-24.6, 33.5), (-24.6, 34.5), (-31.9, 34.2), (-32.1, 37.8), (-38.4, 37.5), (-38.3, 34.0),
                     (-40.8, 33.8), (-40.4, 28.1), (-70.9, 26.8), (-70.0, 8.8)])
    wing2019 = s.ring([(-43.0, -36.3), (-48.9, -37.0), (-64.4, -41.0), (-64.7, -39.4), (-67.4, -39.9), (-69.2, -26.6),
                       (-70.2, -15.6), (-72.9, -15.9), (-73.9, -9.2), (-74.4, -6.4), (-67.3, -5.5), (-46.9, -2.9)])
    yin_yu_tang = s.ring([(-2.2, 52.3), (-4.9, 47.5), (-6.0, 48.2), (-8.0, 44.6), (-10.4, 48.2), (-23.6, 39.7),
                          (-15.7, 26.9), (-2.2, 35.2), (-2.7, 36.0), (1.8, 42.9), (-2.1, 45.4), (0.8, 50.6)])
    marine_hall = s.ring([(-27.7, -35.8), (-41.6, -36.4), (-42.8, -6.4), (-28.9, -5.9), (-27.9, -32.3)])

    # The galleries over the whole block, and the 2019 wing in granite west of Marine Hall.
    p = [part(museum, 0, 11.0), part(wing2019, 0, 16.0)]
    # East India Marine Hall on Essex Street, under its low hipped roof.
    p.append(part(marine_hall, 0, 16.0, 3.0, 'hipped'))
    # Safdie's granite block along Essex Street, with the plant on its roof.
    p.append(part(s.box(-27, 21.5, -34, -6), 0, 13.0))
    p.append(part(s.box(-24, 18, -30, -8), 13.0, 14.0))
    p.append(part(s.box(8, 20, -29, -18), 14.0, 16.5))
    # The atrium: its arched end on East India Square, then the glass spine running south to Charter Street.
    p.append(part(s.box(22.0, 32.5, -38, -5), 0, 17.0, 4.0, 'round'))
    p.append(part(s.box(22.5, 31.5, -5, 15), 0, 15.5, 3.0, 'round'))
    p.append(part(s.box(23.0, 30.5, 15, 51), 0, 13.0, 2.0, 'round'))
    # The fan of glass where the atrium widens to the west, in two steps.
    def fan(ra, ro, n=12):
        import math
        pts = [(26, -5)] + [(26 - ra * math.sin(math.pi / 2 * i / n), -5 + ro * math.cos(math.pi / 2 * i / n)) for i in range(n + 1)]
        return s.ring(pts)
    p.append(part(fan(30, 18), 0, 13.5))
    p.append(part(fan(18, 11), 13.5, 15.0))
    # Six skylit galleries along New Liberty Street, each under a glass gable; their east wall follows the street.
    edge = lambda o: 46.7 - (o + 3.6) * 0.051
    for i in range(6):
        o0, o1 = -3.6 + i * 9.45, -3.6 + (i + 1) * 9.45
        p.append(part(s.ring([(30.5, o0), (edge(o0), o0), (edge(o1), o1), (30.5, o1)]), 0, 15.0, 3.0, 'gabled'))
    # The gabled gallery block on Charter Street, east of Yin Yu Tang.
    p.append(part(s.box(6.5, 21.5, 23.5, 51), 0, 15.0, 3.0, 'gabled'))
    # The octagonal lantern on the western galleries.
    p.append(part(s.circle(-48, 11, 4.5, 8), 11.0, 14.5, 2.0, 'dome'))
    # Yin Yu Tang, the merchant's house from Huizhou, set up in the court.
    p.append(part(yin_yu_tang, 0, 8.5))
    # Its mark: Safdie's arched glass entrance between its granite piers.
    mark = ['..#######..',
            '.##.....##.',
            '##.......##',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from East India Square, looking south-south-west at the arched entrance and the Essex Street front.
    return {'o': [museum, wing2019, yin_yu_tang], 'p': p, 'v': 190, 'g': mark}
