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
within 0.2 m, so its rings are used as they are. No photograph could be fetched while drawing (Wikimedia refused
the requests); the massing follows the published description of the house, which matches its well-known views.
Estimated: the outside heights, from the room heights plus a floor raised about 0.5 m above the garden and a roof
slab of about 0.5 m: the low ring 3.3 m, the raised living room 5.2 m.

Frame: h.site(69) at the house's west corner: `along` runs east-north-east along the south-south-east front (bearing
69), `out` runs south-south-east (bearing 159), so the house lies between out = 0 (its south-south-east face) and
out = -12.9 (its north-north-west face). The view opens from the south-west, on the two clerestory faces.
"""

BEARING = 69
CORNER = (50.973761, 11.339369)   # the west corner of the mapped outline (lat, lon)
LOW, HIGH = 3.3, 5.2


def draw(h):
    s = h.site(BEARING, *CORNER)
    part = h.part
    house = s.box(0, 12.53, -12.86, 0)
    living = s.box(3.03, 9.43, -9.73, -3.28)
    p = [
        part(house, 0, LOW),
        part(living, LOW, HIGH),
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
