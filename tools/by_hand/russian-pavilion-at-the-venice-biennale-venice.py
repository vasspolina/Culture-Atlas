"""Russian Pavilion, Giardini della Biennale, Castello, Venice. Designed by Alexey Shchusev in the Neo-Russian manner
(motifs of 17th and 18th century Russian architecture), built 1913 to 1914; renovated by KASA (Kovaleva & Sato
Architects) 2020 to 2021, which repainted it green and reopened closed openings.

Where it stands: OpenStreetMap way 138803364 ('Padiglione Russia', wikidata Q63769653), centre about 45.42831,
12.35769, on the rise between the Japanese and the Venezuelan pavilions. The record's pin (45.437, 12.335) is a rounded
figure about 2 km to the north-west, near Rialto, so `--check` reports every corner as over 1500 m from the pin until
the pin is moved.

Sources: the OpenStreetMap outline (kept as it is: its parts measure as KASA's plans do); KASA's elevations, long
section and ground plan, all with scale bars (ArchDaily, 2021); Marco Cappelletti's photographs (ArchDaily); the 2014
photograph of the north-east front on Wikimedia Commons; Esri World Imagery (the hall's pyramid roof). Heights are
read off the scaled drawings, from the ground at the north-west end (the ground rises about 2.3 m towards the
south-east): the square hall's walls to about 9.9 m under a parapet of kokoshnik gables to about 10.9 m, its
pyramid roof (slate below, glazed above) to about 16.4 m with a finial to about 17 m; the north-west wing (the one
lettered 'RUSSIA') with its balustrade at about 7.8 m and a low glazed roof; the south-east wing with eaves at about
6 m and a hipped roof to about 8.8 m; the entrance porch on the north-east front from its landing at about 3 m to
about 6.7 m, reached by a straight stair down along the front; the terrace on the south-west side on its rusticated
base to about 3.2 m. Published: dates, architects, 625 m2 floor area. Every height is an estimate from the drawings.

`along` runs south-east (bearing 144.1) along the long north-east front, from the north corner of the mapped outline;
`out` runs south-west, into the building: the north-east front is at out 0, the terrace side at out 12 to 14.
"""


def draw(h):
    s = h.site(144.1, 45.4284188, 12.3576626)
    part = h.part
    box = s.box
    P = []

    # The outline as OpenStreetMap maps it (way 138803364), in this frame.
    ring = [(0, 0), (6.8, -0.2), (11.9, -0.7), (16.9, -1.1), (16.9, -3.3), (19.8, -3.3), (19.8, -2.8),
            (22.5, -2.8), (22.5, 3.0), (25.2, 3.0), (25.1, 11.7), (19.8, 12.2), (7.0, 11.9), (7.0, 10.8),
            (0, 10.6)]
    o = [s.ring(ring)]

    # The square exhibition hall: walls, kokoshnik parapet, pyramid roof, finial.
    P.append(part(box(7.0, 19.8, -0.3, 12.0), 0, 9.9))
    for a0, a1, o0, o1 in ((7.0, 19.8, -0.5, 0.1), (7.0, 19.8, 11.6, 12.2), (7.0, 7.6, -0.5, 12.2), (19.2, 19.8, -0.5, 12.2)):
        P.append(part(box(a0, a1, o0, o1), 9.9, 10.9, 0.6, 'gabled'))
    for a, oo in ((7.2, -0.3), (19.6, -0.3), (7.2, 12.0), (19.6, 12.0)):
        P.append(part(s.circle(a, oo, 0.35, 8), 9.9, 11.4, 0.6, 'cone'))
    P.append(part(box(7.6, 19.2, 0.1, 11.6), 9.9, 16.4, 6.5, 'pyramidal'))
    P.append(part(s.circle(13.4, 5.85, 0.25, 8), 16.2, 17.0, 0.8, 'cone'))

    # The north-west wing ('RUSSIA'): arched openings below, balustrade above, low glazed roof, corner pinnacles.
    P.append(part(box(0.0, 7.0, 0.0, 10.7), 0, 7.8))
    P.append(part(box(0.8, 6.4, 0.8, 9.9), 7.8, 8.3, 0.5, 'gabled'))
    for a, oo in ((0.2, 0.2), (0.2, 10.5)):
        P.append(part(s.circle(a, oo, 0.4, 8), 7.8, 9.9, 1.2, 'cone'))

    # The south-east wing, on the higher ground: hipped roof, a gabled front on the south-east, and its
    # projection on the north-east front beside the porch.
    P.append(part(box(19.8, 25.1, 3.0, 11.9), 0, 8.8, 2.8, 'hipped'))
    P.append(part(box(19.8, 22.5, -2.8, 3.0), 0, 8.0, 2.4, 'hipped'))
    P.append(part(box(25.1, 26.0, 5.2, 9.4), 2.3, 7.2, 1.8, 'gabled'))

    # The entrance porch on the north-east front, its landing, and the straight stair down along the front.
    P.append(part(box(16.9, 19.8, -3.3, -0.3), 0, 3.0))
    P.append(part(box(16.9, 19.8, -3.3, -0.3), 3.0, 6.7))
    for i in range(4):
        P.append(part(box(8.5 + 2.1 * i, 16.9, -2.4, -0.3), 0, 0.75 * (i + 1)))

    # The terrace on the south-west side on its rusticated base, with its half-round bay.
    P.append(part(box(1.0, 24.0, 12.0, 13.8), 0, 3.2))
    P.append(part(s.arc(13.4, 13.6, 0, 3.0, 0, 180, 12), 0, 3.2))

    g = ['.....#.....',
         '.....#.....',
         '....###....',
         '...#####...',
         '..#.#.#.#..',
         '..#######..',
         '#.#######..',
         '#####.#####',
         '###########',
         '###########',
         '###########']
    return {'o': o, 'p': P, 'v': 234, 'g': g}
