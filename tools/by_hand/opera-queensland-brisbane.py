"""Opera Queensland: the Queensland Conservatorium building, 140 Grey Street, South Bank, Brisbane (Bligh Voller Nield,
opened 1996 for the Queensland Conservatorium of Music, now Griffith University).

Opera Queensland is a company, not a building. Since 1996 it has kept its offices and rehearsal studio in this building,
which is also its registered address (2025 annual report), and the record's pin stands on its roof. The building was
built with a rehearsal room and workshop for the Lyric Opera of Queensland, the company's former name, and its
Conservatorium Theatre (630 to 727 seats) is used for opera as well as concerts (Nagata Acoustics project sheet). The
company's main stage in Brisbane is QPAC, which is not drawn here.

OpenStreetMap outlines the building well (a 150 m block along Grey Street with a courtyard in the north wing and a
curved front to the parklands), but stands it all at one height of 9.6 m. The massing was read from Esri and Google
aerial imagery (roof edges, and the deep shadow the fly tower throws on the lower roofs south of it) and from
photographs on Wikimedia Commons: "Queensland-Conservatorium-of-Music.jpg" (the curved red wall to the parklands with
the white fly tower behind it, lettered "Griffith University"), the Grey Street entrance with its red canopy and stair,
and a view across the river showing the fly tower above the trees.

Published: the 20 m fly tower (Griffith University venues page), 8,580 m2 of floor and 630 seats (Nagata Acoustics).
Plan positions come from the mapped outline and the aerial imagery. Estimated: the fly tower's top at 26 m (stage near
ground level, 20 m to the grid, the roof above it); the auditorium and the raised block beside the tower at 19 m; the
three-storey teaching wings at 14 m, with the raised parklands half of the south block at 17 m; the curved red wall to the parklands at 11 m with a set-back band above it at
14 m; the lower strips along Grey Street at 8 and 11 m.

`along` runs south-south-east (bearing 148) along Grey Street, from the north end (along = -72) by the ABC building to
the south end (along = 77) on Russell Street; `out` runs west-south-west, so the Grey Street front is at out = 17 to 22
and the parklands front at out = -30 (north wing) to -48 (the curve). The camera opens looking west-south-west, from
the parklands, at the curved red wall and the fly tower.
"""

OUTLINE = [[153.019926, -27.476152], [153.020038, -27.47609], [153.020054, -27.476111], [153.020387, -27.475931],
           [153.020737, -27.476428], [153.020855, -27.476414], [153.020893, -27.476429], [153.020997, -27.476494],
           [153.021016, -27.476518], [153.021024, -27.47654], [153.021036, -27.476606], [153.021136, -27.476755],
           [153.021107, -27.476773], [153.021035, -27.477017], [153.021084, -27.477094], [153.020761, -27.477264],
           [153.02042, -27.476768], [153.020399, -27.476781], [153.020004, -27.476219], [153.01998, -27.476232],
           [153.019926, -27.476152]]
COURT = [[153.020301, -27.476237], [153.020405, -27.476188], [153.020488, -27.476326], [153.020384, -27.476374],
         [153.020301, -27.476237]]

WING = 14.0       # the teaching wings, three storeys
HALL = 19.0       # the auditorium and the block beside the fly tower
FLY = 26.0        # the fly tower


def draw(h):
    s = h.site(148, -27.4766, 153.0205)
    part = h.part
    p = []
    # The north wing round its courtyard, from the north end to the auditorium (the courtyard left open).
    north = s.ring([(-72.3, 21.6), (-72.3, 8.6), (-69.5, 8.5), (-69.1, -30.0), (-3.8, -30.0), (-3.8, -10.0),
                    (-14.4, -8.3), (-17.8, 14.6), (-17.8, 19.1), (-61.9, 19.1), (-62.0, 21.8)])
    p.append([[north, COURT], 0, WING, 0, '', None, 0])
    # The lower strips along Grey Street, in front of the auditorium and the fly tower.
    p.append(part(s.ring([(-17.8, 19.1), (-17.8, 14.6), (-16.6, 7.6), (0.2, 5.0), (11.7, 5.0), (11.7, 16.6),
                          (11.8, 19.1)]), 0, 11.0))
    p.append(part(s.box(11.7, 44.0, 5.0, 16.6), 0, 8.0))
    # The auditorium (the Conservatorium Theatre) and its foyers, between the north wing and the stage.
    p.append(part(s.ring([(-14.4, -8.3), (-3.8, -10.0), (-3.8, -30.0), (29.0, -30.0), (29.0, 5.0), (0.2, 5.0),
                          (-16.6, 7.6)]), 0, HALL))
    # The curved front to the parklands: the red wall, and the set-back band above it.
    curve = [(-3.8, -30.0), (1.0, -40.7), (4.4, -43.0), (16.0, -47.9), (19.3, -48.1), (21.8, -47.4), (28.6, -44.5),
             (29.5, -30.0)]
    p.append(part(s.ring(curve), 0, 11.0))
    p.append(part(s.ring([(0.0, -30.0), (3.5, -38.5), (6.5, -40.5), (16.5, -44.5), (19.0, -44.6), (21.0, -44.0),
                          (27.5, -41.5), (29.5, -30.0)]), 11.0, WING))
    # The fly tower over the stage, and the raised block beside it to the parklands.
    p.append(part(s.box(29.0, 47.0, -24.0, 5.0), 0, FLY))
    p.append(part(s.ring([(29.0, -24.0), (29.0, -30.0), (28.6, -44.5), (47.9, -44.1), (47.0, -24.0)]), 0, HALL))
    # The south block to Russell Street: backstage, the rehearsal rooms and the workshop.
    p.append(part(s.ring([(47.0, 16.6), (47.0, -24.0), (47.9, -44.1), (48.1, -40.6), (67.4, -20.2), (77.2, -19.8),
                          (76.3, 17.3), (44.0, 16.6)]), 0, WING))
    # Its raised parklands half, a separate higher roof in the aerial views.
    p.append(part(s.ring([(47.0, -24.0), (47.9, -44.1), (48.1, -40.6), (67.4, -20.2), (67.0, -2.0), (47.0, -2.0)]),
                  WING, 17.0))
    return {
        'o': [OUTLINE, COURT],
        'p': p,
        'v': 238,
        'g': [
            '....####...',
            '....####...',
            '....####...',
            '....####...',
            '..########.',
            '.##########',
            '###########',
            '###########',
            '###########',
            '###########',
        ],
    }
