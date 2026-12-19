"""Teatro Real, Madrid (Antonio Lopez Aguado, begun 1818, opened 1850; stage house raised by Antonio Florez and Pedro
Muguruza in the 1920s; rebuilt as an opera house by Jose Manuel Gonzalez Valcarcel and Francisco Rodriguez de
Partearroyo, 1990 to 1997).

An irregular hexagon between the Plaza de Oriente (west, the main facade, facing the Royal Palace) and the Plaza de
Isabel II (east, the public entrance), about 113 m long and 72 m across: a short west face with a terrace over its
ground-floor arcade, two long sides, a 42 m east face with chamfered corners. All round, the perimeter block stands to
its cornice under a curved zinc roof that rises to a flat roof over the core; out of the middle rises the stage house,
a tall block with a pediment at each end (east and west) and a long lantern (the 'caseton') on its ridge.

OpenStreetMap maps the outline and the stage house well (checked against Esri World Imagery at zoom 19: the corners
agree to 2 m, allowing for the lean of the tall roofs), so the outline and the stage house's corners are kept; but it
stands the stage house at 40 m and the perimeter at 27 to 30 m. Heights here: published, 77 m from the water table
(about 20 m down) to the top of the lantern, and the highest grid 41 m above the stage (Tribuna Complutense); so the
lantern's top about 57 m. Estimated from the photographs (Wikimedia Commons: the east front from the Plaza de Isabel
II, the west front from the Plaza de Oriente, an aerial view from the east-north-east showing the stage house over
the curved roof, scaled by the stage house's 39 m width): perimeter cornice 25 m (four storeys and the colonnaded
attic), curved roof rising to 31.5 m, stage house walls 45 m, pediment ridge 54.5 m, lantern 52.5 to 57 m; the west
terrace 7 m. The ground falls from the Plaza de Oriente to the Plaza de Isabel II by a few metres; that is not drawn.

`along` runs east, from the Plaza de Oriente front (about -57) to the Plaza de Isabel II front (about 56); `out` runs
south. The origin is near the pin, in the auditorium.
"""

OUTLINE = [[[-3.710356, 40.417885], [-3.709954, 40.418001], [-3.709947, 40.418063], [-3.70994, 40.418063],
            [-3.709913, 40.418328], [-3.70992, 40.418328], [-3.709916, 40.418378], [-3.7103, 40.418534],
            [-3.71124, 40.418416], [-3.711229, 40.418307], [-3.711232, 40.418238], [-3.711253, 40.418128],
            [-3.710356, 40.417885]]]


def draw(h):
    s = h.site(90, 40.41822, -3.71058)
    part = h.part
    p = []

    # The perimeter block, west front to east front, and the curved zinc roof over it, drawn as three steps that
    # close in toward the flat roof over the core (corner by corner from the outer wall to the core's edge), each
    # step's top on a quarter round 6.5 m high, steep at the cornice and flat at the core.
    outer = [(-49.9, -22.8), (23.7, -35.0), (56.3, -17.6), (53.6, 24.0), (19.0, 37.3), (-51.3, 12.2)]
    inner = [(-43.4, -16.5), (17.5, -25.3), (40.3, -15.7), (37.9, 19.6), (16.0, 26.6), (-44.2, 5.6)]

    def between(t):
        return s.ring([(a0 + (a1 - a0) * t, o0 + (o1 - o0) * t) for (a0, o0), (a1, o1) in zip(outer, inner)])
    p.append(part(s.ring(outer), 0, 25))
    steps = (0.04, 0.15, 0.3, 0.5, 0.75, 1.0)
    base = 25
    for t, t_next in zip(steps, steps[1:]):
        top = round(25 + 6.5 * (1 - (1 - t_next) ** 2) ** 0.5, 1)
        p.append(part(between(t), base, top))
        base = top

    # The terrace over the ground-floor arcade on the Plaza de Oriente.
    p.append(part(s.ring([(-55.9, -21.8), (-49.9, -22.8), (-49.2, -13.1), (-49.5, -1.8), (-51.3, 12.2),
                          (-57.0, 10.2), (-55.3, -2.0), (-55.0, -9.7)]), 0, 7))

    # The stage house: 39 m across, its ridge running east and west between the two pediments.
    fly = s.ring([(-3.2, -22.5), (22.9, -20.5), (19.8, 18.0), (-6.3, 15.9)])
    p.append([[fly], 0, 54.5, 9.5, 'gabled', None, 1])
    # The lantern along its ridge.
    p.append(part(s.ring([(-1.2, -6.3), (18.4, -4.8), (17.7, 2.0), (-1.9, 0.4)]), 52.5, 57))

    # Its mark: the stage house's pediment over the long front, the colonnaded attic and the arcade.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    # Seen from the Plaza de Oriente, looking east at the main facade with the stage house behind.
    return {'o': OUTLINE, 'p': p, 'v': 90, 'g': mark}
