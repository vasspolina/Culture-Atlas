"""Kunstsammlung Nordrhein-Westfalen: K20 am Grabbeplatz, Grabbeplatz 5, Dusseldorf (Dissing+Weitling, competition 1975,
opened 14 March 1986; extension to the north by the same office, opened July 2010).

The record holds two houses (K20 at Grabbeplatz, K21 in the Standehaus); its pin stands on K20, which is drawn here.
The old house is a long block clad in polished black granite, whose front to the Grabbeplatz runs straight from
Neubruckstrasse and then sweeps round in a curve to the south-east corner on Heinrich-Heine-Allee; above the black
wall stand rows of glazed roof lights over the top-lit galleries. The protected facade of the former Reichsbank (Hermann
Stiller, 1894) on Heinrich-Heine-Allee was built into the house in 1986. The 2010 extension behind it, clad in lighter
stone, runs north beside the Paul-Klee-Platz under a roof of eight saw-tooth roof lights, with a narrow stair wing on its
east side.

Sources: OpenStreetMap (relation 4834999, Grabbeplatz 5, outline from the ALK NRW cadastre, with its building:part ways;
every part stood at one height of 8 m), Esri World Imagery at zoom 19 (the five rows of roof lights on the old house,
the glazed light well, the saw-tooth roof of the extension, the low glazed link on Neubruckstrasse), photographs on
Wikimedia Commons ("Dusseldorf - Grabbeplatz + K20 02 ies.jpg", "K20 Dusseldorf.jpg", "K20 - Gebaude der Kunstsammlung
Nordrhein-Westfalen, Dusseldorf-0756.jpg" from the Grabbeplatz; "Dusseldorf - Paul-Klee-Platz + K20 02 ies.jpg" and
"K20 am Paul-Klee-Platz mit Birken-Rondell.jpg" from the court behind), German Wikipedia (dates, architects, the 14 m
Grabbe-Halle and two upper floors, the Klee-Halle's 6.40 m, the Reichsbank front kept in the new house).
Published: dates, architects, the storey count, the hall heights above. Plan positions are the mapped outline. Estimated
from the photographs (a person at the entrance against the black wall and its glazed band): the black wall 17 m above
the square, the roof lights 2.5 m above it, the extension's walls 15.5 m with saw-teeth to 18.5 m, the Reichsbank front
17 m, the stair wing 14 m, the glazed link 7 m. The roof lights are placed from the aerial view.

Frame: metres east (e) and north (n) of the record's pin, written as (e, n); the front to the Grabbeplatz is the south
side, at n = -42 to -57; Heinrich-Heine-Allee is to the east (e = 64 to 67), Neubruckstrasse to the west.
"""

WALL = 17.0       # the black granite wall, above the Grabbeplatz
LIGHTS = 2.5      # the roof lights on the old house
EXT = 15.5        # the extension's walls
TEETH = 3.0       # its saw-tooth roof lights


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    # The old house, as the cadastre outlines it: the skewed side on Neubruckstrasse, the straight front to the square
    # and its curve to the corner on Heinrich-Heine-Allee, the east side up to the old Reichsbank front.
    old = [(-30.5, -2.6), (8.1, -3.3), (25.8, -3.6), (27.7, -3.7), (30.9, -3.7), (52.4, -4.2), (64.5, -4.5),
           (64.4, -9.9), (64.1, -11.8), (63.9, -17.2), (65.6, -18.3), (65.4, -29.7), (63.7, -30.7), (63.2, -56.8),
           (61.5, -56.7), (60.4, -56.6), (59.2, -56.2), (58.3, -55.9), (57.5, -55.4), (57.0, -55.0), (56.2, -54.5),
           (55.5, -53.6), (55.1, -53.0), (53.9, -51.6), (52.7, -50.3), (51.5, -49.2), (50.5, -48.4), (49.1, -47.4),
           (48.0, -46.8), (46.8, -46.1), (45.5, -45.4), (44.0, -44.8), (41.4, -43.9), (39.8, -43.5), (38.4, -43.3),
           (36.6, -43.1), (29.7, -43.0), (27.0, -42.9), (-10.7, -42.1), (-23.1, -41.8), (-24.1, -28.3),
           (-24.5, -22.6), (-25.6, -20.4), (-26.9, -14.6), (-28.4, -11.2), (-29.3, -8.2), (-30.2, -5.1)]
    p = [part(ring(old), 0, WALL)]

    # The rows of glazed roof lights, set back from the wall, as the aerial view shows them; the west ends follow the
    # skewed side.
    def west(n):
        return -30.5 - 0.249 * (n + 2.6) + 1.5
    for e0, e1, n0, n1 in ((None, 60.0, -6.6, -3.9), (None, 60.0, -12.7, -9.0), (None, 36.5, -18.8, -15.1),
                           (45.4, 60.0, -18.8, -15.1), (-22.6, 60.0, -31.0, -27.3), (-22.4, 60.0, -37.6, -33.8)):
        a = west(n1) if e0 is None else e0
        b = west(n0) if e0 is None else e0
        p.append(part(ring([(b, n0), (e1, n0), (e1, n1), (a, n1)]), WALL, WALL + LIGHTS))
    # The glass roof over the light well, standing a little higher.
    p.append(part(box(39.5, 43.5, -28.0, -15.5), WALL, WALL + 3.0))

    # The front of the old Reichsbank on Heinrich-Heine-Allee, kept in the house.
    reichsbank = [(52.4, -4.2), (64.5, -4.5), (66.0, -4.7), (66.3, 12.0), (66.4, 17.2), (56.2, 17.4), (52.8, 17.4)]
    p.append(part(ring(reichsbank), 0, WALL))

    # The 2010 extension: a block running north-north-west, its sides parallel; the saw-tooth roof lights run across it.
    nw, ne, sw, se = (-13.0, 52.5), (11.2, 58.1), (0.2, -3.3), (25.8, -3.6)
    p.append(part(ring([sw, se, ne, nw]), 0, EXT))

    def lerp(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    teeth, end = 8, 0.87
    for i in range(teeth):
        t0, t1 = end * i / teeth, end * (i + 1) / teeth
        q = [lerp(nw, sw, t0), lerp(ne, se, t0), lerp(ne, se, t1), lerp(nw, sw, t1)]
        p.append(part(ring(q), EXT, EXT + TEETH, TEETH, 'gabled'))
    # The narrow stair wing on its east side, towards the Paul-Klee-Platz.
    p.append(part(ring([(18.5, 27.5), (22.0, 28.3), (28.0, 3.0), (24.5, 2.1), (25.8, -3.6)]), 0, 14.0))
    # The low glazed link on Neubruckstrasse, between the extension and the old house.
    link = [(-30.3, -2.2), (-15.9, 2.7), (-2.3, 7.1), (0.2, -3.3), (-30.5, -2.6)]
    p.append(part(ring(link), 0, 7.0))

    # The ground covered: the old house with the Reichsbank front, the extension, its stair wing and the link.
    outline = [(11.2, 58.1), (14.8, 43.1), (18.5, 27.5), (22.0, 28.3), (28.0, 3.0), (24.5, 2.1), (25.8, -3.6),
               (52.4, -4.2), (52.8, 17.4), (66.4, 17.2), (66.0, -4.7), (64.5, -4.5)] + old[7:] + \
              [(-30.5, -2.6), (-30.3, -2.2), (-15.9, 2.7), (-2.3, 7.1), (-13.0, 52.5)]
    # Its mark: the black wall to the Grabbeplatz, the roof lights above it, the glazed entrance band.
    mark = ['...........',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '###########',
            '#####....##',
            '#####....##',
            '#####.#.###']
    # Seen from the Grabbeplatz: the camera looks north at the black front and its curve to the right.
    return {'o': [ring(outline)], 'p': p, 'v': 8, 'g': mark}
