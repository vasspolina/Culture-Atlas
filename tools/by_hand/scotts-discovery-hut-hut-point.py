"""Discovery Hut, Hut Point, Ross Island (designed by Professor J. W. Gregory, prefabricated by James Moore of Sydney;
put up in February 1902 by Scott's Discovery Expedition).

From the outline OpenStreetMap maps (way 329705242, "Discovery Hut": a square of 11.6 by 11.8 m, its sides running
54 and 144 degrees) and photographs on Wikimedia Commons: "Scott hut mcmurdo.jpg" and "Scott Hut and McMurdo
Station.jpg" (the windowed southwest face, with McMurdo Station behind), "Scotts Hut Antarctica.jpg" (the same face in
snow), "Scott's Discovery Hut.jpg" (the northeast verandah, looking out over McMurdo Sound) and "Hut Point Aerial,
Antarctica.jpg". Wikipedia and the Antarctic Heritage Trust say only that the hut is square, with a pyramidal roof on a
central post and verandahs on three sides; no dimensions are published. The photographs show one low pyramidal roof
over the whole square, verandahs included, carried on posts on the northwest, northeast and southeast sides, and the
southwest wall (two windows and a door) standing at the roof's edge. The northwest verandah has a boarded valance under
its eave. Estimated from the photographs: walls 2.5 m to the eave, the fascia 0.3 m deep, the apex at 4.5 m (a pitch
of about 19 degrees), the verandahs 1.9 m deep, the stovepipe to 5.3 m.

`along` runs along the southwest face from its south corner to its west corner (bearing 324); `out` runs into the
building, to the northeast. The roof's square is along 0 to 11.6, out 0 to 11.8. The record's pin lies about 3.6 m
south-southwest of the east corner, just off the building; the hut's middle is at -77.845786, 166.641426.
"""


def draw(h):
    s = h.site(324, -77.8458593, 166.6413672)
    part = h.part
    A, O = 11.6, 11.8       # the roof's square
    v = 1.9                 # verandah depth on the northwest, northeast and southeast sides
    eave = 2.5
    p = []
    # The enclosed room: its southwest wall at the roof's edge, the other three set back behind the verandahs.
    p.append(part(s.box(v, A - v, 0, O - v), 0, eave))
    # The roof over the whole square: a fascia band round the eave, then the low pyramid to the central post's top.
    p.append(part(s.box(0, A, 0, O), eave - 0.3, 4.5, 4.5 - eave, 'pyramidal'))
    # Verandah posts along the three open sides (one at each corner and between).
    t = 0.18
    posts = [(0, 0), (A, 0), (A, O), (0, O)]
    posts += [(A, O * f) for f in (0.25, 0.5, 0.75)]          # northwest side
    posts += [(A * f, O) for f in (0.25, 0.5, 0.75)]          # northeast side
    posts += [(0, O * f) for f in (0.25, 0.5, 0.75)]          # southeast side
    for a, o in posts:
        a = min(max(a, t), A - t)
        o = min(max(o, t), O - t)
        p.append(part(s.box(a - t, a + t, o - t, o + t), 0, eave - 0.3))
    # The boarded valance under the northwest verandah's eave.
    p.append(part(s.box(A - 0.12, A, 0, O), 1.3, eave - 0.3))
    # The stovepipe, on the roof's northwest slope near the top.
    p.append(part(s.box(7.4, 7.7, 5.5, 5.8), 3.6, 5.3))
    o = s.box(0, A, 0, O)
    # Its mark: the windowed face as seen from the southwest, the open verandah bays at either end under the low pyramid.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#######.#',
            '#.##.#.##.#',
            '#.#######.#',
            '#.#######.#']
    # The camera looks east-northeast at the southwest face, with the northwest verandah at its left, as in the photographs.
    return {'o': [o], 'p': p, 'v': 72, 'g': mark}
