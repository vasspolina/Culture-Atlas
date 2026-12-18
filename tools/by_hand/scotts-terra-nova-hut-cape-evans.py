"""Scott's Hut, Cape Evans, Ross Island (the Terra Nova Hut; prefabricated in London, put up in January 1911 by the
shore party of the British Antarctic Expedition of 1910-13).

A timber hut on the black beach of Cape Evans, its long axis running north-east to south-west. The main hut is a
plain rectangle of horizontal weatherboards under a low pitched roof, ridge along the length, gable ends to the
north-east and south-west. Two lean-tos of vertical boards stand against it: the stables, for nineteen ponies, along
the whole north-west wall, and the utility room across the south-west end, built round the original porch. The
utility room is longer than the hut is wide, so it runs on past the hut's corner across the end of the stables. On
its corrugated roof, against the south-west gable, a raised box carries a skylight; a stovepipe stands near the
middle of the ridge.

Sources: the outline is OpenStreetMap way 157614748 ("Scott's Terra Nova Hut", Wikidata Q3476159, source LINZ), a
13.9 by 7.6 m rectangle on bearing 48.8 under the pin. Published dimensions (Wikipedia, Antarctic Heritage Trust):
hut 50 by 25 ft (15.2 by 7.6 m), stables about 50 by 16 ft (15.2 by 4.9 m) on the north wall, utility room about
40 by 12 ft (12.2 by 3.7 m) at the south-west end. The hut is drawn at the published 15.2 m, centred on the mapped
rectangle and on its bearing. Photographs seen, all on Wikimedia Commons: the south-west end with Mount Erebus behind
(looking north-east along the axis), the south-west end and south-east side in snow (2021-22), the west corner with
the stables, a view from the hill to the south-east down on to the south-east side, two more from the south and the
north-east end close up; and the 1911 floor plan.

No height is published. Estimated from the doors and from people in the photographs: hut eaves 3.0 m and ridge
5.0 m (a pitch of about 28 degrees, measured off the gable in two photographs); utility room 2.1 m at its outer edge
rising to 3.0 m against the gable; stables 2.2 m rising to 2.8 m against the hut wall; the skylight box 2.7 m wide,
topped at 3.6 m; the stovepipe to 6.0 m.

`along` runs north-east along the hut (bearing 48.8), `out` runs south-east, square to it; the origin is the middle
of the mapped rectangle.
"""

RING = [[166.4176925, -77.636129], [166.4181314, -77.6360467], [166.4179205, -77.6359951],
        [166.4174816, -77.6360774], [166.4176925, -77.636129]]   # OSM way 157614748: S, E, N, W corners


def draw(h):
    lon = sum(p[0] for p in RING[:4]) / 4
    lat = sum(p[1] for p in RING[:4]) / 4
    s = h.site(48.8, lat, lon)
    L, W = 15.2, 7.6                      # the hut, published
    a0, a1 = -L / 2, L / 2                # south-west end, north-east end
    o0, o1 = -W / 2, W / 2                # north-west wall, south-east wall
    hut = s.box(a0, a1, o0, o1)
    stable = s.box(a0, a1, o0 - 4.9, o0)                  # along the north-west wall
    annex = s.box(a0 - 3.7, a0, o1 - 12.2, o1)            # across the south-west end, flush with the south-east wall
    p = [
        h.part(hut, 0, 5.0, 2.0, 'gabled'),                         # the hut: eaves 3.0, ridge 5.0
        h.part(stable, 0, 2.8, 0.6, 'skillion'),                    # stables, lean-to on the north-west wall
        h.part(annex, 0, 3.0, 0.9, 'skillion'),                     # utility room round the old porch
        h.part(s.box(a0 - 1.6, a0, -1.35, 1.35), 2.4, 3.6, 0.4, 'skillion'),   # skylight box on its roof
        h.part(s.box(-0.5, -0.2, 0.8, 1.1), 4.4, 6.0),              # stovepipe through the south-east slope
    ]
    p[1][5] = 318.8                       # the stables' roof falls away from the hut, to the north-west
    p[2][5] = p[3][5] = 228.8             # the utility room's and the skylight's fall to the south-west
    o = [s.ring([(a0 - 3.7, o1), (a1, o1), (a1, o0 - 4.9), (a0, o0 - 4.9), (a0, o1 - 12.2), (a0 - 3.7, o1 - 12.2)])]
    g = ['......#....',
         '.....###...',
         '....#####..',
         '...#######.',
         '..#########',
         '...........',
         '###########',
         '#.........#',
         '#..#...##.#',
         '#......##.#',
         '###########']
    return {'o': o, 'p': p, 'v': 30, 'g': g}
