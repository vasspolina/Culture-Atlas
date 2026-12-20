"""Mohatta Palace, Clifton, Karachi (Ahmed Hussain Agha, 1927; a museum since 1999).

From the front views on Wikimedia Commons ("Mohotta Palace Karachi.jpg", "Mohatta Palace Karachi 2.jpg") and the
building's Wikipedia article: a two-storey block of pink Jodhpur and yellow Gizri stone on a low plinth, an octagonal
tower at each corner carrying an open chhatri and a dome, and on the roof a pavilion whose central dome is ringed by four
smaller ones. The footprint and the four tower centres are OpenStreetMap's (way 479576906, about 20 by 32 m, and ways
479576907-910); the small one-storey rear wing is way 479576911. The tall Bahria Icon Tower stands behind the palace,
slightly left, in the front views, so the entrance front is the long east-northeast side. Published: the plan (Wikipedia:
four octagonal corner towers, nine domes, central dome and four smaller). Estimated from the photographs, scaled on the
32 m front: parapet about 11.5 m, tower balconies at roof level, tower domes to about 20 m, roof pavilion to 15 m and its
central dome to about 19 m. `along` runs down the front from the north tower to the south one; `out` runs from the front
(out = -9.95) back into the building.
"""


def draw(h):
    s = h.site(162.4, 24.814275, 67.032663)
    part = h.part
    L, W = 15.85, 9.95
    p = []
    # The plinth with its front steps, and the two-storey block to the parapet.
    p.append(part(s.box(-L - 0.6, L + 0.6, -W - 0.6, W + 0.6), 0, 1.0))
    p.append(part(s.box(-L, L, -W, W), 1.0, 11.5))
    p.append(part(s.box(-2, 7, -W - 3.5, -W - 0.6), 0, 1.0))
    # The slightly projecting middle of the front with the entrance arches, and the two first-floor oriel bays.
    p.append(part(s.box(-6.3, 10.2, -W - 0.7, -W), 1.0, 11.5))
    p.append(part(s.box(10.6, 13.9, -W - 0.9, -W), 3.0, 9.5))
    p.append(part(s.box(-11.7, -7.8, -W - 0.9, -W), 3.0, 9.5))
    # The rooftop balustrade, a thin rim round the roof.
    p.append(part(s.box(-L, L, -W, -W + 0.4), 11.5, 12.5))
    p.append(part(s.box(-L, L, W - 0.4, W), 11.5, 12.5))
    p.append(part(s.box(-L, -L + 0.4, -W, W), 11.5, 12.5))
    p.append(part(s.box(L - 0.4, L, -W, W), 11.5, 12.5))
    # The four octagonal corner towers (centres as OpenStreetMap maps them): shaft, corbelled balcony, open chhatri, dome.
    for e, n in ((-14.0, 13.1), (5.6, 19.0), (14.6, -12.4), (-4.4, -18.6)):
        a, o = s.of([s.lon + e / s.k, s.lat + n / 111320])
        p.append(part(s.circle(a, o, 3.1, 8), 0, 11.5))
        p.append(part(s.circle(a, o, 3.8, 8), 11.5, 12.3))
        p.append(part(s.circle(a, o, 3.3, 8), 12.3, 13.8))
        p.append(part(s.circle(a, o, 2.6, 8), 13.8, 16.2))
        p.append(part(s.circle(a, o, 3.1, 8), 16.2, 16.8))
        p.append(part(s.circle(a, o, 2.5, 16), 16.8, 20.0, 3.2, 'dome'))
    # The roof pavilion, its central dome on a drum, and the four smaller domes round it.
    pa, po = 1.0, -1.0
    p.append(part(s.box(pa - 6.4, pa + 6.4, po - 5.0, po + 5.0), 11.5, 15.0))
    p.append(part(s.box(pa - 6.8, pa + 6.8, po - 5.4, po + 5.4), 14.6, 15.2))
    p.append(part(s.circle(pa, po, 3.2, 16), 15.2, 16.0))
    p.append(part(s.circle(pa, po, 3.0, 20), 16.0, 19.2, 3.2, 'dome'))
    for da in (-4.3, 4.3):
        for do in (-3.0, 3.0):
            p.append(part(s.circle(pa + da, po + do, 1.8, 12), 15.2, 15.8))
            p.append(part(s.circle(pa + da, po + do, 1.7, 16), 15.8, 17.9, 2.1, 'dome'))
    # The one-storey wing at the back, as OpenStreetMap maps it.
    wing = [(-16.1, 0.7), (-13.3, -10.0), (-7.9, -8.5), (-10.6, 2.1)]
    p.append(part([[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in wing + wing[:1]], 0, 5.0))
    # The ground it covers: OpenStreetMap's outline of the main block.
    o = [[67.0325216, 24.8143839], [67.0327096, 24.814438], [67.0328047, 24.8141659], [67.0326167, 24.8141117],
         [67.0325216, 24.8143839]]
    # Its mark: the front with a domed tower at each end and the domed pavilion on the roof.
    mark = ['.#.......#.',
            '###..#..###',
            '###.###.###',
            '.#.#####.#.',
            '###########',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from the garden in front: the camera looks west-southwest at the entrance front.
    return {'o': [o], 'p': p, 'v': 252, 'g': mark}
