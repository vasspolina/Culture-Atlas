"""Art Gallery of Algoma, 10 East Street, Sault Ste. Marie, Ontario, on the St. Marys River waterfront (opened 1980):
a square brick building, 30 m a side, under a low white roof that rises from all four corners to a ridge running
askew across the north-west part of the square. Where the ridge meets the north and west walls the brickwork rises
to a point; a strip of glass along the ridge looks north-west over a lower roof, and the doors are below it on the
north side, between the wall with the banner and the wall with the name.

The plan is OpenStreetMap's outline (way 180656090, tagged with the gallery's name); the Esri aerial picture shows
the same square about 5 m further west, and the line of the ridge is taken from it by proportion. No heights are
published. From photographs of the entrance with the name on the wall (the gallery's own site, sootoday.com,
Destination Ontario), by the doors: the walls at the corners about 3.4 m, the points of the north and west walls
7.7 m, the lower roof under the glass 5.5 m. The roof between these points is drawn as flat planes.
`along` runs east with the north front (bearing 91), `out` runs south, to the river.
"""


def draw(h):
    s = h.site(91)
    nw, ne, se, sw = (-15.0, -15.0), (15.0, -15.0), (15.0, 15.0), (-15.0, 15.0)
    j1, j2 = (5.0, -15.0), (-15.0, 4.0)      # where the ridge meets the north and the west wall

    def plane(corners, top, fall, towards):
        q = h.part(s.ring(corners), 0, top, fall, 'skillion')
        q[5] = towards
        return q

    p = [
        # The main roof, falling from the ridge to the east and south walls.
        plane([j1, ne, se], 7.7, 4.3, 91),
        plane([j1, se, j2], 7.7, 4.3, 137.5),
        plane([j2, se, sw], 7.7, 4.3, 181),
        # The lower roof of the north-west corner, under the glass.
        plane([nw, j1, j2], 5.5, 2.1, 317.5),
    ]
    outline = s.ring([nw, ne, se, sw])
    # The north front: the brick rising to a point beside the glass, low at both corners.
    mark = ['...........',
            '...........',
            '...........',
            '......#....',
            '.....###...',
            '...######..',
            '.##########',
            '###########',
            '####...####',
            '####...####',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 181, 'g': mark}
