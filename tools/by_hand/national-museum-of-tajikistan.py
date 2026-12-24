"""National Museum of Tajikistan (Osorkhonai millii Tojikiston), Ismoili Somoni avenue 11, Dushanbe: the new building
beside State Flag Square and its 165 m flagpole, built from 2011 on the president's order and opened in March 2013
(architect not published in the sources found). A stone plinth carries two tall storeys behind a giant order of columns
in a neoclassical dress, with brown hipped roofs; behind the main front a round atrium under a fan of roof ribs ends in
the state emblem set on the roof as a tilted disc.

Sources: OpenStreetMap way 1375031751 (named Osorkhonai millii Tojikiston, addr. Ismoili Somoni 11), Esri World Imagery
at zoom 19 (read for the plan: the main block with three hipped roofs on the south, the east wing running north with six
hipped roofs in a row, the fan-shaped atrium roof with the emblem disc at its south end, the flat half-oval block west
of it, a low entrance annex on the east side), and the Wikimedia Commons photograph "National Museum of Tajikistan
Национальный музей Таджикистана(0) Осорхонаи милли.jpg" (February 2013, from the south-east: the plinth, the colonnade,
the sawtooth of hipped roofs along the east wing, the disc). Published: 24,000 m2 in all, 22 halls; no height is
published. Plan positions are from the imagery, which agrees with the mapped outline within about 2 m. Estimated from
the photograph: plinth 6.5 m, main cornice 20 m, middle of the south front 21.5 m, hipped roofs to 25 m, the emblem
disc to 26 m, the half-oval block 14 m, the atrium roof stepping from 14 m up to 19 m towards the disc.

`along` runs east along the south front (bearing 90) and `out` runs south; the origin is at 38.58206, 68.77885, about
the middle of the building. The south front is at out = 49.4, the west end at along = -27.7 and the east wing's east
face at along = 58.6. The record's pin (38.563, 68.799, the coordinates on English Wikipedia) is about 2.8 km
south-east, near the Museum of Antiquities; the building stands at about 38.5820, 68.7790.
"""
import math

LAT, LON = 38.58206, 68.77885
PLINTH = 6.5
CORNICE = 20.0
MIDDLE = 21.5
RIDGE = 25.0


def draw(h):
    s = h.site(90, LAT, LON)
    P = h.part

    def box(e0, e1, n0, n1):
        # east from e0 to e1, north from n0 to n1, in metres
        return s.box(e0, e1, -n1, -n0)

    p = []
    # Terrace in front of the south front.
    p.append(P(box(-29.5, 60.5, -56.4, -49.4), 0, 1.2))
    # The main block: plinth, then the colonnaded storeys a little set in.
    p.append(P(box(-27.7, 58.6, -49.4, -7.4), 0, PLINTH))
    p.append(P(box(-27.1, 58.0, -48.8, -7.4), PLINTH, CORNICE))
    # The middle of the south front, a little higher.
    p.append(P(box(-3.7, 34.2, -49.0, -21.4), CORNICE, MIDDLE))
    # Its three hipped roofs.
    for e0, e1 in ((-25.4, -3.7), (4.5, 26.5), (34.2, 55.9)):
        base = MIDDLE if e0 > -4 and e1 < 35 else CORNICE
        p.append(P(box(e0, e1, -44.7, -21.4), base, RIDGE, RIDGE - base, 'hipped'))
    # The east wing, running north, with its row of six hipped roofs.
    p.append(P(box(40.7, 58.6, -7.4, 58.0), 0, PLINTH))
    p.append(P(box(41.3, 58.0, -7.4, 57.4), PLINTH, CORNICE))
    for n0 in (-7.4, 3.6, 14.6, 25.6, 36.6, 47.4):
        p.append(P(box(42.6, 56.8, n0 + 0.6, n0 + 9.0), CORNICE, RIDGE - 0.5, RIDGE - 0.5 - CORNICE, 'hipped'))
    # The low entrance annex on the east side.
    p.append(P(box(58.6, 65.6, -16.8, 5.4), 0, 8.0))
    # The flat half-oval block west of the atrium: a round west end, straight sides.
    r, cn = 12.8, 6.6
    west = [(-20.7 - r * math.sin(math.radians(a)), -(cn + r * math.cos(math.radians(a)))) for a in range(0, 181, 15)]
    p.append(P(s.ring(west + [(-20.7, -(cn - r)), (6.0, -(cn - r)), (6.0, -(cn + r))]), 0, 14.0))
    # The atrium under its fan of ribs: half-ellipses about the disc, stepping up towards it.
    ce, cn2 = 16.6, -5.1
    for i, (ae, an, top) in enumerate(((18.0, 30.0, 14.0), (14.5, 23.5, 15.7), (11.0, 17.0, 17.4), (7.5, 10.5, 19.0))):
        half = [(ce + ae * math.cos(math.radians(t)), -(cn2 + an * math.sin(math.radians(t)))) for t in range(0, 181, 10)]
        p.append(P(s.ring(half), 0 if i == 0 else top - 1.7, top))
    # The state emblem: a round disc on the roof, tilted to the south.
    p.append(P(s.circle(ce, -cn2, 10.5), CORNICE, 23.0))
    p.append(P(s.circle(ce, -cn2, 10.0), 23.0, 26.0, 3.0, 'skillion'))

    outline = [s.ring([(-27.7, 49.4), (58.6, 49.4), (58.6, 16.8), (65.6, 16.8), (65.6, -5.4), (58.6, -5.4),
                       (58.6, -58.0), (40.7, -58.0), (40.7, -24.9), (6.0, -24.9), (6.0, -19.4), (-20.7, -19.4),
                       (-33.5, -6.6), (-20.7, 6.2), (-27.7, 7.4)])]
    g = ['....###....',
         '...#####...',
         '.#########.',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '###########']
    return {'o': outline, 'p': p, 'v': 320, 'g': g}
