"""Museum of Contemporary Art Chicago, 220 East Chicago Avenue (Josef Paul Kleihues, opened June 1996).

Sources: the photographs on Wikimedia Commons "MCA Chicago 060930.jpg" (from the corner of Chicago Avenue and Mies van
der Rohe Way, looking north-east) and "Museum of Contemporary Art, Chicago.jpg" and "Staircase to the Museum of
Contemporary Art, Chicago.jpg" (up the west stair to the glass front); Esri World Imagery of the roof; OpenStreetMap
way 24800223; the Wikipedia article and The Art Newspaper (May 1996).
Published: a 184 by 184 ft square (56 m; OpenStreetMap's outline is 56.5 by 57.4 m); the west glass front 17.1 m tall
on 4.9 m of limestone, reached by 32 steps (so the entrance floor at 4.9 m and the glass top at 22.0 m); "seventy feet"
high (21.3 m); four barrel-vaulted galleries on the fourth floor.
Estimated: the parapet at 22.5 m, one height all round (the photographs show the corner blocks and the long side on
Chicago Avenue at one roof line); the roof lights over the vaulted galleries (four long hipped monitors, 2 m) and the
two pyramids over the middle, placed from the aerial view; the two stair plinths at the entrance floor's height.
OpenStreetMap's outline is right and is the tall body as it stands: two corner blocks to the west, walls between them
set back 8 m, and the glass front set back 8 m more behind the stair. The pin is on the building.
`along` runs north up Mies van der Rohe Way (bearing 358.8); `out` runs east, away from the street into the building;
the west face of the corner blocks is at out = -36.5, the east (garden) glass at out = 20.7.
"""


def draw(h):
    s = h.site(358.8, 41.897222, -87.621123)
    part = h.part
    p = []
    # The tall body: OpenStreetMap's outline (way 24800223), the stepped court on the west taken out of the square.
    body = [[-87.6215738, 41.897469], [-87.6208791, 41.8974759], [-87.6208674, 41.896972], [-87.6215536, 41.896962],
            [-87.6215562, 41.8970526], [-87.6214631, 41.8970545], [-87.6214635, 41.8971199], [-87.6213726, 41.8971215],
            [-87.6213748, 41.8973223], [-87.6214689, 41.8973218], [-87.6214701, 41.8973892], [-87.6215723, 41.8973877]]
    p.append(part(body + [body[0]], 0, 22.5))
    # The stair court: the two plinths before the set-back walls, the 32 steps up from the street, the landing.
    p.append(part(s.box(11.7, 19.2, -36.6, -28.4), 0, 4.9))
    p.append(part(s.box(-18.1, -10.8, -36.4, -28.4), 0, 4.9))
    for i in range(4):
        p.append(part(s.box(-10.8, 11.6, -36.5 + i * 2.05, -28.4), 0, round(1.225 * (i + 1), 2)))
    p.append(part(s.box(-10.8, 11.6, -28.4, -20.8), 0, 4.9))
    # The roof lights: four long hipped monitors over the barrel-vaulted galleries, two pyramids over the middle.
    for c in (13.7, 6.2, -9.9, -17.6):
        p.append(part(s.box(c - 2.1, c + 2.1, -11.5, 18.8), 22.5, 24.5, 1.6, 'hipped'))
    p.append(part(s.box(-4.4, 3.6, -3.6, 4.0), 22.5, 25.1, 2.6, 'pyramidal'))
    p.append(part(s.box(-4.4, 3.6, 4.0, 11.7), 22.5, 25.1, 2.6, 'pyramidal'))
    # A sloping glass light in the north-east corner and two small rooftop boxes near the west.
    p.append(part(s.box(23.8, 27.1, 5.3, 18.0), 22.5, 23.5))
    p.append(part(s.box(18.7, 22.0, -18.4, -14.7), 22.5, 24.5))
    p.append(part(s.box(-23.6, -20.2, -17.7, -13.9), 22.5, 24.5))
    # The ground it covers: the whole square, the stair and plinths filling the court.
    o = [body[0], body[1], body[2], body[3], body[0]]
    # Its mark: the west front, two solid corner blocks round the gridded glass, the broad stair below.
    mark = ['###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#######.#',
            '###########']
    # Seen from Mies van der Rohe Way: the camera looks east at the stair and the glass front.
    return {'o': [o], 'p': p, 'v': 89, 'g': mark}
