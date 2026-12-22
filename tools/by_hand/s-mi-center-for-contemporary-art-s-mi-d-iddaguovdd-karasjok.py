"""Sámi Dáiddaguovddáš (Sámi Center for Contemporary Art), Suomageaidnu 14, Karasjok: the white timber hall of the
former Sámi folk high school campus beside the Suomageaidnu road, just north of the Kárášjohka bridge. No architect
or building date was found.

The record is a foundation; by the organisation rule it is drawn as the building it occupies. The OpenStreetMap node
"Sámi dáiddaguovdáš" (node 7776105544, checked 2024), which the pin copies, stands just inside the south edge of the
neighbouring three-storey former dormitory (way 726102115, old name "Den Samiske Folkehøgskole"). The Wikimedia
Commons photograph "Sámi dáiddaguovdáš Kárášjohka 2022-09-13 01.jpg", taken from the road on the west and looking
east across the yard, shows the dormitory on the left with a "for sale" sign. The SDG logo is on the porch and on a
banner of the building behind it: OpenStreetMap way 954372954 (building=school), joined to the dormitory's south-east
corner by a low link. That building is the one drawn here. The dormitory is not drawn.

The photograph shows a two-storey gabled block at the north end, its gable facing west to the yard, with a louvred
vent in the attic. A small gabled porch stands on the west front. A long, broad one-storey wing with a red metal
gabled roof runs south from it, its ridge parallel to that front, and has tall gallery windows. Esri World Imagery
(zoom 18) shows the red roofs and matches the OpenStreetMap outline.

Sources: OpenStreetMap way 954372954, kept as the outline and used for every plan position. The address is from
samidaiddaguovddas.no. The Commons photograph above is the only ground view seen; Esri World Imagery was used for the
roofs. No height is published. All heights are estimates scaled from the photograph against the 13.1 m width of the
north block: the north block's eaves at 8 m and its ridge at 12 m, the wing's eaves at 5.5 m and its ridge at
8.5 m, the porch at 3 to 4.5 m. The two small annexes on the north-east and east sides were not seen in any
photograph and are drawn as flat one-storey boxes of 4 m and 3.5 m.

Frame: h.site(103) at the north-west corner of the north block, where it meets the dormitory. `along` runs
east-south-east along the block's north side; `out` runs south-south-west down the west front of the wing. The west
front lies at along about 0.
"""


def draw(h):
    s = h.site(103, 69.4697718, 25.5118129)
    part = h.part
    box = s.box
    p = []
    # The north block: two storeys and an attic, gable to the west, ridge running east.
    p.append(part(box(0, 29.0, -6.8, 6.3), 0, 12.0, 4.0, 'gabled'))
    # The gallery wing: one tall storey, red gabled roof, ridge running south down the west front.
    p.append(part(box(-0.6, 16.1, 6.3, 33.0), 0, 8.5, 3.0, 'gabled'))
    # The porch on the west front, gable to the yard.
    p.append(part(box(-5.0, -0.6, 8.4, 12.9), 0, 4.5, 1.5, 'gabled'))
    # The annex at the north-east corner, towards the dormitory (estimated).
    p.append(part(box(23.2, 29.1, -12.7, -6.8), 0, 4.0))
    # The small annex on the east side of the wing (estimated).
    p.append(part(box(16.1, 17.2, 16.2, 22.3), 0, 3.5))
    o = [s.ring([(0, 0), (0, 5.5), (-0.7, 5.5), (-0.7, 8.4), (-5.0, 8.3), (-5.0, 12.9), (-0.7, 12.9),
                 (-0.8, 16.1), (-0.5, 33.0), (16.1, 33.1), (16.1, 22.3), (17.2, 22.3), (17.2, 16.2),
                 (15.1, 16.2), (15.2, 6.2), (29.0, 6.3), (29.1, -12.6), (23.2, -12.7), (23.2, -6.7),
                 (0.0, -6.8)])]
    g = ['..#........',
         '.###.......',
         '#####......',
         '###########',
         '#.#.#.#.#.#',
         '#.#.##.#.#.',
         '###########']
    # The camera looks east-south-east across the yard at the west front, as in the photograph.
    return {'o': o, 'p': p, 'v': 103, 'g': g}
