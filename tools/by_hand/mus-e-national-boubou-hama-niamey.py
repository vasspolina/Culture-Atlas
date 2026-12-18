"""Musée National Boubou Hama, Niamey: the pavilion whose facade stands for the museum (museum founded 1959; the
pavilions draw on Hausa building; no architect or date for this one was found).

The museum is a 24-hectare park of seven pavilions, a zoo, five traditional houses and the Ténéré tree's mausoleum.
The building drawn is the one Wikimedia Commons captions as the facade of the museum's building ("Musée national
Boubou Hama au Niger.jpg", camera at 13.510789, 2.107036, looking north) and shows again from the southwest ("Vue de
profil du Musée national Boubou Hama.jpg", camera at 13.510936, 2.106856). Wikipedia's coordinates for the museum
(13.511224, 2.107038) fall 22 m north of it. Both photographs show a white flat-roofed block with blue Hausa relief:
a long south facade in three bays, the middle bay framed between two horn pinnacles, a toothed parapet all round and
horn pinnacles on the corners. Its ground is OpenStreetMap way 314101706 (20.4 by 9.4 m), here squared off, since its
sub-metre notches do not match the photographs. Nothing is published about its size: the height (7.2 m to the top of
the parapet, 0.6 m of it the toothed band) and the pinnacles (0.8 m) are scaled from the facade photograph against the
mapped 20.4 m width; the middle bay's edges (6.4 and 14.3 m from the west corner) from the same photograph.
`along` runs east along the south facade from its west corner; `out` runs south, so the building lies at out < 0.
"""


def draw(h):
    s = h.site(88.6, 13.5109782, 2.1069698)
    part = h.part
    L, D = 20.4, 9.0              # facade length, depth (out from -D to 0)
    wall, top, pin = 6.6, 7.2, 8.0
    p = []
    # The block, flat-roofed behind its parapet.
    p.append(part(s.box(0, L, -D, 0), 0, wall))
    # The toothed parapet, a band all round the roof.
    t = 0.35
    p.append(part(s.box(0, L, -t, 0), wall, top))
    p.append(part(s.box(0, L, -D, -D + t), wall, top))
    p.append(part(s.box(0, t, -D + t, -t), wall, top))
    p.append(part(s.box(L - t, L, -D + t, -t), wall, top))
    # Horn pinnacles: the four corners, and the two that frame the middle bay of the south facade.
    w = 0.45
    for a, o in ((0, 0), (L, 0), (0, -D), (L, -D), (6.4, 0), (14.3, 0)):
        a0 = min(max(a - w / 2, 0), L - w)
        o0 = min(max(o - w / 2, -D), -w)
        p.append(part(s.box(a0, a0 + w, o0, o0 + w), top, pin, 0.5, 'pyramidal'))
    # The middle bay: its framed relief stands a hand's breadth proud of the wall.
    p.append(part(s.box(6.4, 14.3, 0, 0.15), 0, wall))
    o = s.box(0, L, -D, 0.15)
    # Its mark: the south facade, pinnacles over the toothed parapet, the zigzag of the middle bay, the door.
    mark = ['#..#...#..#',
            '###########',
            '###.###.###',
            '####.#.####',
            '#..##.##..#',
            '###########',
            '####...####',
            '####...####']
    # The facade faces south: the camera looks north at it, as in the photograph.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
