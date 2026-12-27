"""Chao Sam Phraya National Museum, Ayutthaya: Exhibition Building 1 (opened December 1961) and the gold building behind it.

Building 1 from photographs of the front across the pond (thaipost.net, October 2026), a gabled side (travel.trueid.net) and the
north side in 2017, before the gold building went up (mgronline.com). It is a tall hall between two cross wings, each with a high roof and a
stepped gable to the front, and a lower wing at each end. The gold building, two storeys (dailynews.co.th, in a search extract), is seen
only from above (Esri World Imagery, 2024): two long red gabled roofs with a flat strip between them, the north one cut in two.
Footprints: OpenStreetMap ways 722877934 and 751612241, the gold roofs moved to where the aerial picture shows them.
No height is published. Building 1 is scaled from the front photograph against its mapped length of 51 m: hall eaves 11 m and
ridge 16 m, cross wings 19 m. The gold building's heights (9 m and 14 m) and its low link are guesses. Exhibition Buildings 2 and 3, to the
west, are not drawn: no photograph of them was found. Along runs bearing 84.5 (east), out runs south to the pond.
"""


def draw(h):
    s = h.site(84.5, 14.351036, 100.561782)
    P = h.part

    def gable_out(a0, a1, o0, o1, base, top, roof):         # ridge along `out`
        q = P(s.box(a0, a1, o0, o1), base, top, roof, 'gabled')
        q[6] = 0 if o1 - o0 >= a1 - a0 else 1
        return q

    def gable_along(a0, a1, o0, o1, base, top, roof):
        q = P(s.box(a0, a1, o0, o1), base, top, roof, 'gabled')
        q[6] = 0 if a1 - a0 >= o1 - o0 else 1
        return q
    p = [gable_along(-4.6, 12.7, -3.1, 10.7, 0, 16.0, 5.0),
         gable_along(-21.9, -12.8, -1.6, 8.9, 0, 13.8, 3.8), gable_along(21.0, 28.9, -1.6, 8.9, 0, 13.8, 3.8)]
    for a0, a1 in ((-12.8, -4.6), (12.7, 21.0)):
        p.append(gable_along(a0, a1, -2.2, 9.6, 0, 19.2, 6.0))           # high roof of the cross wing
        p.append(gable_out(a0 + .6, a1 - .6, 3.0, 12.4, 0, 17.4, 4.6))   # upper gable
        p.append(gable_out(a0, a1, 9.6, 15.1, 0, 14.8, 3.6))             # lower gable at the front
        p.append(gable_out(a0, a1, -7.3, 3.0, 0, 14.8, 3.6))             # and at the back
        m = (a0 + a1) / 2
        p.append(P(s.box(m - 2.6, m + 2.6, 15.1, 16.4), 5.6, 6.6))        # balcony
        p.append(P(s.box(m - 3.0, m + 3.0, 15.1, 18.2), 0, 1.0))          # steps
    # the gold building
    p += [gable_along(-26.9, -3.6, -53.6, -37.6, 0, 14.0, 5.0), gable_along(1.4, 29.3, -53.6, -37.6, 0, 14.0, 5.0),
          P(s.box(-3.6, 1.4, -52.0, -37.6), 0, 9.0),
          gable_along(-26.9, 29.4, -35.4, -22.0, 0, 13.5, 4.5),
          P(s.box(-23.8, 15.3, -37.6, -35.4), 0, 9.0),
          P(s.box(-8.4, 15.3, -22.0, -12.8), 0, 4.5), P(s.box(-2.5, 10.3, -12.8, -3.1), 0, 4.5)]
    o1 = s.ring([(-4.6, 10.7), (-4.6, 15.1), (-12.8, 15.1), (-12.8, 8.9), (-21.9, 8.9), (-21.9, -1.6), (-12.8, -1.6), (-12.8, -7.3), (-4.6, -7.3),
                 (-4.6, -3.1), (12.7, -3.1), (12.7, -7.3), (21, -7.3), (21, -1.6), (28.9, -1.6), (28.9, 8.9), (21, 8.9), (21, 15.1), (12.7, 15.1), (12.7, 10.7)])
    o2 = s.ring([(-2.5, -3.2), (-2.5, -12.8), (-8.4, -12.8), (-8.4, -22), (-26.9, -22), (-26.9, -53.6), (29.3, -53.6), (29.3, -22), (15.3, -22),
                 (15.3, -12.8), (10.3, -12.8), (10.3, -3.2)])
    return {'o': [o1, o2], 'p': p, 'v': 350, 'g': [
        '..#.....#..',
        '.###...###.',
        '.#.#####.#.',
        '##.#####.##',
        '#.#.....#.#',
        '#.#.###.#.#',
        '#.#.....#.#',
        '#.#..#..#.#',
        '###########']}
