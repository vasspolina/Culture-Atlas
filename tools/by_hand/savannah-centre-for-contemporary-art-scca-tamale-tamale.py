"""Savannah Centre for Contemporary Art (SCCA Tamale), Second Ring Road, Foa, Tamale: an artist-run exhibition space,
research hub and residency founded by Ibrahim Mahama, its foundations begun in 2014 (Contemporary And), opened on
15 March 2019. Mahama took the design from old industrial buildings, the Ghana Railway Corporation building among them:
a red brick front, exposed trusses and skylights (Flash Art interview with Bernard Akoi-Jackson, April 2019).

Sources: the exterior photograph from the road (Flash Art and Contemporary And, photo Nii Odzenma): one two-storey hall,
its long front facing the road and cut into five equal bays by a bare concrete frame, a concrete band at the eave,
a band of steel windows in the upper storey, and a low hipped roof in red sheet metal with five skylight panels;
Esri World Imagery (zoom 19): a red hipped roof of about 32 by 18 m, ridge running northwest to southeast, standing
between an L-shaped red-roofed building to the northwest and the beige cross-roofed house to the northeast. The hall is
newer than OpenStreetMap's buildings here (traced 2018) and is not mapped; the OpenStreetMap node for the centre
(node 9623901127) and the record's pin sit on that beige house (way 561260323), about 25 m northeast of the hall.
No dimensions are published: the plan (31 by 17 m walls, 0.5 m eaves) is measured from the imagery; the heights
(eave 8.6 m, ridge 11.2 m) are estimated from the photograph, with the double door as scale, the bays then 6.2 m.

`along` runs southeast along the front from the hall's middle; `out` runs southwest, from the hall towards the road.
"""


def draw(h):
    s = h.site(137.0, 9.414615, -0.815635)
    part = h.part
    L, W = 15.5, 8.5          # half the length and half the depth of the walls
    p = []
    # The hall: brick walls to the eave, and the concrete band that runs round under the roof.
    p.append(part(s.box(-L, L, -W, W), 0, 8.0))
    p.append(part(s.box(-L - 0.15, L + 0.15, -W - 0.15, W + 0.15), 8.0, 8.6))
    # The low hipped roof in sheet metal, overhanging the walls.
    p.append(part(s.box(-L - 0.5, L + 0.5, -W - 0.5, W + 0.5), 8.6, 11.2, 2.6, 'hipped'))
    # The concrete frame standing proud of the brick: six posts on the front and six on the back, five equal bays.
    for i in range(6):
        a = -L + i * (2 * L / 5)
        a0, a1 = max(-L - 0.2, a - 0.25), min(L + 0.2, a + 0.25)
        p.append(part(s.box(a0, a1, W - 0.05, W + 0.3), 0, 8.0))
        p.append(part(s.box(a0, a1, -W - 0.3, -W + 0.05), 0, 8.0))
    o = s.box(-L - 0.3, L + 0.3, -W - 0.3, W + 0.3)
    # Its mark: the front from the road, the hipped roof over five bays, the window band, the door in the middle.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#####.#####',
            '#####.#####']
    # Seen from the road on the southwest: the camera looks northeast at the front.
    return {'o': [o], 'p': p, 'v': 47, 'g': mark}
