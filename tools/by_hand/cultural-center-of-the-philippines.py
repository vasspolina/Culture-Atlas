"""Tanghalang Pambansa, the main building of the Cultural Center of the Philippines, Manila (Leandro Locsin, 1969).

A long blank travertine block held up over the entrance on concave brackets on three sides, standing on a battered
podium, with the auditorium and the stage rising behind it and a ramp that climbs to the lobby round both sides of the
lagoon. The plan and most heights are OpenStreetMap's parts (podium 7.4 m, block 13.5 to 23.4, auditorium 32.7, stage
34.2), and photographs on Flickr of the front, both sides and from above bear them out, with two changes: the auditorium
stops about 10 m further back, as Esri World Imagery shows, and the wide block round the stage is raised from the mapped
26.5 m to about 30, as it stands against the travertine in the side views. The ramp's course is read off the same aerial
picture. Estimated: the ramp's slope, the brackets' profile and number, and the batter of the podium. The low sheds along
the south side and the lagoon itself are left out.

`along` runs toward the lagoon and Roxas Boulevard (bearing 61), `out` runs to its right, south-east; both from the pin.
"""


def draw(h):
    s = h.site(61, 14.5582911, 120.9856702)
    b, part = s.box, h.part
    p = []

    def add(a0, a1, o0, o1, z0, z1):
        p.append(part(b(a0, a1, o0, o1), z0, z1))

    # The podium, its walls leaning in.
    for e, z0, z1 in ((0, 0, 2.5), (.9, 2.5, 5), (1.7, 5, 7.4)):
        add(1, 49.6 - e, -35.4 + e, 35.3 - e, z0, z1)
        add(-49.6 + e, 1, -35.2 + e, 28 - e, z0, z1 - (.6 if z1 > 7 else 0))
    # The lobby, set back on three sides, and the curve that starts from the floor at its foot.
    add(1, 40, -22.6, 23.4, 7.4, 13.5)
    add(1, 42.6, -25.4, 26.2, 7.4, 8.1)
    add(1, 41.2, -24, 24.8, 8.1, 9.2)
    # The brackets, flaring out to the block they carry.
    for k in range(8):
        o = -21.4 + 6.2 * k
        add(40, 42.4, o, o + .8, 11, 12.2)
        add(40, 47, o, o + .8, 12.2, 13.5)
    for k in range(6):
        a = 5 + 6.6 * k
        for q0, q1, q2 in ((-22.6, -25, -30.6), (23.4, 25.8, 32.2)):
            add(a, a + .8, min(q0, q1), max(q0, q1), 11, 12.2)
            add(a, a + .8, min(q0, q2), max(q0, q2), 12.2, 13.5)
    # The travertine block, and the parapet round its roof.
    add(1, 48.4, -31.9, 33.5, 13.5, 22.6)
    add(47.6, 48.4, -31.9, 33.5, 22.6, 23.4)
    add(1, 48.4, -31.9, -31.1, 22.6, 23.4)
    add(1, 48.4, 32.7, 33.5, 22.6, 23.4)
    for o in (-6, 12.5):
        add(24, 35, o, o + 1.6, 22.6, 23.8)
    # The block behind, the auditorium and the stage.
    add(-48, 1, -28.5, 22.4, 6.8, 30)
    add(-14.6, 20, -18.8, 17, 22.6, 32.7)
    add(-34, -14.6, -19.3, 15.2, 30, 34.2)
    # The ramp: level before the lobby, then down round each side of the lagoon.
    inner = ((58, -17), (62.5, -24), (67, -31), (73, -38.6), (82, -38.8), (92, -38.8), (102, -38.8))
    outer = ((49.6, -20), (55, -28), (60.5, -37), (69, -46), (82, -48.6), (92, -48.8), (102, -48.8))
    p.append(part(s.ring([(47.9, -21), (49.6, -20), (58, -17), (58, 17), (49.6, 20), (47.9, 21)]), 0, 7.4))
    for k in range(6):
        z = 7.4 * (6 - k) / 7
        for m in (1, -1):
            p.append(part(s.ring([(a, o * m) for a, o in (inner[k], inner[k + 1], outer[k + 1], outer[k])]), 0, round(z, 1)))
    outline = [s.ring([(-49.6, -35.2), (49.6, -35.4), (49.6, -20)] + list(outer[1:]) + list(reversed(inner))
                      + [(a, -o) for a, o in inner] + [(a, -o) for a, o in reversed(outer)] + [(49.6, 35.3), (1, 35.3), (1, 28), (-49.6, 28)])]
    # The front: the long blank block on its brackets, the auditorium above, the ramp below.
    mark = ['...#####...',
            '###########',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '###########']
    return {'o': outline, 'p': p, 'v': 222, 'g': mark}
