"""Museum of Fine Arts (Szépművészeti Múzeum), Dózsa György út 41, on the north-west side of Heroes' Square, Budapest
(Albert Schickedanz and Fülöp Herzog, 1900-1906). The record joins it with the Hungarian National Gallery, which is part
of the same institution but stands in Buda Castle; the pin is on the Heroes' Square building, which is the one drawn.

Sources: OpenStreetMap's outline (way 25216718, "Szépművészeti múzeum"), which matches the aerial view and is kept as the
footprint; an Esri World Imagery view from above, read against that outline (the roofs there lean about 7 m to the
north-west, corrected); two photographs from Heroes' Square (Wikimedia Commons, "Museum of fine arts, Heroes' square,
Budapest.jpg" and "Budapest XIV., Heroes' Square, Museum Fine Arts (10890256794).jpg"); the Hungarian Wikipedia article
for the plan: a neoclassical front block (the central portico of eight columns, a pedimented corner pavilion each side,
low colonnades between), and a neo-Renaissance rear block of two-storey top-lit gallery wings round two glazed courts,
with the tall covered court in the middle. No heights are published: all are estimated from the photographs, scaled from
the portico's known width (30 m on the outline): podium 3.3 m, columns about 14 m, entablature to 20 m, pediment to 25 m;
corner pavilions to 13.5 m at the eaves, 17.5 m at the pediment; colonnades about 11 m; the gallery wings 22 m to the
balustrade with glass roofs above; the central rear block about 27 m with its hipped roof to 31 m.

`along` runs with the front, north-east (bearing 52.6), from the corner on Dózsa György út towards the City Park; `out`
runs square to it towards Heroes' Square, so the front is at out = 3.8 to 9.7 and the portico steps reach out = 18.2.
The building's axis is at about along = -19.5.
"""


def draw(h):
    s = h.site(52.6)
    part = h.part
    p = []
    # The rear block: two gallery wings to the balustrade, each round a court under a hipped glass roof with a lantern.
    p.append(part(s.box(-82.8, -33.0, -90.6, -34.5), 0, 22.0))
    p.append(part(s.box(-3.0, 46.4, -90.6, -34.2), 0, 22.0))
    p.append(part(s.box(-75.0, -36.0, -83.0, -49.0), 22.0, 25.5, 3.5, 'hipped'))
    p.append(part(s.box(-2.5, 36.5, -83.0, -49.0), 22.0, 25.5, 3.5, 'hipped'))
    p.append(part(s.box(-62.0, -37.0, -72.0, -64.0), 24.5, 26.5, 1.2, 'gabled'))
    p.append(part(s.box(-1.5, 23.5, -72.0, -64.0), 24.5, 26.5, 1.2, 'gabled'))
    # The covered court in the middle, taller than the wings, its hipped roof running back from the front block.
    p.append(part(s.box(-33.0, -3.0, -94.1, -40.0), 0, 31.0, 4.0, 'hipped'))

    # The front block. Behind the portico, the central hall under one long roof that ends in the pediment.
    p.append(part(s.box(-34.8, -4.6, -40.0, 4.4), 0, 20.0))
    p.append(part(s.box(-34.8, -4.6, 4.4, 18.2), 0, 3.3))                  # the podium and steps
    p.append(part(s.box(-34.8, -4.6, 4.4, 18.2), 17.0, 20.0))              # the entablature over the columns
    p.append(part(s.box(-34.8, -4.6, -40.0, 18.2), 20.0, 25.0, 5.0, 'gabled'))
    for i in range(8):                                                     # the eight Corinthian columns
        a = -33.4 + i * (28.0 / 7)
        p.append(part(s.circle(a, 16.6, 0.8, 12), 3.3, 17.0))
    # A row of four columns each side of the porch, back to the hall.
    for o in (8.0, 12.3):
        for a in (-33.4, -6.0):
            p.append(part(s.circle(a, o, 0.8, 12), 3.3, 17.0))

    # The corner pavilions: small temples with a pediment to the square, and their links back to the rear block.
    p.append(part(s.box(-73.0, -55.6, -24.2, 9.7), 0, 17.5, 4.0, 'gabled'))
    p.append(part(s.box(14.7, 32.1, -24.9, 7.8), 0, 17.5, 4.0, 'gabled'))
    p.append(part(s.box(-69.4, -55.6, -34.5, -24.2), 0, 15.0))
    p.append(part(s.box(14.7, 29.4, -34.2, -24.9), 0, 15.0))
    # The colonnades between pavilion and portico, glass-roofed, and the parts round the two light wells behind them.
    p.append(part(s.box(-55.6, -34.8, -17.0, 3.8), 0, 11.0))
    p.append(part(s.box(-4.6, 14.7, -17.0, 4.4), 0, 11.0))
    p.append(part(s.box(-55.6, -49.0, -34.5, -17.0), 0, 15.0))
    p.append(part(s.box(-37.0, -34.8, -34.5, -17.0), 0, 15.0))
    p.append(part(s.box(-49.0, -37.0, -34.5, -31.0), 0, 15.0))
    p.append(part(s.box(-4.6, -1.5, -34.5, -17.0), 0, 15.0))
    p.append(part(s.box(10.5, 14.7, -34.5, -17.0), 0, 15.0))
    p.append(part(s.box(-1.5, 10.5, -34.5, -31.0), 0, 15.0))

    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(-82.8, -90.6), (-71.4, -90.6), (-71.3, -88.4), (-30.5, -88.4), (-30.5, -94.1), (-0.8, -94.1),
               (-0.9, -88.4), (35.2, -88.4), (35.2, -90.5), (46.4, -90.5), (46.4, -34.2), (29.4, -34.2), (29.4, -24.9),
               (32.1, -24.9), (32.1, 7.8), (14.7, 7.8), (14.6, 4.4), (-4.6, 4.4), (-4.6, 18.2), (-34.8, 18.2),
               (-34.8, 3.9), (-55.6, 3.8), (-55.6, 9.7), (-73.0, 9.7), (-73.0, -24.2), (-69.4, -24.2), (-69.3, -34.5),
               (-82.8, -34.5)]
    # Its mark: the portico's pediment and columns, the wings low either side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The front faces Heroes' Square to the south-east: the camera looks north-west at the portico.
    return {'o': [s.ring(outline)], 'p': p, 'v': 323, 'g': mark}
