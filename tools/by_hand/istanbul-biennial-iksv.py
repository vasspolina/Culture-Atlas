"""Istanbul Biennial (IKSV): the Nejat Eczacibasi Building, formerly Deniz Palas, Sadi Konuralp Caddesi 5, Sishane,
Beyoglu, headquarters of the Istanbul Foundation for Culture and Arts (IKSV), which runs the biennial. An Art Nouveau
apartment block of the 1920s attributed to Georges Coulouthros (Yorgo Kulutros); bought by IKSV in 2004, a biennial
venue in 2005, restored from 2006 and the foundation's home since 2009; named after Nejat Eczacibasi in 2013. It holds
the offices, the Salon IKSV performance hall in its lower floors, a cafe, and a glazed restaurant on the roof.

The biennial itself moves between venues each edition; the record's pin stands on this building's block, so the
building drawn is the foundation's own. OpenStreetMap maps it as an unnamed block (way 226131697) with no height; its
outline matches the plan and the address points (Salon IKSV and the bar at No. 5B fall inside it) and is kept. The
massing was read from four photographs of the west front on Wikimedia Commons ("IKSV Nejat Eczacibasi binasi 1.jpg"
to "4.jpg", taken from the Sishane junction): a stone front of seven bays, the two end bays narrower and carried up as
stacks of balconies, a tall ground storey under a string course, five upper storeys, an attic storey faced with slate
panels flush with the front, and on the roof a long glazed pavilion set back a little, a slightly taller glass box at
its north end and an open railed terrace at its south end.

Published: seven storeys and 4,200 square metres (IKSV), which the mapped plan of about 640 square metres agrees with.
Estimated from the photographs and the storey count: the ground storey to 5.5 m, the upper storeys at 3.6 m each to
the main cornice at 23.5 m, the attic to 26.5 m, the roof pavilion 3.3 m high (its north box 3.8 m), balconies
projecting 0.9 m. The pavilion's depth back from the front (14 m) is a guess: no photograph shows the roof from above
or behind, and the rear of the block, between neighbours, is drawn plain.

`along` runs north-north-east (bearing 10.6) along the west front from its south-west corner on Meltem Sokak; `out`
runs east-south-east into the block, so the front to the junction is at out = 0 and the back at out = 22.5 to 26.3.
The pin (rounded to 41.028, 28.972) lies about 45 m south of the building's middle, across Meltem Sokak.
"""

GROUND = 5.5        # the ground storey, under the string course
CORNICE = 23.5      # main cornice, over the fifth upper storey
ATTIC = 26.5        # top of the slate-faced attic storey
STOREY = 3.6


def draw(h):
    s = h.site(10.6, 41.028286, 28.971904)
    part = h.part
    outline = s.ring([(0.0, 0.0), (26.6, 0.0), (27.2, 22.5), (0.7, 26.3)])
    p = []
    # The block to the main cornice, then the attic storey flush with the front.
    p.append(part(outline, 0, GROUND))
    p.append(part(outline, GROUND, CORNICE))
    p.append(part(outline, CORNICE, ATTIC))
    # The string course over the ground storey and the main cornice, as shallow bands along the front.
    p.append(part(s.box(0.0, 26.6, -0.5, 0.0), GROUND - 0.6, GROUND))
    p.append(part(s.box(0.0, 26.6, -0.4, 0.0), CORNICE - 0.5, CORNICE))
    # The entrance surround in the middle of the front.
    p.append(part(s.box(11.8, 14.8, -0.4, 0.0), 0, GROUND - 0.6, 0.8, 'gabled'))
    # The balconies of the two narrow end bays, one per upper storey.
    for a0, a1 in ((0.8, 4.4), (22.2, 25.8)):
        for i in range(5):
            z = GROUND + 0.9 + i * STOREY
            p.append(part(s.box(a0, a1, -0.9, 0.0), z, z + 0.25))
    # The glazed restaurant on the roof: a long pavilion set back from the front, a taller box at its north end, and
    # the open terrace at its south end left bare.
    p.append(part(s.box(3.0, 22.0, 1.2, 14.0), ATTIC, ATTIC + 3.3))
    p.append(part(s.box(22.0, 25.8, 1.0, 14.0), ATTIC, ATTIC + 3.8))
    # A low stair and plant housing behind it.
    p.append(part(s.box(10.0, 15.0, 15.0, 19.0), ATTIC, ATTIC + 2.6))
    g = [
        '...........',
        '.#########.',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
    ]
    return {'o': [outline], 'p': p, 'v': 100, 'g': g}
