"""Symphony Center, 220 South Michigan Avenue, Chicago: Orchestra Hall (Daniel H. Burnham, 1904; ninth-floor penthouse
1907-08) and the 1995-97 renovation and expansion by Skidmore, Owings & Merrill (raised hall roof, an eight-storey
artistic support wing to the west, a glass-topped rotunda that links to the Chapin & Gore Building on Adams Street).

Sources: the frontal and oblique Michigan Avenue photographs on Wikimedia Commons ("Symphony Center - Chicago Symphony
Orchestra (51574648471).jpg", "Orchestra Hall Chicago.jpg", "Orchestra Hall, Chicago Symphony Center.jpg", "Orchestra
Hall Chicago from north.jpg"); Esri World Imagery for the roofs; OpenStreetMap's footprint (way 145493030, "Symphony
Center", 9 levels), which fits the roofs and is kept as the outline. Published: nine storeys on Michigan Avenue
(National Register nomination), the penthouse added in 1907, the hall roof raised twenty-five feet (7.6 m) in 1995-97,
the support wing eight storeys (SOM). Estimated: the cornice at 38 m and the penthouse at 42.5 m (scaled from the frontal
photograph against the 37 m frontage), the depth of the office front (11 m) and the cross block behind it (13 m) from
the roof lines in the aerial, the striped stair block on the south side at 53 m, the hall at 40 m, the support wing at
36 m, the rotunda at 24 m with an octagonal lantern.

The frame: `along` runs north up Michigan Avenue from the pin; `out` runs east from the pin toward the avenue. The
facade is at out = 40, the frontage from along = -15.5 to 21.5; the lot runs back west to out = -41.
"""


def draw(h):
    s = h.site(0.0)
    part = h.part
    p = []
    # The office front on Michigan Avenue: limestone base, ballroom, four brick floors, attic, cornice at 38 m.
    p.append(part(s.box(-15.5, 21.5, 29, 40), 0, 38.0))
    # The 1907 penthouse behind the balustrade.
    p.append(part(s.box(-8, 21, 29, 38.6), 38.0, 42.5))
    # The narrow brick bay at the south end: one storey above the cornice, then the striped block set just behind it.
    p.append(part(s.box(-15.5, -8, 29, 40), 0, 42.8))
    p.append(part(s.box(-15.5, -7.5, 16, 38.6), 42.8, 53.0))
    # The cross block between the office front and the hall, its top just showing over the penthouse from the north.
    p.append(part(s.box(-15.5, 20.8, 16, 29), 0, 44.0))
    # The auditorium with its raised roof, and the stage at the west end.
    p.append(part(s.box(-15.6, 20.6, -19, 16), 0, 40.0))
    # The 1997 artistic support wing along the back, south part reaching behind the Railway Exchange.
    p.append(part(s.ring([(-27.3, -39.5), (-26.8, -17.2), (-20.0, -17.4), (-20.0, -19.4), (12.0, -19.0), (12.0, -41.0),
                          (-16.9, -39.9)]), 0, 36.0))
    # The rotunda that joins the hall to the Chapin & Gore Building, with its octagonal glass lantern.
    p.append(part(s.box(12.0, 28.0, -41.0, -18.6), 0, 22.0))
    p.append(part(s.circle(20.0, -29.0, 6.0, 8), 22.0, 25.0, 2.0, 'pyramidal'))
    # OpenStreetMap's footprint of Symphony Center (along, out), which fits the aerial.
    outline = [(-14.9, 40.1), (-2.6, 39.9), (10.3, 39.7), (22.1, 39.5), (20.6, -12.1), (20.2, -19.5), (28.1, -19.7),
               (27.6, -41.2), (-16.9, -39.9), (-27.3, -39.5), (-26.8, -17.2), (-20.0, -17.4), (-20.0, -19.4),
               (-15.7, -19.5), (-15.6, -11.9)]
    o = s.ring(outline)
    # Its mark: the Michigan Avenue front, penthouse over the cornice, window rows, the three ballroom arches.
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    # The facade faces east across Michigan Avenue to Grant Park: the camera looks west.
    return {'o': [o], 'p': p, 'v': 270, 'g': mark}
