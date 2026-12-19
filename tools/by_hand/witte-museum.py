"""Witte Museum, 3801 Broadway, Brackenridge Park, San Antonio (original building by Atlee B. and Robert M. Ayres,
opened 1926; modern entry and wings from 1960; the Centennial building, Pioneer Hall, of 1936 to 1937 beside it,
restored with an addition as the Robert J. and Helen C. Kleberg South Texas Heritage Center by Ford, Powell & Carson,
2012; the Mays Family Center, 2016, and the Susan Naylor Center with the Valero Great Hall and the H-E-B Lantern by
Lake|Flato, 2017).

The joined complex between Broadway and the San Antonio River: the 1926 building and its later wings, now the Susan
Naylor Center, entered from the Broadway side through the H-E-B Lantern, a glazed box under a deep timber canopy, into
the two-storey Valero Great Hall; the Kleberg Center (Pioneer Hall) north of it, reached by the Traylor History Bridge;
and the Mays Family Center north of that, joined to it. Separate buildings on the campus are left out: the H-E-B Body
Adventure (the former Science Treehouse), the B. Naylor Morton Research and Collections Center across Tuleta Drive,
the historic houses by the river, and the ground cleared west of the museum for the Science Courtyard, which the
museum's campus map shows as still to come.

Sources: OpenStreetMap (two ways named The Witte Museum, Q14711412: one round the Naylor Center and Pioneer Hall, a
coarser one round the Mays Family Center); Esri World Imagery at zoom 20, read in this file's frame, for every plan
position; the museum's campus map and floor plans (Campus-Map-102422-2.pdf), which name the buildings and their links;
Wikimedia Commons photographs of the entrance ("Witte Museum Entrance.jpg", "Front entrance of Witte Museum.jpg",
"Witte Museum Front.jpg"), looking north-west at the Lantern, the stone front of the Naylor Center to its left and
the tiled roof of Pioneer Hall to its right, and of the 1960 entry before 2017 ("Entrance to Witte Museum ... IMG
3113.JPG"). The aerial view shows the 1926 building as tiled hipped wings round flat infilled courts; Pioneer Hall as a
tall hipped block with a hipped west wing; the Mays Family Center as a U open to the north with low-pitched metal
hipped roofs and lower flat annexes (OpenStreetMap fills the court; the drawing follows the imagery).

Published: Mays Family Center 19,000 sq ft with 17 ft ceilings (the museum, Glasstire). Estimated from the
photographs (people and doors for scale): the 1926 building 11 m to the eaves, 14.5 m to the ridges; the 1960s and
later wings 9 to 10 m; the stone front 8 m; the Great Hall 9 m with a clerestory to 13 m; the Lantern 11 m with its
canopy to 12.5 m; Pioneer Hall 15 m to the ridge; the Mays Family Center 10 m, its annexes 5 to 6 m.

`along` runs north-north-east (bearing 30), parallel to Broadway and the long sides of all three buildings; `out`
runs east-south-east, towards Broadway. The origin is the pin, which stands on the roof of the Valero Great Hall, on
the building.
"""

EAVE = 11.0       # the 1926 building's eaves
RIDGE = 14.5      # and its ridges


def draw(h):
    s = h.site(30)
    part = h.part
    naylor = s.ring([
        (-70, -40), (-70, -12), (-64, -12), (-64, 15), (-48, 15), (-48, 23), (-8, 23), (-8, 25), (-10, 25),
        (-10, 41), (10, 41), (10, 25), (12, 25), (12, -20), (10, -20), (10, -28), (-2, -28), (-2, -20), (-8, -20),
        (-8, -10), (-24, -10), (-24, -25), (-33, -25), (-33, -36), (-35, -36), (-35, -44), (-47, -44), (-47, -40)])
    kleberg = s.ring([(18, -15), (18, 5), (49, 5), (49, -15), (48, -15), (48, -39), (26, -39), (26, -15)])
    mays = s.ring([
        (54, -18), (54, 25), (57, 25), (57, 35), (67, 35), (67, 33), (95, 33), (95, 15), (67, 15), (67, -7),
        (83, -7), (83, -18), (85, -18), (85, -21), (69, -21), (69, -28), (57, -28), (57, -18)])
    p = []
    R = RIDGE - EAVE
    # The 1926 building: tiled hipped wings round courts later roofed over.
    p.append(part(s.box(-42, -18, -5, 7), 0, EAVE))                          # the infilled court
    p.append(part(s.box(-56, -42, -5, 2), 0, EAVE - 0.5))                    # the south court, roofed flat
    p.append(part(s.box(-18, -8, -10, 15), 0, RIDGE, R, 'hipped'))           # north wing
    p.append(part(s.box(-53, -8, 7, 15), 0, RIDGE, R, 'hipped'))             # east wing, towards Broadway
    p.append(part(s.box(-32, -18, -10, -4), 0, RIDGE - 1, R - 1, 'hipped'))  # west wing, north half
    p.append(part(s.box(-64, -42, -12, -5), 0, RIDGE, R, 'hipped'))          # south block, west side
    p.append(part(s.box(-64, -55, -12, 9), 0, RIDGE, R, 'hipped'))           # south block, south side
    p.append(part(s.box(-62, -45, 2, 9), 0, RIDGE, R, 'hipped'))             # south block, east side
    # The 1960s and later wings to the west, flat, and a small hipped wing at their north-west corner.
    p.append(part(s.box(-70, -43, -40, -12), 0, 9.0))
    p.append(part(s.box(-43, -33, -36, -12), 0, 10.0))
    p.append(part(s.box(-33, -24, -25, -10), 0, 10.0))
    p.append(part(s.box(-47, -35, -44, -36), 0, 9.0, 3.0, 'hipped'))
    # The Susan Naylor Center's stone front along the Broadway side (the museum store), 2017.
    p.append(part(s.box(-48, -8, 15, 23), 0, 8.0))
    # The Valero Great Hall with its clerestory, and a low link on its river side.
    p.append(part(s.box(-8, 12, -20, 25), 0, 9.0))
    p.append(part(s.box(-3, 7, -13, 9), 9.0, 13.0))
    p.append(part(s.box(-2, 10, -28, -20), 0, 6.0))
    # The H-E-B Lantern: a glass box under a wide canopy, facing the entry walk from Broadway.
    p.append(part(s.box(-6, 6, 25, 37), 0, 11.0))
    p.append(part(s.box(-10, 10, 23, 41), 11.0, 12.5))
    # The Traylor History Bridge to Pioneer Hall.
    p.append(part(s.box(11, 19, -20, -14), 4.0, 8.0))
    # Pioneer Hall (the Kleberg South Texas Heritage Center): the hipped main block and its hipped west wing.
    p.append(part(s.box(18, 49, -15, 5), 0, 15.0, 5.0, 'hipped'))
    p.append(part(s.box(26, 48, -39, -15), 0, 14.0, 5.0, 'hipped'))
    # The covered link to the Mays Family Center.
    p.append(part(s.box(49, 54, -20, 0), 0, 5.0))
    # The Mays Family Center: a U open to the north under low hipped metal roofs, with lower flat annexes.
    p.append(part(s.box(54, 67, -18, 25), 0, 10.0, 2.0, 'hipped'))
    p.append(part(s.box(65, 83, -18, -7), 0, 10.0, 2.0, 'hipped'))
    p.append(part(s.box(65, 80, 15, 25), 0, 10.0, 2.0, 'hipped'))
    p.append(part(s.box(57, 69, -28, -18), 0, 6.0))
    p.append(part(s.box(69, 85, -21, -18), 0, 5.0))
    p.append(part(s.box(57, 67, 25, 35), 0, 6.0))
    p.append(part(s.box(67, 80, 25, 33), 0, 6.0))
    p.append(part(s.box(80, 95, 15, 33), 0, 5.0))
    # Its mark: the Lantern's canopy over the glass box, the stone front at the left, Pioneer Hall's roof at the right.
    mark = ['...........',
            '.#########.',
            '..#######..',
            '...#.#.#..#',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#...#.##',
            '###########']
    # Looking north-west from the entry walk off Broadway at the Lantern.
    return {'o': [naylor, kleberg, mays], 'p': p, 'v': 300, 'g': mark}
