"""Hungarian State Opera House, Andrássy út 22, Budapest (Miklós Ybl, 1875 to 1884; restored to 2022).

Position and plan: OpenStreetMap way 24000390 and the three carriage porches (ways 1345994568 to 1345994570). The satellite
view (Esri World Imagery) fits them and gives the roofs. Photographs seen (Wikimedia Commons): "Budapest Opera front
view.jpg" (the front), "Andrássy Straße 22, O, 2021 Terézváros.jpg" (the front from the east, under scaffolding), "Budapest,
view from the St. Stephen's Basilica to the Hungarian State Opera House.jpg" (the south-west side and all the roofs).

Measured on the map: the plan and the porches. Estimated: every height. The front's cornice, 19.5 m, comes from the people and
doors in the front view; the rest is scaled from the building's 108 m length in the view from the Basilica: main eaves 28 m,
flat top of the great roof 37 m, its two lanterns 43 m. OpenStreetMap gives 50.7 m, citing Wikipedia; the photographs do not
bear that out above the street, so it is not used.

`along` runs south-east (bearing 139.25), from the back of the stage to Andrássy út; `out` runs south-west, to Hajós utca.
"""


def draw(h):
    s = h.site(139.25)
    part, box = h.part, s.box
    p = []
    # The body of the house, at the height of its side wings.
    p.append(part(box(-47, 46, -24.8, 24.7), 0, 19.5))
    # The stage and auditorium under one great curved roof with a flat top.
    p.append(part(box(-37, 27, -15.5, 15.5), 19.5, 28.0))
    for i, (e, w, z) in enumerate(((0.6, 14.9, 30.2), (2.0, 13.5, 32.4), (4.0, 11.6, 34.4), (6.6, 9.4, 36.0), (8.6, 7.6, 37.0))):
        z0 = (28.0, 30.2, 32.4, 34.4, 36.0)[i]
        p.append(part(box(-37 + e, 27 - e * 1.4, -w, w), z0, z))
    for a in (-24, 5):
        p.append(part(s.circle(a, 0, 2.0, 12), 37.0, 39.8))
        p.append(part(s.circle(a, 0, 2.3, 12), 39.8, 43.0, 3.2, 'dome'))
    # The cross pieces on both sides, with their own low roofs.
    for o0, o1 in ((-23.5, -15.5), (15.5, 23.5)):
        p.append(part(box(-14, 8, o0, o1), 19.5, 25.0, 3.5, 'hipped'))
    # The back of the house.
    p.append(part(box(-48.6, -37, -16.5, 15.2), 0, 27.0, 6.0, 'hipped'))
    for o0, o1 in ((-27.1, -17), (17, 26.1)):
        p.append(part(box(-43.4, -34.6, o0, o1), 0, 22.5, 2.5, 'hipped'))
    # The front: the middle standing forward, its balustrade, the attic and roof over the great staircase.
    p.append(part(box(46, 59.7, -15.4, 15.4), 0, 19.5))
    p.append(part(box(58.8, 59.7, -15.4, 15.4), 19.5, 21.0))
    for o0, o1 in ((-15.4, -14.5), (14.5, 15.4)):
        p.append(part(box(46, 58.8, o0, o1), 19.5, 21.0))
    p.append(part(box(29, 52, -12.2, 12.2), 19.5, 24.5))
    p.append(part(box(30, 51, -11.4, 11.4), 24.5, 29.0, 4.5, 'mansard'))
    p.append(part(box(35, 46, -5, 5), 29.0, 29.8))
    # The corner pavilions either side of it.
    for o0, o1 in ((-26.9, -15.4), (15.4, 25.9)):
        p.append(part(box(33.8, 42.8, o0, o1), 0, 19.5))
        p.append(part(box(32, 46, max(o0, -24.8), min(o1, 24.7)), 19.5, 21.0))
        p.append(part(box(34, 43, o0 + 2.5, o1 - 2.5), 21.0, 23.8, 2.0, 'mansard'))
    # The carriage porch on Andrássy út, with its balustraded terrace, and the porches in the side streets.
    p.append(part(box(59.7, 64.7, -8.4, 7.3), 0, 7.6))
    p.append(part(box(63.9, 64.7, -8.4, 7.3), 7.6, 8.7))
    p.append(part(box(-7.3, 6.5, -30.2, -24.8), 0, 6.5))
    p.append(part(box(-7.4, 6.4, 24.8, 29.1), 0, 6.5))
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#']
    o = [s.ring([(-48.6, -16.5), (-46.9, -16.5), (-46.9, -24.9), (-43.2, -27.1), (-34.6, -27.1), (-34.6, -24.8), (-7.3, -24.8), (-7.3, -30.2), (6.6, -30.2),
                 (6.5, -24.8), (34.2, -24.7), (34.2, -26.9), (42.4, -26.9), (46.1, -24.8), (46.1, -15.4), (59.7, -15.4), (59.7, -8.4), (64.7, -8.4), (64.7, 7.3),
                 (59.7, 7.3), (59.6, 15.4), (46, 15.4), (46, 24.6), (43, 25.9), (33.6, 25.9), (33.6, 24.9), (6.4, 24.8), (6.4, 29.1), (-7.4, 29.1),
                 (-7.4, 24.8), (-33.6, 24.7), (-33.6, 26.1), (-43.5, 26.1), (-47, 24.2), (-47, 15.2), (-48.6, 15.2)])]
    # Seen from Andrássy út, looking north-west at the front.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
