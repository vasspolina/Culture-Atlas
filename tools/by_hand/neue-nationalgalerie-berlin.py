"""Neue Nationalgalerie, Potsdamer Strasse 50, Berlin-Tiergarten (Ludwig Mies van der Rohe, 1965 to 1968; restored by
David Chipperfield Architects, 2015 to 2021).

A square steel roof on eight cruciform columns over a glass hall, the whole set on a granite terrace that holds the
galleries of the lower floor; a walled, sunken sculpture garden lies to the west.

Sources: the plan is OpenStreetMap's (way 25652320, the roof, 64.8 m square, turned 18.4 degrees from north; way
304729224, the glass hall; way 25652321, the terrace), checked against Berlin's true orthophoto of 2024, its laser
surface model (DOM1, 2025) and its LoD2 building model (all gdi.berlin.de), which agree with it to within half a metre.
Published (German and English Wikipedia; Domus 478, 1969): the roof 64.8 m square and 1.8 m deep, the glass walls set
back 7.2 m and 8.4 m high, eight columns, two on each side, 14.4 m either side of each side's middle.
Measured on the laser model: the terrace is level at 38.05 m above sea level and the roof's top at 48.5 m, so 10.4 m
above it (0.2 m more than the published figures add up to; the roof is drawn to the measured top). Potsdamer Strasse
lies at about 37.0 m, 1.1 m below the terrace, and that is the ground here. The ground falls to 34 m on the west and
north-west, where the terrace really stands 4 m high; the drawing has one level, so this, the stairs on the north and
the ramp on the south are not drawn. The garden's floor is lower still (32.5 m, 5.5 m below the terrace): it is drawn
at the ground, inside its walls, whose tops are level with the terrace (laser model and photograph). The broad steps
on Potsdamer Strasse are taken from the orthophoto.
Photographs on Wikimedia Commons: "Berlin Neue Nationalgalerie asv2021-11 img1" (roof, columns, hall from the
terrace), "Neue Nationalgalerie Berlin - von oben" (from the north-east), "Neue Nationalgalerie Skulpturengarten
Berlin-Tiergarten 03" (the garden wall), "Berlin - Neue Nationalgalerie from the Landwehrkanal" (from the south).
Estimated: the columns' cross 1.0 m across in arms 0.25 m thick, standing 0.5 m inside the roof edge, and the garden
walls' thickness (0.6 m). The two marble-clad shafts inside the hall are left out.

`along` runs east-south-east (bearing 108.4), with the roof's sides, towards Potsdamer Strasse; `out` runs
south-south-west, towards the Landwehrkanal. Both are 0 at the middle of the roof.
"""

LAT, LON = 52.506977, 13.367587   # the middle of the roof


def draw(h):
    s = h.site(108.4, LAT, LON)
    part = h.part
    p = []
    # The terrace, in metres from OpenStreetMap's ring: the notch at the north-west corner (stairs down to the lower
    # street) and the one at the south-east corner (the ramp and stairs), and the recess of the steps on the east.
    terrace = s.ring([(-55.4, -39.7), (-35.0, -39.8), (-34.9, -50.6), (53.9, -50.8), (54.2, -18.5), (50.8, -18.5),
                      (50.8, 17.5), (54.5, 17.5), (54.2, 43.3), (18.0, 43.4), (18.0, 54.2), (-55.2, 54.4)])
    t = 1.1
    p.append(part(terrace, 0, t))
    # The broad steps down to Potsdamer Strasse, as one step at half height.
    p.append(part(s.box(50.8, 54.4, -18.5, 17.5), 0, 0.5))
    # The walls of the sculpture garden, level with the terrace: north, west and south.
    p.append(part(s.box(-76.2, -55.4, -40.0, -39.4), 0, t))
    p.append(part(s.box(-76.2, -75.6, -39.4, 53.8), 0, t))
    p.append(part(s.box(-76.2, -55.2, 53.8, 54.4), 0, t))
    # The glass hall, 50.4 m square and 8.4 m high.
    p.append(part(s.box(-25.2, 25.2, -25.2, 25.2), t, t + 8.4))
    # The roof plate, 64.8 m square, its top 10.4 m above the terrace.
    top = t + 8.4
    p.append(part(s.box(-32.4, 32.4, -32.4, 32.4), top, t + 10.4))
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
    ground = s.ring([(-76.2, -40.0), (-35.0, -39.8), (-34.9, -50.6), (53.9, -50.8), (54.6, -0.3), (54.2, 43.3),
                     (18.0, 43.4), (18.0, 54.2), (-76.2, 54.4)])
    return {'o': [ground], 'p': p, 'v': 240, 'g': mark}
