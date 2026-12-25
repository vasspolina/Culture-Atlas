"""Tokyo Arts and Space Hongo (TOKAS Hongo), 2-4-16 Hongo, Bunkyo-ku, Tokyo: built December 1928 as the Hongo
employment agency (design Tokyo City, builder Oda-gumi, per the TOKAS guide map), a vocational school from 1949,
opened as an art centre (Tokyo Wonder Site) in 2001.

The record is the organisation (Tokyo Arts and Space, run by the Tokyo Metropolitan Foundation for History and
Culture), which has two sites: the exhibition venue TOKAS Hongo and a residency in Tatekawa, Sumida. The pin
(35.702939, 139.759278) is exactly OpenStreetMap's "Tokyo Arts and Space" arts-centre node, and it falls inside the
3-level building way 190849300 on block 2-4 of Hongo, so the venue drawn is TOKAS Hongo.

A long narrow reinforced-concrete block, its long front facing east on the side street, its south end at the corner.
From south to north: the three-storey gallery block, the stair bay about a metre lower, and a two-storey wing whose
first bay stands higher than the rest. Thin string courses at the sills and heads of the upper windows wrap the south
corner. On the ground floor a corner window has its own canopy and sill slab, and a longer canopy runs over a
projecting display window and the entrance.

Sources: OpenStreetMap (the outline, 27.2 m by 7.8 m; it agrees with the GSI aerial photograph). Photographs on
tokyoartsandspace.jp: two from the south-east corner, showing the front and the south end; the guide map's cutaway
drawing of the front; the 1:100 room plans (ceilings 3.175, 3.19 and 3.1 to 3.2 m, the gallery 11.7 m long inside).
The building column (Kayanoki Madoka, 2022) gives three rear chimneys, still standing, and a roof draining west.
The GSI aerial shows the lower north wing and the step in the roof.
Estimated: storeys of 3.55 m (the published ceilings plus a slab); the front top 12.0 m, the stair bay 10.9 m, the
wing 8.0 and 6.8 m, and the lengths of the four sections, all scaled off the photograph from the storey height and the
window spacing. No photograph of the back was found: the chimneys' size, height and spacing are guesses. The slope of
the roof behind its parapet is not drawn.

`along` runs south down the street front from the north-east corner; `out` runs west, from the front into the block.
"""


def draw(h):
    # The north-east corner of the building as OpenStreetMap maps it; along runs south down the street front.
    ne, se, sw, nw = [139.7592905, 35.7030983], [139.7593379, 35.702856], [139.7592511, 35.7028448], [139.7592036, 35.7030871]
    s = h.site(171.0, ne[1], ne[0])
    part = h.part
    ring = [ne, se, sw, nw, ne]
    L = s.of(se)[0]          # length of the street front, about 27.2 m
    D = s.of(nw)[1]          # depth, about 7.8 m
    A, B, C = 5.8, 9.2, 12.4  # where the low wing, its higher bay and the stair bay end
    p = []
    # The two-storey north wing, its higher bay, and the stair bay.
    p.append(part(s.box(0, A, 0, D), 0, 6.8))
    p.append(part(s.box(A, B, 0, D), 0, 8.0))
    p.append(part(s.box(B, C, 0, D), 0, 10.9))
    # The three-storey gallery block, its roof behind a parapet on the street sides.
    p.append(part(s.box(C, L, 0, D), 0, 11.4))
    p.append(part(s.box(C, L, 0, 0.3), 11.4, 12.0))
    p.append(part(s.box(L - 0.3, L, 0.3, D), 11.4, 12.0))
    p.append(part(s.box(C, C + 0.3, 0.3, D), 11.4, 12.0))
    # The string courses at the sills and heads of the first and second floors, round the south corner.
    for z in (4.6, 6.8, 8.2, 10.6):
        p.append(part(s.box(C, L + 0.2, -0.2, 0), z, z + 0.2))
        p.append(part(s.box(L, L + 0.2, 0, D), z, z + 0.2))
    # The corner window's canopy and sill slab, wrapping the south-east corner.
    for z in (1.3, 3.1):
        p.append(part(s.box(L - 3.3, L + 0.5, -0.5, 0), z, z + 0.25))
        p.append(part(s.box(L, L + 0.5, 0, 4.0), z, z + 0.25))
    # The long canopy over the display window and the entrance, and the display window's projecting box.
    p.append(part(s.box(A, L - 3.4, -0.9, 0), 3.6, 3.85))
    p.append(part(s.box(C, L - 6.3, -0.5, 0), 1.0, 3.3))
    # The three chimneys on the back wall, for the stoves in every room.
    for a in (C + 2.5, (C + L) / 2, L - 2.5):
        p.append(part(s.box(a - 0.4, a + 0.4, D, D + 0.8), 0, 13.2))
    # Its mark: the front with its bands and rows of windows, stepping down to the low wing on the right.
    mark = ['...........',
            '#######....',
            '#.#.#.###..',
            '#######.#..',
            '#.#.#.#.###',
            '#######.#.#',
            '#.....#####',
            '#.###.#.#.#',
            '###########',
            '...........']
    # Looking north-west from the crossing, at the street front and the south end.
    return {'o': [ring], 'p': p, 'v': 300, 'g': mark}
