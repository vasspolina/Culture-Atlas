"""Teatro Regio di Parma, Strada Garibaldi 16/a, Parma (Nicola Bettoli for Marie Louise, 1821 to 1829; the hall
redecorated in 1853 by Girolamo Magnani and Pier Luigi Montecchini).

The ground is OpenStreetMap's outline (way 186277406, named Teatro Regio, Wikidata Q2096472), which fits the Esri
satellite image: a plain rectangle about 86 m long and 39.4 m wide, its short front facing east-south-east onto Strada
Garibaldi and its back on the lane to the west. The low buildings that touch it (the passage bridge to the Palazzo della
Provincia on the north, way 186287811, and the arcaded two-storey block on the south, way 186287807) are separate
buildings and are left out. Sources for the rest: the Italian Wikipedia article (the front in four bands: a portico of
ten Ionic columns, five pedimented windows, a thermal window between two reliefs of Fame, and a pediment with a lyre),
the Wikimedia Commons photographs "Teatro Regio (Parma) 2013-10-13.jpg", "Teatro Regio - Parma.JPG", "Parma - Teatro
Regio - 2025-09-13.jpg", "2018 parma 034.jpg" and "Vista superiore facciata teatro Regio.jpg" (the front, from both
corners and head on), and the satellite image (one long tiled roof with rows of dormers on both slopes, hipped behind
the pediment). Published: the ten columns, the bands of the front and the outline. Estimated: the columns at 7.5 m and
the portico with its entablature to 9 m (against people in the photographs); the cornice, the same on the front and
both long sides, at 24 m; the low pediment over the whole width rising 3.5 m (about 10 degrees, from the head-on
photograph); the roof's ridge at 31 m (about 21 degrees, the dormered roof showing above the pediment's apex); the
portico's depth (3 m) and the corner piers (5 m) from the photographs. No fly tower stands above the roof: the stage
lies under the western part of the same roof.
`along` runs west-north-west from the front on Strada Garibaldi (0) to the back (86); `out` runs north-north-east from
the front's south corner, so the north side lies at out = 39.4.
"""


def draw(h):
    s = h.site(287.0, 44.8029508, 10.3272473)     # the south corner of the front on Strada Garibaldi
    part = h.part
    p = []
    o = s.ring([(0.0, 0.0), (11.3, 0.1), (16.3, 0.1), (84.9, 0.7), (86.2, 40.1), (16.0, 39.5), (10.9, 39.4), (-0.4, 39.4)])
    W = 39.4
    # The body behind the portico: foyer, hall and stage, all to the one cornice at 24 m.
    p.append(part(s.ring([(3.0, 5.0), (3.0, 0.0), (11.3, 0.1), (16.3, 0.1), (84.9, 0.7), (86.2, 40.1), (16.0, 39.5),
                          (10.9, 39.4), (-0.4, 39.4), (-0.3, 34.4), (3.0, 34.4)]), 0, 24.0))
    # The two corner piers of the front, faced in stone at the bottom.
    p.append(part(s.box(0.0, 3.0, 0.0, 5.0), 0, 24.0))
    p.append(part(s.box(-0.4, 3.0, 34.4, W), 0, 24.0))
    # Over the portico, the front's upper floors carried on the entablature at 9 m.
    p.append(part(s.box(-0.2, 3.0, 5.0, 34.4), 9.0, 24.0))
    # The ten Ionic columns of the portico.
    for i in range(10):
        p.append(part(s.circle(0.6, 5.0 + 2.94 * (i + 0.5), 0.45, 12), 0, 9.0))
    # The low pediment over the whole front, its ridge running back from the street.
    pd = part(s.box(-0.3, 4.0, 0.0, W), 24.0, 27.5, 3.5, 'gabled')
    pd[6] = 1
    p.append(pd)
    # The long tiled roof over foyer, hall and stage, hipped down behind the pediment and at the back.
    p.append(part(s.ring([(2.0, 0.0), (84.9, 0.7), (86.2, 40.1), (2.0, W)]), 24.0, 31.0, 7.0, 'hipped'))
    # Its mark: the pediment and the colonnade of the front on Strada Garibaldi.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # The front faces east-south-east onto Strada Garibaldi: the camera looks west-north-west at it.
    return {'o': [o], 'p': p, 'v': 287, 'g': mark}
