"""Hagia Sophia, Istanbul (Anthemius of Tralles and Isidore of Miletus, 532 to 537; dome rebuilt 558 to 562 by
Isidore the Younger; buttresses and minarets added from the 14th to the 16th century, the two western ones by Sinan).

OpenStreetMap maps it in 48 parts, in the right place and with the right plan: the outline, the main block, the
narthex and outer narthex, the west flying buttresses, the low buildings against the north and south walls and the
positions of the dome, the half-domes, the four exedrae, the apse and the four minarets. Those positions are kept
(the outline, the narthexes, the west buttresses and the low buildings as mapped). What is redrawn is everything that
gives the silhouette, where the mapping was off: the minarets stood 72 m and are about 60 m; the exedrae and the apse
were flat-topped drums from the ground; the half-domes were full hemispheres 16 m high; the north and south
buttresses were two slabs laid across the whole church at one height.

Published (Wikipedia, "Hagia Sophia"): the dome about 31 m across with its crown 55.6 m above the floor; the church
about 82 m long and 73 m wide; the minarets about 60 m. Estimated from photographs (Wikimedia Commons views from the
south-west and from Sultanahmet square) and from the published section: the aisle and gallery roof at 24 m, the square
under the dome at 41 m, the half-domes cresting at 40 m, the buttress towers at 40 m stepping to 32 m, the apse at
27 m, the minaret bases and balconies, and 15 m for the buildings against the north and south walls.

The frame stands at the centre of the dome. `along` runs down the nave east-south-east (bearing 123) to the apse;
`out` runs south-south-west, to the side seen from Sultanahmet square.
"""


def draw(h):
    m = h.mapped
    s = h.site(123, 41.008524, 28.980054)
    part = h.part
    mp = m['p']
    p = []
    # As mapped: the main block to the gallery roof, the narthex and outer narthex with their lean-to roofs.
    p.append([mp[19][0], 0, 24.0, 0, '', None, 0])
    p.append(mp[32])
    p.append(mp[31])
    # As mapped: the six flying buttresses before the west front.
    for i in (8, 9, 10, 11, 26, 27):
        p.append(mp[i])
    # As mapped in plan: the buttress blocks and tombs against the north and south walls (height estimated).
    for i in (33, 37, 38, 39, 40, 41, 42, 43):
        p.append([mp[i][0], 0, 15.0, 0, '', None, 0])
    # As mapped: the two low buildings by the apse; the baptistery, here under a dome.
    p.append(mp[35])
    p.append(mp[36])
    p.append([mp[34][0], 0, 12.0, 4.0, 'dome', None, 0])

    # The nave above the gallery roofs, from the west wall to the east.
    p.append(part(s.box(-39, 38, -17, 17), 24, 30))
    # The two turrets on the west end.
    for o in (-10.5, 10.5):
        p.append(part(s.circle(-35.5, o, 1.8, 12), 30, 34.5, 2, 'dome'))
    # The four exedrae, at the corners of the nave, each under a small half-dome.
    for a in (-26, 26):
        for o in (-14, 14):
            p.append(part(s.circle(a, o, 6.5, 20), 24, 32, 5, 'dome'))
    # The apse, and the low half-dome over it.
    p.append(part(s.circle(37, 0, 7, 16), 0, 27, 5, 'dome'))
    # The two great half-domes, west and east, leaning on the square under the dome.
    for a in (-16.5, 16.5):
        p.append(part(s.circle(a, 0, 16, 32), 24, 40, 11.5, 'dome'))
    # The square under the dome, with the tympanum walls north and south.
    p.append(part(s.box(-17, 17, -17, 17), 24, 41))
    # The buttress towers, two on the north and two on the south, stepping down to the outer wall.
    for a0, a1 in ((-19, -11), (11, 19)):
        for sgn in (-1, 1):
            p.append(part(s.box(a0, a1, sgn * 17, sgn * 30), 24, 40))
            p.append(part(s.box(a0, a1, sgn * 30, sgn * 36.5), 24, 32))
    # The dome: the ring of window piers, and the shell to its crown at 55.6 m.
    p.append(part(s.circle(0, 0, 17.3, 40), 41, 45.5))
    p.append(part(s.circle(0, 0, 15.8, 40), 41, 55.6, 12.5, 'dome'))
    p.append(part(s.circle(0, 0, 0.7, 8), 55.6, 58.0, 1.5, 'cone'))

    # The four minarets, where they are mapped; about 60 m. The two western ones (Sinan) are the stoutest; the
    # south-east one is the brick one on a smaller base; the north-east one is slender.
    def minaret(a, o, base, base_top, r, taper=True):
        if taper:
            p.append(part(s.box(a - base, a + base, o - base, o + base), 0, base_top, 7, 'pyramidal'))
        else:
            p.append(part(s.box(a - base, a + base, o - base, o + base), 0, base_top))
        p.append(part(s.circle(a, o, r, 14), 0, 49))
        p.append(part(s.circle(a, o, r + 1.3, 14), 40, 42))
        p.append(part(s.circle(a, o, r - 0.4, 14), 49, 60, 9, 'cone'))
    minaret(-53.9, 32.9, 4.0, 27, 2.3)
    minaret(-53.9, -39.6, 4.0, 27, 2.3)
    minaret(42.9, 33.2, 4.0, 20, 2.0, False)
    minaret(52.3, -39.5, 3.6, 25, 1.8)

    # Its mark: the dome over the half-domes, between the minarets.
    mark = ['#.#.....#.#',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#######.#',
            '#.#######.#',
            '#####.#####',
            '###########',
            '###########',
            '###########']
    # Seen from Sultanahmet square, from the south-west: the camera looks north-north-east.
    return {'o': m['o'], 'p': p, 'v': 33, 'g': mark}
