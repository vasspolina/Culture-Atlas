"""Tokyo Arts and Space Hongo (TOKAS Hongo), 2-4-16 Hongo, Bunkyo-ku, Tokyo: built December 1928 by Tokyo City as
the Hongo employment agency (architect not recorded), a vocational school from 1949, opened as an art centre (Tokyo
Wonder Site) in 2001.

The record is the organisation (Tokyo Arts and Space, run by the Tokyo Metropolitan Foundation for History and
Culture), which has two sites: the exhibition venue TOKAS Hongo and a residency in Tatekawa, Sumida. The pin
(35.702939, 139.759278) is exactly OpenStreetMap's "Tokyo Arts and Space" arts-centre node, and it falls inside the
3-level building way 190849300 on block 2-4 of Hongo, so the venue drawn is TOKAS Hongo.

The building is a three-storey reinforced-concrete block, long and narrow, its long front on the side street facing
east across to the Hongo water-supply park, its south end on the road at the corner. The TOKAS building column (text
by Kayanoki Madoka, 2022, with an illustration of the front) gives: three storeys, reinforced concrete; a horizontal
design with linear ornament wrapping round the corners and continuous eaves (hisashi); entrances at the north and
south ends; a flat roof with a steep drainage fall from east to west; three chimneys on the rear (west) side, still
standing. Those are drawn: the block, the eaves over the ground and first floors wrapping the two ends, the roof
stepping down towards the west, and the three chimneys on the back wall.

Sources: OpenStreetMap (the outline, traced from Bing: 27.2 m by 7.8 m; taken as right); the TOKAS building column
(tokyoartsandspace.jp, tokas_A4column_220708.pdf) and its illustration. No photograph from a free source could be
fetched (Commons was rate-limited). Published: three storeys, the roof fall east to west, three rear chimneys.
Estimated: ground floor 4.2 m, upper floors 3.8 m, the front parapet 12.6 m and the back 12.0 m; the eaves 0.6 m deep;
the chimneys 0.8 m square, standing 1.6 m above the roof, spaced evenly (their spacing is a guess).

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
    p = []
    # The block, up to the low (west) edge of the roof.
    p.append(part(ring, 0, 12.0))
    # The roof falling from east to west, in two steps along the front.
    p.append(part(s.box(0, L, 0, D * 0.35), 12.0, 12.6))
    p.append(part(s.box(0, L, D * 0.35, D * 0.7), 12.0, 12.3))
    # The continuous eaves over the ground and first floors, along the front and round both ends.
    for z in (4.2, 8.0):
        p.append(part(s.box(-0.6, L + 0.6, -0.6, 0), z, z + 0.25))
        p.append(part(s.box(-0.6, 0, 0, D * 0.4), z, z + 0.25))
        p.append(part(s.box(L, L + 0.6, 0, D * 0.4), z, z + 0.25))
    # The band at the top of the front, under the parapet, also wrapping the corners.
    p.append(part(s.box(-0.3, L + 0.3, -0.3, 0), 11.4, 11.7))
    # The three chimneys on the back wall, for the stoves in every room.
    for a in (L * 0.2, L * 0.5, L * 0.8):
        p.append(part(s.box(a - 0.4, a + 0.4, D, D + 0.8), 0, 13.6))
    # Its mark: the long three-storey front with its bands of eaves and rows of windows.
    mark = ['...........',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.....#.#',
            '###########',
            '...........']
    # Looking west across the side street at the long front.
    return {'o': [ring], 'p': p, 'v': 261, 'g': mark}
