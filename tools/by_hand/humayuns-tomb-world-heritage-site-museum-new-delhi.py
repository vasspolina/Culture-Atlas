"""Humayun World Heritage Site Museum, Nizamuddin, New Delhi (vir.mueller architects).

Most of the museum lies under the ground: what stands above it is a two-storey brick block round three sides of a court,
the walled head of the entry ramp, and, across the road, the red sandstone plaza that is the roof of the galleries.
Sources: the photographs, gallery-level plan and two sections in Architectural Record (March 2026), the section in
Elle Decor India, OpenStreetMap's outlines and Esri World Imagery from above.

Measured: the block's plan (OpenStreetMap, checked against the published plan) and, off the published section, its height
(10.2 m), the raised part over the west wing (14.2 m) and the plaza's parapets (1.2 m, a level written on the section).
Estimated: the plaza's edge where trees hide it, the planters, the dark canopy over the plaza stairs (3 m), the ramp
walls. The sunken galleries, courts and ramps are below ground and are not drawn; the awnings are temporary and left out.
`along` runs east and `out` south, from a point in the court of the block.
"""


def draw(h):
    s = h.site(90, 28.5943, 77.24415)
    part = h.part
    p = []
    # The block: a west wing and two arms that reach east round the court; the ends of the arms are a little lower.
    p.append(part(s.ring([(-15.2, -39.2), (-14.0, 15.6), (-2.9, 15.3), (-4.3, -39.6)]), 0, 10.2))
    p.append(part(s.ring([(-4.3, -39.6), (19.2, -40.1), (19.5, -28.2), (-4.0, -27.6)]), 0, 10.2))
    p.append(part(s.ring([(19.2, -40.1), (23.9, -40.3), (24.2, -28.3), (19.5, -28.2)]), 0, 9.6))
    p.append(part(s.ring([(-3.3, 0.4), (20.9, -0.2), (21.3, 14.7), (-2.9, 15.3)]), 0, 10.2))
    p.append(part(s.ring([(20.9, -0.2), (26.2, -0.3), (26.6, 14.6), (21.3, 14.7)]), 0, 9.6))
    # The raised part over the west wing.
    p.append(part(s.box(-13.6, -5.4, -16.0, -8.0), 10.2, 14.2))
    # The entrance on the south front: broad steps up to the doors.
    for i in range(3):
        p.append(part(s.box(-3.5, 6.5, 15.2, 18.4 - i * 0.9), i * 0.3, (i + 1) * 0.3))
    # The walls round the head of the entry ramp.
    ramp = s.ring([(-6.2, 32.3), (-5.8, 39.3), (6.6, 38.7), (7.2, 50.0), (-7.8, 50.8), (-7.5, 56.8), (13.9, 55.7), (13.0, 38.4),
                   (29.1, 37.6), (28.8, 30.5)])
    p.append(part(ramp, 0, 1.2))

    # The plaza over the galleries, in its own numbers: a point 99.7 m east and 64.6 m south of the frame's.
    def q(a, o):
        return (a + 99.7, o + 64.6)

    def slab(a0, a1, o0, o1, base, top):
        p.append(part(s.ring([q(a0, o0), q(a1, o0), q(a1, o1), q(a0, o1)]), base, top))
    plaza = s.ring([q(*c) for c in [(-67, -4), (-55, -12), (-55, -19), (16, -19), (16, -32), (32, -32), (32, -38), (60, -38), (60, 13),
                                    (30, 13), (30, 16), (10, 16), (10, 19), (-67, 19)]])
    p.append(part(plaza, 0, 0.5))
    # Parapets along the road and planters on the deck.
    slab(32, 60, -38.6, -38, 0, 1.6)
    slab(31.4, 32, -38, -32, 0, 1.6)
    slab(-67.6, -67, -4, 19, 0, 1.2)
    slab(-32.5, -4, -40, -39.4, 0, 1.6)
    for a, o in [(-45, -9), (-25, -10.5), (-9, -9), (11, -9.5), (-16.5, 2), (3, 2), (19, 2), (30, -26), (38.5, -26), (30, -16), (38.5, -16)]:
        slab(a - 1.6, a + 1.6, o - 2.6, o + 2.6, 0.5, 1.1)
    slab(-38, -6, 10, 12.5, 0.5, 1.2)
    # The canopy over the stairs from the plaza down to the galleries: a thin roof on corner posts.
    for a in (-50.6, -40.2):
        for o in (3.6, 17.2):
            slab(a, a + 0.5, o, o + 0.5, 0.5, 3.0)
    slab(-51.2, -39.4, 3, 18.2, 3.0, 3.3)
    # The walls of the ramp that climbs to Humayun's Tomb.
    slab(31, 31.6, 16, 60, 0, 1.0)
    slab(42.4, 43, 16, 60, 0, 1.0)
    block = s.ring([(-15.2, -39.2), (-14.0, 15.6), (26.6, 14.6), (26.2, -0.3), (-3.3, 0.4), (-4.0, -27.6), (24.2, -28.3), (23.9, -40.3)])
    mark = ['.###.......',
            '.###.......',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [block, ramp, plaza], 'p': p, 'v': 325, 'g': mark}
