"""Yamanashi Prefectural Museum of Art, Kofu (1978): square brick blocks in steps, the front one raised on columns.

The museum's page on itself (art-museum.pref.yamanashi.jp/aboutus) names Kunio Maekawa's office for the main building (built
1977 to 1978), a store added in 1997 and the south wing by Hiroshi Oune's office (2002 to 2004), and gives two storeys. The outline
is OpenStreetMap's; roof levels are placed by the aerial picture of Japan's mapping agency. The city's 3D model (Project
PLATEAU, 2023) measures 12.3 m for the middle of the roofs and 16.6 m at the top: used for the main roof and for the box that
stands highest on it. The other heights are estimated from shadows in the aerial and from photographs (nagacumatz's blog,
ht-atelier.com, note.com, tripadvisor.jp): south wing 10 m, west store 9 m, south-east link 5.2 m. The photographs show the plaza
side; the sides among the trees are known from above alone.
`along` runs east-south-east (112 degrees), to the plaza; `out` runs south-south-west.
"""

def draw(h):
    s = h.site(112, 35.66038889, 138.53733333)
    p = [
        # The front block over its open ground floor, on a low platform.
        h.part(s.box(22.2, 36.5, -40.5, -14.5), 0, .8),
        h.part(s.box(22.2, 34.6, -40.5, -16.4), 4.2, 12.3),
        h.part(s.box(12, 27.5, -40.5, -16.4), .8, 4.2),
        # The main building behind, all at one level.
        h.part(s.ring([(-1.8, -52), (22.2, -52), (22.2, -16.4), (12, -16.4), (12, -14.3), (9.5, -14.3), (9.5, -5.3), (-2.7, -5.3), (-2.7, 19.5), (-26.5, 19.5), (-26.5, 6.7),
                       (-39, 6.7), (-39, -16), (-26.7, -16), (-26.7, -28), (-14, -28), (-14, -40.5), (-1.8, -40.5)]), 0, 12.3),
        h.part(s.box(-9.4, 8.8, -29.8, -16.8), 12.3, 14.2),
        h.part(s.box(-15.4, -7.8, 0, 6.8), 12.3, 16.6),
        # The south-west blocks and the roofs that join them.
        h.part(s.ring([(-2.7, 6.7), (10.6, 6.7), (10.6, 32.5), (-14, 32.5), (-14, 19.5), (-2.7, 19.5)]), 0, 9.5),
        h.part(s.box(-2.7, 9.5, -5.3, 6.7), 0, 8.5),
        h.part(s.box(-41, -26.5, 6.7, 16.5), 0, 8),
        h.part(s.box(-57.8, -41, -16, 17.5), 0, 9),
        h.part(s.ring([(-54, 17.5), (-39, 17.5), (-39, 26.8), (-46, 26.8), (-46, 23.8), (-50.7, 23.8), (-50.7, 20.8), (-54, 20.8)]), 0, 5),
        # The south wing, cut on the slant, with its raised three-cornered roof.
        h.part(s.ring([(12.9, 9.5), (20.8, 9.5), (20.8, 3), (23.4, 3), (59, 41), (56, 41), (56, 55), (26, 55), (26, 63), (12.9, 63)]), 0, 10),
        h.part(s.ring([(35.6, 23.8), (51.6, 40), (35.6, 40)]), 10, 12),
        # The low link to the south-east and the passage across it.
        h.part(s.ring([(32, -10.7), (49.8, -10.7), (49.8, 2.3), (46.5, 2.3), (46.5, 3.9), (23.4, 3.9), (20.5, 1.5), (20.5, -4.5), (10, -14.3), (12, -16.4), (32, -16.4)]), 0, 5.2),
        h.part(s.ring([(14.2, -15.6), (29, -3.2), (23.6, 2.6), (20.5, 1.5), (20.5, -4), (11.4, -12.6)]), 5.2, 6.6),
    ]
    for i in range(6):
        o = -39.6 + i * 22.2 / 5
        p.append(h.part(s.box(33, 34.2, o - .5, o + .5), .8, 4.2))
    for o in (-39.6, -17.4):
        p.append(h.part(s.box(29.5, 30.5, o - .5, o + .5), .8, 4.2))
    o = [(-1.8, -52), (22.2, -52), (22.2, -40.5), (36.5, -40.5), (36.5, -14.5), (32, -14.5), (32, -10.7), (49.8, -10.7), (49.8, 2.3), (46.5, 2.3), (46.5, 3.9), (24.2, 3.9), (59, 41), (56, 41),
         (56, 55), (26, 55), (26, 63), (12.9, 63), (12.9, 32.5), (-14, 32.5), (-14, 19.5), (-39, 19.5), (-39, 26.8), (-46, 26.8), (-46, 23.8), (-50.7, 23.8), (-50.7, 20.8), (-54, 20.8),
         (-54, 17.5), (-57.8, 17.5), (-57.8, -16), (-26.7, -16), (-26.7, -28), (-14, -28), (-14, -40.5), (-1.8, -40.5)]
    mark = ['#######....',
            '###########',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 270, 'g': mark}
