"""Haus am Horn, Am Horn 61, Weimar (Georg Muche, with Walter Gropius's office overseeing the building; built 1923 as
the model house of the first Bauhaus exhibition; later additions of 1927 and 1933 taken down in the restorations;
UNESCO World Heritage 1996).

A white flat-roofed cube on a square plan: a ring of low rooms (kitchen, bedrooms, children's room, dining room, bath)
round a square living room in the middle, whose roof stands higher than the rest so that clerestory windows of frosted
glass light it from the south and the west. From outside the raised middle reads as a second, smaller cube set on the
first.

Sources: OpenStreetMap, as kept in assets/buildings/haus-am-horn.json: the outline of the house (12.5 by 12.9 m) and
the raised living room (6.4 by 6.4 m, centred in it), with heights of 3.2 and 4.8 m. German Wikipedia ("Haus Am Horn")
gives the published figures: a square plan 12.70 m on a side, a living room of 6 m by 6 m, 4.14 m high inside, the
other rooms about 2.30 m high, a cellar under part of the house. The mapped outline agrees with the published plan to
within 0.2 m, and with the roof on the Thuringian state orthophoto (Geoportal-Th, 20 cm), so its rings are used as
they are.

Seen: Commons "Weimar 0500 59" to "62" (street front from the west, north-west and south-west), ArchDaily's front view,
Vielfalt der Moderne's views of the entrance side, the state orthophoto, and the isometric of the design with its plan
(on ArchDaily). They confirm the low block, the one raised cube in the middle with its band of windows, both roofs flat,
and show a square chimney at the north-east corner of the raised cube, standing a little above its roof.
Heights: scaled from the isometric against the 12.7 m plan, the low roof is at 3.1 to 3.4 m and the raised roof at about
4.8 m; the front photograph gives about 1.5 m between the two, and OpenStreetMap has 4.8 m. Drawn at 3.3 and 4.8 m.
Estimated: the chimney (1.1 m square, 0.7 m above the raised roof), by eye. Left out: the corner bays, which stand about
0.1 m proud of the walls, and the small overhang of the roof slabs.

Frame: h.site(69) at the house's west corner: `along` runs east-north-east along the south-south-east front (bearing
69), `out` runs south-south-east (bearing 159), so the house lies between out = 0 (its south-south-east face) and
out = -12.9 (its north-north-west face). The street front with the band of
windows is the west-south-west face, the entrance is on the north-north-west one. The view opens from the south-west.
"""

BEARING = 69
CORNER = (50.973761, 11.339369)   # the west corner of the mapped outline (lat, lon)
LOW, HIGH, CHIMNEY = 3.3, 4.8, 5.5


def draw(h):
    s = h.site(BEARING, *CORNER)
    part = h.part
    house = s.box(0, 12.53, -12.86, 0)
    living = s.box(3.03, 9.43, -9.73, -3.28)
    p = [
        part(house, 0, LOW),
        part(living, LOW, HIGH),
        part(s.box(8.5, 9.6, -10.0, -8.9), LOW, CHIMNEY),
    ]
    return {
        'o': [house],
        'p': p,
        'v': 24,
        'g': [
            "...#####...",
            "...#.#.#...",
            "...#####...",
            "###########",
            "#.........#",
            "#.##...##.#",
            "#.........#",
            "###########",
        ],
    }
