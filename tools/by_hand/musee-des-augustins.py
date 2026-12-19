"""Musee des Augustins, Toulouse: the former convent of the Augustinian friars (cloister from 1341 and 1396, church 14th
and 15th centuries, octagonal bell tower about 1340, cut down by a storey and a half after lightning in 1550), the
west wing rebuilt as the museum's galleries by Viollet-le-Duc and his pupil Denis Darcy, 1873 to 1901, and the new
south wing and entrance on the rue de Metz by Aires Mateus, built 2024 to 2025 (museum reopened 19 December 2025).

OpenStreetMap maps the church (height 28.6 m, roof 4.2 m), the convent ranges as one plain block round the two
cloisters, the new entrance wing and a small apse on the east range, with no heights for any but the church. The
plan positions here are all taken from those outlines (the outline below is their union, with the great cloister's
garden and the small cloister's court as holes). The massing was read from photographs on Wikimedia Commons (the
great cloister looking north-east to the church's south side, the east range and the bell tower; the tower from the
rue des Arts and from the rue Antonin-Mercie; the Darcy wing from the corner of the rue de Metz and the rue
d'Alsace-Lorraine), the reopening press kit's photograph of the new white stone entrance beside the Darcy wing, and
satellite imagery (the Darcy wing's long glazed roof, the white flat roof of the new wing).

Published: church height 28.6 m and roof 4.2 m (OpenStreetMap); the cloister walks 44 m long and 5 m wide; the Darcy
wing's first-floor galleries lit by glass roofs 11 m above their floor; the new wing's 222 m2. Estimated from the
photographs: the church's eaves 24.4 m with chapels between the buttresses at 12 m on both sides; the bell tower about
34.5 m (square base to 20 m, an octagonal storey with its arched frieze to 25 m, the belfry with its mitred openings to
30.5 m, the open top storey to 33 m, a low tiled roof); the cloister walks 6 m; the east range 14 m to the eaves; the
Darcy corner pavilion 21 m to its cornice, the gallery wing 16 m with its glass roof to 18.5 m, its north pavilion
under a hipped tiled roof 20 m; the small cloister's ranges 15 m; the new wing 9.5 m.

`along` runs east (bearing 84), with the church's south wall, from the rue d'Alsace-Lorraine (along = -44 to -51) to
the rue des Arts (along = 48); `out` runs south, from the church's north wall (out = -58) to the rue de Metz
(out = 38). The origin is the record's pin, which stands in the great cloister's garden.
"""

EAVES = 24.4         # the church's walls
CHAPELS = 12.0       # the chapels between its buttresses
WALK = 6.0           # the cloister walks' roofs


def draw(h):
    s = h.site(84, 43.60094, 1.44634)
    part = h.part
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def west(o):
        # the rue d'Alsace-Lorraine front of the northern ranges, which runs a little askew
        return -41.3 + (o + 57.1) * (-3.5 / 34.2)

    # The church: the nave under its long tiled roof, and the lower chapels between the buttresses on both sides.
    box(-19.1, 48.1, -55.0, -38.0, 0, EAVES + 4.2, 4.2, 'hipped')
    add([(-19.2, -57.4), (-16.5, -57.6), (8.9, -57.7), (28.2, -58.7), (44.8, -59.3), (46.5, -58.8), (48.3, -57.8),
         (48.2, -55.0), (-19.1, -55.0)], 0, CHAPELS)
    add([(-19.0, -38.0), (47.9, -38.0), (47.7, -36.5), (44.2, -36.5), (44.0, -33.9), (-18.9, -33.5)], 0, CHAPELS)
    # The bell tower by the choir, on the cloister side: a square base with cut corners, then three octagonal storeys
    # and a low roof.
    ta, to = 36.4, -29.0
    add([(ta - 4.0, to - 3.2), (ta - 3.2, to - 4.0), (ta + 3.2, to - 4.0), (ta + 4.0, to - 3.2), (ta + 4.0, to + 3.2),
         (ta + 3.2, to + 4.0), (ta - 3.2, to + 4.0), (ta - 4.0, to + 3.2)], 0, 20.0)
    p.append(part(s.circle(ta, to, 4.1, 8), 20.0, 25.0))
    p.append(part(s.circle(ta, to, 3.8, 8), 25.0, 30.5))
    p.append(part(s.circle(ta, to, 3.9, 8), 30.5, 33.0))
    p.append(part(s.circle(ta, to, 4.4, 8), 33.0, 34.5, 1.5, 'pyramidal'))

    # The great cloister's four walks round the garden (along -19 to 13.5, out -27 to 6).
    box(-24.0, -19.0, -33.5, 12.5, 0, WALK)
    box(-19.0, 13.5, -33.5, -27.0, 0, WALK)
    box(-19.0, 14.5, 6.0, 12.4, 0, WALK)
    box(13.0, 18.0, -27.0, 12.4, 0, WALK)
    # The east range above and behind the east walk (chapter house, chapels, the sacristy by the tower), and its
    # south-east end.
    box(18.0, 32.2, -24.0, 12.4, 0, 17.5, 3.5, 'hipped')
    add([(14.5, 12.4), (31.3, 12.4), (31.2, 22.6), (19.0, 22.6), (19.0, 20.5), (14.8, 20.5)], 0, 13.0, 3.0, 'hipped')
    add([(33.4, -17.1), (38.1, -16.8), (39.5, -14.9), (39.4, -11.9), (38.1, -10.1), (36.4, -9.8), (33.5, -10.1),
         (32.2, -11.4), (32.3, -15.9)], 0, 8.8, 1.3, 'hipped')
    add([(31.5, 6.3), (36.2, 6.5), (38.6, 8.6), (38.6, 10.8), (37.9, 12.4), (31.3, 12.4)], 0, 8.0)
    # The new south wing and entrance (Aires Mateus), white stone, against the south walk.
    add([(14.8, 20.5), (6.0, 20.3), (-17.6, 19.8), (-17.4, 12.5), (-3.0, 12.4), (14.5, 12.4)], 0, 9.5)

    # The small cloister's ranges round their court, north-west of the church; the west one is the north pavilion of
    # the Darcy front, under a hipped tiled roof.
    box(west(-50.6) + 0.3, -19.1, -57.3, -50.6, 0, 15.0, 3.0, 'hipped')
    add([(west(-50.6), -50.6), (-35.3, -50.6), (-35.3, -22.8), (-44.8, -22.9)], 0, 20.0, 3.5, 'hipped')
    box(-35.3, -24.0, -38.5, -22.8, 0, 15.0, 3.0, 'hipped')
    box(-24.9, -19.0, -50.6, -33.5, 0, 15.0, 3.0, 'hipped')
    # The Darcy wing on the rue d'Alsace-Lorraine: the long gallery block with its glass roof down the middle, and the
    # tall pavilion at the corner of the rue de Metz.
    add([(-43.3, -22.7), (-24.0, -22.7), (-24.0, 27.0), (-48.5, 27.0)], 0, 16.0)
    add([(-39.5, -19.5), (-31.0, -19.5), (-31.0, 24.5), (-44.0, 24.5)], 16.0, 18.5, 2.5, 'gabled')
    add([(-50.5, 27.0), (-28.7, 27.0), (-29.0, 34.5), (-29.3, 37.9), (-40.3, 37.9), (-50.1, 37.3), (-51.1, 34.9)],
        0, 22.5, 1.5, 'hipped')
    # Beside it, the lower brick block on the new forecourt, with the old entrance's stone portal.
    add([(-24.0, 12.5), (-17.4, 12.5), (-17.7, 27.5), (-17.2, 29.1), (-24.8, 29.0), (-28.7, 28.1), (-28.7, 27.0),
         (-24.0, 27.0)], 0, 15.0)

    # The ground the convent covers: the mapped block, church and new wing together, with the two cloisters open.
    edge = [(-41.3, -57.1), (-40.4, -57.8), (-33.2, -57.0), (-29.4, -56.8), (-25.7, -56.9), (-19.2, -57.4),
            (-16.5, -57.6), (0.3, -57.5), (8.9, -57.7), (28.2, -58.7), (44.8, -59.3), (45.6, -59.2), (46.6, -59.1),
            (46.5, -58.8), (46.5, -57.9), (48.0, -57.8), (48.3, -57.8), (47.7, -36.5), (44.2, -36.5), (44.0, -33.9),
            (40.2, -33.9), (39.9, -23.9), (32.6, -24.0), (32.3, -17.2), (33.4, -17.1), (38.1, -16.8), (39.5, -14.9),
            (39.4, -11.9), (38.1, -10.1), (36.4, -9.8), (33.5, -10.1), (32.1, -10.0), (31.9, -5.8), (33.0, -5.7),
            (33.0, -4.4), (31.9, -4.4), (31.7, -0.2), (32.9, -0.1), (32.9, 1.0), (31.7, 1.0), (31.5, 6.3),
            (36.2, 6.5), (38.6, 8.6), (38.6, 10.8), (37.9, 12.4), (31.3, 12.4), (31.2, 22.6), (19.0, 22.6),
            (19.0, 20.5), (14.8, 20.5), (6.0, 20.3), (-17.6, 19.8), (-17.7, 27.5), (-17.2, 29.1), (-24.8, 29.0),
            (-28.7, 28.1), (-29.0, 34.5), (-29.3, 37.9), (-40.3, 37.9), (-50.1, 37.3), (-51.1, 34.9), (-50.4, 27.8),
            (-48.6, 27.9), (-43.3, -22.7), (-44.8, -22.9)]
    garden = [(-19.0, -27.1), (14.2, -27.4), (12.9, 6.1), (-19.9, 6.3)]
    court = [(-35.3, -50.7), (-24.8, -50.4), (-25.1, -38.3), (-35.4, -38.7)]
    outline = [s.ring(edge), s.ring(garden), s.ring(court)]

    # Its mark: the octagonal bell tower with its low roof and mitred openings, over the church's long roof.
    mark = ['......#####',
            '.......###.',
            '.......#.#.',
            '.......#.#.',
            '......#####',
            '......#####',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '###########']
    # From the corner of the rue de Metz and the rue d'Alsace-Lorraine, looking north-east past the Darcy pavilion and
    # the new entrance to the church and the bell tower.
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
