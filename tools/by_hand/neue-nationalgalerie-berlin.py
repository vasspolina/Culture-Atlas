"""Neue Nationalgalerie, Potsdamer Strasse 50, Berlin-Tiergarten (Ludwig Mies van der Rohe, 1965 to 1968; restored by
David Chipperfield Architects, 2015 to 2021).

A square steel roof on eight cruciform columns over a glass hall, the whole set on a granite terrace that holds the
galleries of the lower floor; a walled, sunken sculpture garden lies to the west.

Sources: OpenStreetMap (way 25652320, the roof, 64.8 m square, turned 18.4 degrees from north; way 304729224, the
glass hall; way 25652321, the terrace "Sockelplattform", about 109 by 105 m with a notch at its north-west corner and
the ramp at the south-east corner, by Reichpietschufer and Potsdamer Strasse); German and English Wikipedia; Domus
478 (1969); ArchEyes on the Chipperfield restoration. OpenStreetMap's eight columns are not where the columns stand
(they lie on a turned square), and it gives the terrace the roof's heights, so its heights are not used.
Published: the roof 64.8 m square and 1.8 m deep, the glass walls set back 7.2 m (a hall 50.4 m square) and 8.4 m
high, eight columns, two on each side, the roof cantilevering 18 m at the corners (so the columns stand 14.4 m either
side of each side's middle), the terrace 110 by 105 m. Estimated: the terrace 1.8 m above the street (the steps on
Potsdamer Strasse; the ground falls towards the canal, so the true height varies), the columns' cross 1.0 m across
in arms 0.25 m thick, standing 0.5 m inside the roof edge. The two marble-clad shafts inside the hall and the sunken
garden's walls are left out.

`along` runs east-south-east (bearing 108.4), with the roof's sides, towards Potsdamer Strasse; `out` runs
south-south-west, towards the Landwehrkanal. Both are 0 at the middle of the roof.
"""

LAT, LON = 52.506977, 13.367587   # the middle of the roof


def draw(h):
    s = h.site(108.4, LAT, LON)
    part = h.part
    p = []
    # The terrace, in metres from OpenStreetMap's ring: the notch at the north-west corner (by the sculpture garden)
    # and the one at the south-east corner, where the ramp comes up from Reichpietschufer.
    terrace = s.ring([(-54.6, -39.7), (-35.0, -39.8), (-34.9, -50.6), (53.9, -50.8), (54.6, -0.3), (54.2, 43.3),
                      (18.0, 43.4), (18.0, 54.2), (-54.2, 54.4)])
    t = 1.8
    p.append(part(terrace, 0, t))
    # The glass hall, 50.4 m square and 8.4 m high.
    p.append(part(s.box(-25.2, 25.2, -25.2, 25.2), t, t + 8.4))
    # The roof plate, 64.8 m square and 1.8 m deep.
    top = t + 8.4
    p.append(part(s.box(-32.4, 32.4, -32.4, 32.4), top, top + 1.8))
    # The eight cruciform columns, two on each side, 14.4 m either side of the middle, just inside the roof edge.
    e, w, a = 31.9, 0.125, 0.5
    for c in (-14.4, 14.4):
        for (x, y) in ((c, -e), (c, e), (-e, c), (e, c)):
            p.append(part(s.box(x - a, x + a, y - w, y + w), t, top))
            p.append(part(s.box(x - w, x + w, y - a, y + a), t, top))

    # Its mark: the roof plate on its columns over the glass hall, on the terrace.
    mark = ['###########',
            '###########',
            '.#.......#.',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#####.#.',
            '###########']
    # Looking south-west from the corner of Potsdamer Strasse and Sigismundstrasse, at the hall across its corner.
    return {'o': [terrace], 'p': p, 'v': 240, 'g': mark}
