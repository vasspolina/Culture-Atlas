"""Műcsarnok (Kunsthalle, Palace of Art), Dózsa György út 37, on the south-east side of Heroes' Square, Budapest
(Albert Schickedanz with Fülöp Herzog, 1895-1896, for the millennium; war damage repaired 1949-50, restored 1991-94).
The Museum of Fine Arts across the square is drawn on its own (museum-of-fine-arts-budapest-hungarian-national-gallery).

Sources: OpenStreetMap's outline (way 25216715, "Műcsarnok"), which matches the aerial view and is kept as the
footprint; an Esri World Imagery view from above; an oblique aerial photograph and five photographs on Wikimedia Commons
("Műcsarnok légifotó.jpg", "Palace of Art (Budapest) 20180824.jpg", "Palace of Art, Budapest (10890067785).jpg", "Hall
of Art, Budapest. South-west facade ... .JPG" for the rear portico, "Műcsarnok a Dózsa György út felől.jpg" for the long
side); the Hungarian Wikipedia article for the plan: a basilica with a strongly projecting six-column portico under a
pediment to the square. The plan read from these: a front block across the whole width with hipped roofs, the portico in
the middle; a tall glass-roofed nave running back, lower glass-roofed aisles either side; a cross block near the rear
with gables to the sides; the nave ending in a half-round apse with a low ambulatory round it; and a small four-column
portico on the axis at the far end. No heights are published: all are estimated from the photographs, scaled from the
portico's width on the outline (23 m): podium 1.8 m, columns to 12.5 m, entablature to 14.5 m, pediment to 19.5 m; the
front wings 13 m to the cornice, hipped roof to 15.5 m; nave 15 m with its glass roof to 20 m; aisles 10.5 m (12 m at
the ridge); the rear cross block 12 m, 15 m at the ridge; ambulatory 9 m; rear portico 2 m podium, columns to 10.5 m,
pediment to 15 m.

`along` runs down the building's axis from Heroes' Square, south-east (bearing 135), with along = 0 at the pin; `out`
runs square to it, to the south-west (towards Dózsa György út). The axis is at out = 1.5; the portico front at
along = -55.3, the rear portico's front at along = 54.7.
"""

def draw(h):
    s = h.site(135)
    part = h.part
    p = []
    ax = 1.5
    # The front block across the whole width, hipped, and the portico's roof running back from the pediment.
    p.append(part(s.box(-44.8, -31.2, -24.5, 27.0), 0, 15.5, 2.5, 'hipped'))
    p.append(part(s.box(-55.3, -44.8, ax - 11.5, ax + 11.5), 0, 1.8))                  # podium and steps
    p.append(part(s.box(-55.3, -44.8, ax - 11.5, ax + 11.5), 12.5, 14.5))              # entablature
    p.append(part(s.box(-55.3, -31.2, ax - 11.5, ax + 11.5), 14.5, 19.5, 5.0, 'gabled'))  # pediment, roof back
    for i in range(6):                                                                  # the six Corinthian columns
        o = ax - 10.0 + i * 4.0
        p.append(part(s.circle(-54.3, o, 0.75, 12), 1.8, 12.5))
    for o in (ax - 10.0, ax + 10.0):                                                    # the antae behind
        p.append(part(s.box(-46.3, -44.8, o - 0.75, o + 0.75), 1.8, 12.5))

    # The nave, glass-roofed, ending in a half-round apse; the aisles either side, lower, with glass roofs.
    p.append(part(s.box(-31.2, 27.0, ax - 9.5, ax + 9.5), 0, 20.0, 5.0, 'gabled'))
    p.append(part(s.circle(27.0, ax, 9.5, 24), 0, 20.0, 5.0, 'cone'))
    p.append(part(s.box(-31.2, 11.5, -19.3, ax - 9.5), 0, 12.0, 1.5, 'gabled'))
    p.append(part(s.box(-31.2, 11.5, ax + 9.5, 22.0), 0, 12.0, 1.5, 'gabled'))
    # The rear cross block, with a gable to each side.
    p.append(part(s.box(11.5, 27.0, -23.4, 26.7), 0, 15.0, 3.0, 'gabled'))
    # The ambulatory round the apse, its roof sloping in towards the nave.
    p.append(part(s.arc(27.0, ax, 9.5, 20.0, -90, 90), 0, 9.0))
    p.append(part(s.arc(27.0, ax, 9.5, 15.0, -90, 90), 9.0, 11.0))

    # The small portico at the far end: a block behind, four columns, its pediment facing south-east.
    p.append(part(s.box(43.5, 50.5, ax - 8.0, ax + 8.0), 0, 12.5))
    p.append(part(s.box(50.5, 54.7, ax - 7.5, ax + 7.5), 0, 2.0))
    p.append(part(s.box(50.5, 54.7, ax - 7.5, ax + 7.5), 10.5, 12.5))
    p.append(part(s.box(43.5, 54.7, ax - 8.0, ax + 8.0), 12.5, 15.0, 2.5, 'gabled'))
    for i in range(4):
        o = ax - 6.3 + i * 4.2
        p.append(part(s.circle(53.8, o, 0.65, 12), 2.0, 10.5))

    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(-44.7, 26.8), (-44.8, 12.9), (-55.2, 13.5), (-55.3, -9.4), (-44.7, -10.1), (-44.9, -24.2),
               (-31.2, -24.9), (-31.3, -19.3), (12.3, -19.3), (12.4, -23.4), (26.5, -22.6), (26.6, -18.2),
               (32.2, -17.6), (37.5, -14.7), (41.1, -11.6), (43.9, -7.9), (49.6, -8.1), (49.7, -5.0), (54.7, -5.0),
               (54.3, 10.5), (45.3, 10.2), (42.9, 15.9), (39.1, 19.2), (33.9, 21.9), (27.2, 23.2), (27.0, 26.7),
               (11.5, 26.3), (11.6, 22.6), (-32.1, 21.7), (-32.1, 26.9)]
    # Its mark: the pediment over the portico's columns, the low wings either side.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '.#########.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # The portico faces Heroes' Square to the north-west: the camera looks south-east at it.
    return {'o': [s.ring(outline)], 'p': p, 'v': 135, 'g': mark}
