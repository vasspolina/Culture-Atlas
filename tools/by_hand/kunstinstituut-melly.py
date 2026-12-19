"""Kunstinstituut Melly (until 2020 Witte de With Center for Contemporary Art), Witte de Withstraat 50, Rotterdam.

The institute has been in this building since 1990: a former school of 1872 (BAG year of construction; a municipal
monument), a brick block of four storeys over a stone ground floor on the south side of the Witte de Withstraat, with
round-arched upper windows under an arcaded brick frieze, a tall round-arched stair window in a shallow bay left of
centre over the arched gateway, and a later top storey of large square-paned windows level with the old front. Ken
Lum's 1990 billboard "Melly Shum Hates Her Job", which gave the institute its name, hangs on the front. Until 2024 the
building was shared with TENT, which moved to Coolhaven 32 (tent-rotterdam.py); no other space's drawing covers it.

Sources: OpenStreetMap node 2610262508 (Kunstinstituut Melly, Witte de Withstraat 50) inside way 255338011 = BAG pand
0599100000691872 (start date 1872), whose outline is used as it is; 3D BAG for that pand: ground at -1.22 m NAP, one
flat roof (721 m2 flat, 0.3 m2 sloped) at 20.5 m above the ground over the whole plan, measured by laser altimetry
(AHN5, 2023), not estimated; the photograph "Rotterdam witte de withstraat50.jpg" on Wikimedia Commons (the street
front seen from the west, with the stone ground floor, the arched gateway and stair window and the top storey). The
height of the stone ground floor (5.2 m) and the projection of the stair bay are my estimates from that photograph.

Frame: origin at the west front corner of the pand (51.9154305, 4.4768121); `along` runs east-north-east along the
Witte de Withstraat front (bearing 68.1), `out` runs south-south-east, into the block. The front faces the street to
the north-north-west, so the camera looks south-south-east.
"""


def draw(h):
    s = h.site(68.1, 51.9154305, 4.4768121)
    P = h.part

    # the BAG outline: 35.4 m of street front, 20 m deep, a parallelogram with a small notch at the east back corner
    outline = [[4.4772892, 51.9155487], [4.4773689, 51.9154289], [4.4773785, 51.9154312], [4.4773918, 51.9154106],
               [4.4773824, 51.9154078], [4.4774007, 51.9153807], [4.4769253, 51.9152617], [4.4769235, 51.9152612],
               [4.4769226, 51.9152621], [4.4768121, 51.9154305], [4.4770112, 51.9154800], [4.4770103, 51.9154813],
               [4.4770885, 51.9155008], [4.4770897, 51.9154989], [4.4772884, 51.9155499], [4.4772892, 51.9155487]]

    # where the stair bay stands on the front (its two mapped corners)
    b0 = s.of([4.4770112, 51.9154800])[0]
    b1 = s.of([4.4770885, 51.9155008])[0]

    parts = [
        # the school block, one flat roof at 20.5 m over the whole plan (3D BAG)
        P(outline, 0, 20.5),
        # the stone ground floor, a little proud of the brick above
        P(s.box(0, 35.3, -0.25, 1.0), 0, 5.2),
        # the shallow bay with the arched gateway and the tall stair window, full height to the cornice
        P(s.box(b0, b1, -0.35, 1.0), 0, 20.5),
    ]

    mark = [
        '...........',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###.#######',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###.#######',
    ]
    return {'o': [outline], 'p': parts, 'v': 158.1, 'g': mark}
