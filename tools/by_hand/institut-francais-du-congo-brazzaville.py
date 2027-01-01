"""Institut français du Congo, Brazzaville (the former Centre culturel français, Espace André Malraux; an image
caption gives Olivier-Clément Cacoub as its designer): a low white-tiled building round a drum-shaped hall, entered
from the east through a tall free-standing wall with one wide opening, like a gate frame, that bears the name.

OpenStreetMap maps it as one outline (way 447279529, "Institut Français"); the plan here is traced from an Esri aerial
picture at zoom 19: the flat-roofed body, the drum of about 34 m across, the long frame wall on the east, 42 m, and a
low canopy wing at the north-west. Photographs of the east front (image search: adiac-congo.com, TripAdvisor, Alamy,
the institute's own site; the wall reads "Centre culturel français" in the older ones, "Institut français du Congo"
in the newer) show the frame, the two-storey glass entrance behind it and the drum over the roof.
No height is published. From a square-on picture scaled to the frame's 42 m: the frame about 13.5 m, its lintel 3 m
deep; the glass front, two storeys, about 9 m; the drum about 11 m. The south wing and the canopy wing are estimates
(6 m and 4 m). The west and south sides were seen only from above. The entrance court behind the frame is drawn 7 m deep, an estimate.
The cafe mapped beside it is left out.
`along` runs east, towards the front; `out` runs south, so the frame wall runs with `out`.
"""


def draw(h):
    s = h.site(90, -4.28024, 15.25878)
    part = h.part
    body = [(-18, -31), (25, -26), (25, -16), (18, -16), (18, 5), (25, 5), (25, 16), (14, 20), (1, 23), (-33, 20), (-33, 2), (-25, 0), (-26, -19)]
    south = [(-33, 20), (1, 23), (2, 36), (-33, 31)]
    canopy = [(-28, -19), (-17, -32), (-13, -29), (-24, -16)]
    p = [
        part(s.ring(body), 0, 9),
        part(s.ring(south), 0, 6),
        part(s.ring(canopy), 0, 4),
        # The drum of the hall, standing above the roof.
        part(s.circle(-5, 8, 17, 48), 0, 11),
        # The frame wall: the wide south pier, the north pier, the lintel between them.
        part(s.ring([(25, 5), (32.5, 5), (33, 17), (25, 17)]), 0, 13.5),
        part(s.ring([(25, -25), (29, -25), (30, -18), (25, -18)]), 0, 13.5),
        part(s.ring([(27, -18), (30, -18), (32.5, 5), (29.5, 5)]), 10.5, 13.5),
    ]
    mark = ['###########',
            '###########',
            '###.......#',
            '###.......#',
            '###..####.#',
            '###.#####.#',
            '###.#####.#',
            '###.#####.#']
    o = [s.ring([(-18, -31), (25, -26), (29, -25), (30, -18), (25, -18), (25, -16), (18, -16), (18, 5), (32.5, 5), (33, 17), (14, 20), (1, 23), (2, 36), (-33, 31), (-33, 2), (-25, 0),
                 (-24, -16), (-28, -19), (-17, -32)])]
    return {'o': o, 'p': p, 'v': 270, 'g': mark}
