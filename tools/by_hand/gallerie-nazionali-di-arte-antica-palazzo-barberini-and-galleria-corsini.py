"""Palazzo Barberini, Rome (Carlo Maderno, then Gian Lorenzo Bernini with Francesco Borromini, 1625 to 1633).

The record is the Gallerie Nazionali di Arte Antica, which has two seats; the pin stands on Palazzo Barberini, the main
one, so that is the building drawn here (Galleria Corsini, in Trastevere, is not). OpenStreetMap maps the palace as one
outline (relation 2716050, named Palazzo Barberini, with the light well of Bernini's square staircase as a hole) but with
no heights. The outline matches the aerial view (Esri World Imagery) and is kept as it is.

The plan is Maderno's H: the Sforza wing along Via Barberini (its long side faced the piazza), a parallel south wing, and
between them the central block with its two-storey salone, set back behind a cour d'honneur that opens west-south-west
towards the gate on Via delle Quattro Fontane. The central block's seven bays of arcaded windows in three tiers rise
above the cornice of the flanking bays (Wikimedia Commons, Palazzo_Barberini_-_esterno.jpg, seen from the court). No
heights are published; these are estimated from that photograph, scaled by the seven-bay front (about 32 m on the
outline): the seven-bay front about 20.5 m to its cornice, the wings and the rest of the central block about 17.5 m,
all under low hipped tiled roofs (the aerial view). The block where the Sforza wing meets Via Barberini and the long
strip east along that street (both in the mapped outline) are estimated at 19 m and 16 m.

`along` runs north-north-west (bearing 334.7) along the court front, from the south wing to the Sforza wing; `out` runs
east-north-east, from the court into the palace and on to the garden. The court front stands at out = -36.
"""


def draw(h):
    s = h.site(334.7)
    part = h.part
    outer = [s.at(a, o) for a, o in (
        (17.7, 80.7), (17.7, 46.9), (2.7, 46.9), (2.7, 40.9), (15.1, 40.9), (15.1, 39.7), (16.9, 39.7), (16.9, 5.6),
        (2.8, 5.5), (2.8, 21.6), (-3.1, 21.5), (-3.2, 17.8), (-10.6, 18.0), (-10.6, 21.5), (-16.6, 21.6), (-16.9, 4.4),
        (-32.6, 4.5), (-32.4, 14.6), (-48.1, 14.6), (-48.1, -7.5), (-52.4, -7.5), (-52.4, -21.3), (-50.9, -21.3),
        (-50.9, -51.6), (-28.5, -51.6), (-28.5, -36.0), (8.3, -36.0), (8.3, -33.5), (17.1, -33.5), (17.1, -51.8),
        (39.2, -51.8), (39.2, 33.5), (32.2, 33.5), (32.2, 37.1), (49.2, 36.6), (49.5, 56.2), (31.9, 57.0), (31.9, 75.9),
        (30.1, 87.3), (26.6, 101.8), (14.6, 97.8), (16.6, 85.4))]
    outer.append(outer[0])
    well = s.box(4.9, 13.5, -25.5, -18.3)
    outline = [outer, well]
    p = []
    W, R = 17.5, 4.0        # wall and roof of the wings and the body of the central block

    # The south wing (Borromini's oval staircase), and its back part towards the garden.
    p.append(part(s.box(-50.9, -28.5, -51.6, -7.5), 0, W + R, R, 'hipped'))
    p.append(part(s.box(-48.1, -32.6, -7.5, 14.6), 0, W + R, R, 'hipped'))
    p.append(part(s.box(-52.4, -50.9, -21.3, -7.5), 0, W))
    # The Sforza wing (Bernini's square staircase), 85 m along Via Barberini.
    p.append(part(s.box(17.1, 39.2, -51.8, 33.5), 0, W + R, R, 'hipped'))
    # The central block, and on its front the seven bays that stand above the rest.
    p.append(part(s.box(-28.5, 17.1, -36.0, 5.0), 0, W + R, R, 'hipped'))
    p.append(part(s.box(-26.1, 5.9, -36.0, -18.0), 0, 24.0, 3.5, 'hipped'))
    # Behind it, towards the garden.
    p.append(part(s.box(-16.6, 2.8, 4.5, 21.5), 0, W + 3.0, 3.0, 'hipped'))
    p.append(part(s.box(2.7, 16.9, 39.7, 46.9), 0, 15.0))
    # The block on Via Barberini where the Sforza wing ends, and the long strip east along the street.
    p.append(part(s.box(31.9, 49.3, 33.5, 56.6), 0, 23.0, 4.0, 'hipped'))
    p.append(part(s.ring([(16.9, 33.5), (32.2, 33.5), (32.2, 37.1), (31.9, 37.1), (31.9, 75.9), (30.1, 87.3),
                          (26.6, 101.8), (14.6, 97.8), (16.6, 85.4), (17.7, 80.7), (17.7, 46.9), (16.9, 46.9)]), 0, 16.0))

    # Its mark: the seven-bay front in three tiers of arches, above the lower wings either side of the court.
    mark = ['..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the court, looking east-north-east at the seven-bay front.
    return {'o': outline, 'p': p, 'v': 65, 'g': mark}
