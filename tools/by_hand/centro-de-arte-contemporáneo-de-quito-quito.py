"""Centro de Arte Contemporaneo de Quito, the former Military Hospital (antiguo Hospital Militar) on the San Juan hill,
calles Montevideo y Luis Davila, Quito. Built from 1900 (commissioned under Eloy Alfaro, first as the Vicente
Rocafuerte tuberculosis sanatorium paid for by the Junta de Beneficencia Olmedo of Guayaquil; sources give 1900 to
1913), used as an engineers' barracks from 1910 and then as the Army hospital; restored and opened as the
contemporary art centre in 2008 to 2011. An Andean neoclassical building: white stuccoed walls on a stone base.

Plan, read from Esri World Imagery (zoom 19, which lines up with the mapped streets round it): a spine of tile-roofed
two-storey wings running north-west to south-east, from a near-square block with a glazed court at the north-west end
(about 43 by 31 m) to a cross-roofed junction at the south-east; a long wing from that block north-east to the north
fan and another south-south-west along the car park. Two fans open to the east and south-east onto the round plaza:
the north fan is a curved two-storey corridor with five radial pavilions under red-tile hipped roofs and open light
courts between them; the south fan has six radial halls whose courts are roofed in glass, with a pale flat roof
between them and the south-west wing. Both fans are closed on the street by a one-storey white arcade of round arches
with a balustrade and a glazed barrel vault behind it, broken by taller two-storey blocks at the pavilion ends
(Wikimedia Commons, "(Old Military Hospital in the Historic Center of Quito) pic. 01" to "06": the arcade and its
glass vault, the outer front seen from the plaza fountain, the vaulted entrance hall, the window bays).

OpenStreetMap relation 2781513 ("Centro de Arte Contemporaneo de Quito") maps the building as one multipolygon with
twelve courts, but its outline is loose (up to 10 to 15 m outside the walls on the east) and carries no height; the
plan here is traced from the imagery instead. No dimension or height is published: every figure is an estimate from
the imagery (0.3 m to the pixel) and the photographs (storeys of about 5 m): spine wings 11 m to the eaves, roofs to
14.5 m, the junction to 16 m; north pavilions 9.5 m, roofs to 12.5 m; the end blocks 12 m; the arcade 7 m with its
glass vault to 8.5 m; the south halls 10 m with glazed ridges to 11.5 m, their glass-roofed courts 7.5 m; the pale
flat block 9 m. The ground falls to the east; the model stands on one level.

`along` runs east and `out` south, in metres from the record's pin, which sits on the junction of the spine and the
two fans (on the building).
"""

A = [(-65.1, -16.1), (-42.7, -52.5), (-17.3, -35.5), (-39.7, 1.3)]           # north-west block, glazed court
B = [(-19.2, -33.9), (14.6, -63.2), (9.3, -69.3), (-24.4, -40.0)]           # wing to the north fan
C = [(-27.9, -10.5), (-3.4, 8.3), (2.8, 0.2), (-21.7, -18.6)]               # spine to the junction
D = [(-43.2, -5.1), (-64.7, 37.9), (-53.5, 43.5), (-32.0, 0.5)]             # south-south-west wing
E = [(-4.8, 1.3), (1.5, -3.5), (7.2, 4.2), (0.6, 9.3)]                      # the cross-roofed junction
SPINE = [(10.5, -57.9), (25.1, -57.3), (23.0, -42.9), (19.4, -25.0), (14.0, -5.6), (0.0, -8.6), (3.6, -25.0),
         (7.5, -42.9)]                                                       # the north fan's curved corridor
PAVILIONS = [
    [(12.5, -69.2), (52.8, -68.3), (52.3, -57.3), (12.5, -57.9)],
    [(23.9, -48.9), (50.8, -48.9), (49.6, -40.0), (23.3, -40.8)],
    [(20.0, -33.4), (47.5, -33.1), (46.0, -24.4), (19.1, -25.0)],
    [(14.9, -18.2), (43.3, -17.0), (40.3, -8.6), (13.7, -10.7)],
    [(8.7, -4.1), (38.5, 1.0), (35.5, 11.4), (6.6, 4.8)]]
ARCADE_N = [(58.2, -66.8), (58.2, -48.9), (54.9, -40.0), (52.3, -25.0), (47.5, -9.2), (42.4, 2.7), (39.4, 10.8),
            (35.5, 11.4), (38.5, 3.3), (43.6, -8.6), (48.4, -24.4), (51.1, -39.4), (54.3, -48.3), (54.3, -66.8)]
FAN_S = [(4.2, 8.7), (-8.4, 15.3), (-20.3, 25.7), (-30.8, 37.7), (-40.6, 49.6), (-57.6, 41.3), (-36.7, 78.6),
         (-17.9, 76.5), (-13.4, 71.4), (1.5, 59.2), (15.5, 48.7), (30.5, 27.5)]  # the glass-roofed courts
PALE = [(-47.2, 37.1), (-37.6, -1.1), (-27.8, -5.6), (-0.9, 10.2), (-12.8, 19.2), (-24.8, 31.1), (-35.2, 43.1),
        (-44.2, 49.0)]                                                       # the pale flat roof
HALLS = [
    [(-5.7, 17.9), (23.0, 36.2), (26.5, 30.6), (-2.2, 12.3)],
    [(-15.0, 23.4), (12.5, 44.2), (16.5, 38.9), (-11.0, 18.1)],
    [(-24.2, 28.8), (2.0, 52.2), (6.4, 47.3), (-19.9, 23.9)],
    [(-33.5, 34.3), (-8.4, 60.2), (-3.7, 55.6), (-28.7, 29.7)],
    [(-42.7, 39.7), (-18.8, 68.2), (-13.8, 63.9), (-37.6, 35.5)],
    [(-51.9, 45.2), (-29.2, 76.1), (-23.9, 72.3), (-46.6, 41.3)]]
ARCADE_S = [(31.9, 25.7), (16.1, 49.6), (2.1, 60.4), (-12.8, 72.6), (-17.9, 77.7), (-20.9, 74.7), (-15.8, 69.3),
            (-0.9, 57.1), (13.1, 46.6), (28.4, 24.5)]
OUTLINE = [(-42.7, -52.5), (-23.3, -39.7), (11.3, -69.8), (52.8, -68.6), (58.2, -66.8), (58.2, -48.9), (54.9, -40.0),
           (52.3, -25.0), (47.5, -9.2), (42.4, 2.7), (39.4, 11.4), (31.9, 25.7), (16.1, 49.6), (2.1, 60.4),
           (-12.8, 72.6), (-17.9, 77.7), (-36.7, 79.5), (-62.1, 41.9), (-49.3, 2.4), (-65.1, -16.1)]


def end(q, f=0.82):
    """The outer end of a radial bar [inner a, outer b, outer c, inner d]: the part beyond f of its length."""
    a, b, c, d = q
    p = lambda u, v: (u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f)
    return [p(a, b), b, c, p(d, c)]


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    # The spine: two-storey wings under tile hipped roofs.
    for q in (A, B, C, D):
        p.append(part(s.ring(q), 0, 14.5, 3.5, 'hipped'))
    p.append(part(s.ring(E), 0, 16.0, 4.0, 'pyramidal'))
    # The north fan: curved corridor, five radial pavilions with tile roofs, taller end blocks on the street.
    p.append(part(s.ring(SPINE), 0, 13.0, 3.0, 'hipped'))
    for q in PAVILIONS:
        p.append(part(s.ring(q), 0, 12.5, 3.0, 'hipped'))
        p.append(part(s.ring(end(q)), 0, 12.0))
    # The south fan: glass-roofed courts, six halls with glazed ridges, the pale flat block, end blocks.
    p.append(part(s.ring(FAN_S), 0, 7.5))
    p.append(part(s.ring(PALE), 0, 9.0))
    for q in HALLS:
        p.append(part(s.ring(q), 0, 11.5, 1.5, 'gabled'))
        p.append(part(s.ring(end(q, 0.86)), 0, 12.0))
    # The white arcades along both fans, with their glazed barrel vaults.
    for q in (ARCADE_N, ARCADE_S):
        p.append(part(s.ring(q), 0, 7.0))
        p.append(part(s.ring(q), 7.0, 8.5, 1.5, 'round'))
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 290,   # looking west-north-west from the plaza: the arcaded fronts of both fans and the spine behind
        'g': [
            '...........',
            '...........',
            '...........',
            '..##..##...',
            '.####.####.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '...........',
        ],
    }
