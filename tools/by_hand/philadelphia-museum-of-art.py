"""Philadelphia Museum of Art, main building on Fairmount (Horace Trumbauer with Zantzinger, Borie and Medary; plan and
massing Howell Lewis Shay, details Julian Abele; 1919 to 1928).

OpenStreetMap outlines the building well (a long main range with a central block and two wings that come forward
round the Court of Honor, a pavilion at the end of each) but gives it no heights. The outline is kept and the volumes
stand on it, as the photographs show them: the 1960s aerial view from over the Eakins Oval ("Aerial view of
Philadelphia Museum of Art - 01.jpg"), the drone view across the court ("PhiladelphiaMuseumOfArt2017.jpg") and the east
portico from the court ("Philadelphia Museum of Art 2016.jpg"), Wikimedia Commons. The central block carries one long
gabled roof from the eight-column east portico back to the rear projection; the main range has low hipped roofs of
glazed tile; each wing has a gabled roof running out to its end pavilion, whose ridge turns square to it, with a
four-column portico and pediment facing into the court (the north one carries Jennewein's Western Civilization).
No height is published: every height here is estimated from the photographs, scaled by the plan widths of the outline
and by people on the steps: main range to the cornice 22 m and its roof to 28 m; the portico columns about 19 m on a
3 m platform, the entablature to 27 m and the pediment to 34 m; the wing pavilions 23 m to the cornice and 30 m to
the ridge. `along` runs north-east along the main range, from the south wing to the north wing; `out` runs
south-east, from the rear (river) side towards the court and the Rocky Steps. The main range lies between out = -16
and 16, the wings reach out = 89.
"""


def draw(h):
    s = h.site(43.6, 39.96557, -75.18152)
    part = h.part
    outline = h.mapped['o']
    p = []
    # The main range, either side of the central block, with low hipped roofs.
    p.append(part(s.box(-51, 17.2, -16, 16.4), 0, 28.0, 6.0, 'hipped'))
    p.append(part(s.box(55, 122.2, -16, 16.4), 0, 28.0, 6.0, 'hipped'))
    # The central block, from the rear projection to the portico, under one long gabled roof.
    p.append(part(s.box(17.2, 54.9, -44.4, 16.4), 0, 27.0))
    p.append(part(s.box(17.2, 54.9, -44.4, 26.8), 27.0, 34.0, 7.0, 'gabled'))
    # The east portico: its platform, eight columns and the entablature they carry.
    p.append(part(s.box(17.2, 54.9, 16.4, 26.8), 0, 3.0))
    for i in range(8):
        p.append(part(s.circle(19.6 + i * 4.7, 25.2, 1.0, 12), 3.0, 22.0))
    p.append(part(s.box(17.2, 54.9, 16.4, 26.8), 22.0, 27.0))
    # The wings: a gabled range running out from the back of the main range to an end pavilion.
    for a0, a1 in ((-46.0, -17.7), (88.3, 117.0)):
        p.append(part(s.box(a0, a1, -16, 61.3), 0, 28.0, 6.0, 'gabled'))
    # The end pavilions, ridge square to the wing, each with a portico of four columns facing into the court.
    for a0, a1, ap, ac in ((-51.0, -17.7, -12.6, -14.0), (88.3, 121.7, 83.1, 84.5)):
        p.append(part(s.box(a0, a1, 61.3, 89.6), 0, 23.0))
        pa0, pa1 = (a1, ap) if ap > a1 else (ap, a0)
        p.append(part(s.box(pa0, pa1, 61.3, 89.6), 0, 6.0))
        for o in (65.5, 72.0, 78.5, 85.0):
            p.append(part(s.circle(ac, o, 0.9, 12), 6.0, 20.5))
        p.append(part(s.box(pa0, pa1, 61.3, 89.6), 20.5, 23.0))
        p.append(part(s.box(min(a0, ap), max(a1, ap), 61.3, 89.6), 23.0, 30.0, 7.0, 'gabled'))
    # Its mark: the east front from the court, the pedimented portico between the two wing pavilions.
    mark = ['.....#.....',
            '....###....',
            '#..#####..#',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the Rocky Steps and the Court of Honor: the camera looks north-west at the portico.
    return {'o': outline, 'p': p, 'v': 314, 'g': mark}
