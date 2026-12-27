"""Museu de Arte de Joinville, Rua XV de Novembro 1400: the house of Ottokar and Ida Doerffel, built between 1854 and 1864
(the city's guide to its museums): a white villa on a slope above a pond, under tiled roofs, with an arcaded veranda and a
steep gabled bay set across its south-east corner.

The outline is OpenStreetMap's, including the bay; satellite imagery confirms the three wings round a yard open to the north
and the ridges of the east and south wings. The veranda, the bay and the height of the basement come from two photographs, from the
south-east and from across the pond. No height is published: basement 2.5 m, eaves 6.4 m, ridge 9.8 m and the bay's gable
10.8 m are estimated from the balustrade, taken as 1 m. The west wing and the yard were seen only from above, and their
heights are guesses. The ground rises to the west and hides the basement there; the model stands the house on level ground.

along runs north; out runs east, to the pond.
"""


def draw(h):
    B = 3.6
    s = h.site(B, -26.2979781, -48.8558712)
    d = h.site(135 - 90, -26.2979781, -48.8558712)       # along the front of the corner bay; out to the south-east
    part = h.part
    E, S, N, V = 12.7, -5.3, 14.4, 2.5
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    # Basement under the whole house and the veranda.
    box(S, 5.7, -7.5, E, 2.5)
    box(5.6, N, 2.2, E, 2.5)
    # Main floor, held back behind the veranda at the corner.
    box(S, 5.7, -7.5, -1.0, 6.4, 2.5)
    box(S + V, 5.7, -1.0, E - V, 6.4, 2.5)
    box(2.0, N, 2.2, E, 6.4, 2.5)
    # The veranda: parapet, pillars and the wall over the arches.
    p.append(part(s.ring([(S, -1.0), (S, E), (2.0, E), (2.0, E - 0.3), (S + 0.3, E - 0.3), (S + 0.3, -1.0)]), 2.5, 3.5))
    p.append(part(s.ring([(S, -1.0), (S, E), (2.0, E), (2.0, E - 0.4), (S + 0.4, E - 0.4), (S + 0.4, -1.0)]), 5.7, 6.4))
    for a, o in ((S + 0.25, -0.8), (S + 0.25, 2.3), (S + 0.25, 5.4), (S + 0.25, 8.5), (-0.6, E - 0.25), (1.8, E - 0.25)):
        p.append(part(s.circle(a, o, 0.28, 8), 3.5, 5.7))
    # The roofs: east wing hipped at the corner and gabled at its far end, south wing, west wing.
    p.append([[s.box(S - 0.5, N + 0.3, 2.4, E + 0.5)], 6.3, 9.8, 3.4, 'hipped', B + 90, 0])
    p.append([[s.box(5.0, N + 0.3, 2.4, E + 0.5)], 6.3, 9.8, 3.4, 'gabled', B + 90, 0])
    p.append([[s.box(S - 0.5, 5.9, -7.9, 11.0)], 6.3, 9.8, 3.4, 'hipped', B + 180, 0])
    box(2.4, 14.8, -12.4, -3.6, 5.6)
    p.append([[s.box(2.1, 15.1, -12.7, -3.3)], 5.5, 8.4, 2.8, 'gabled', B + 90, 0])
    # The bay across the corner, open between its pillars, under the steep gable.
    pt = [d.of(q) for q in s.ring([(-3.7, 14.2), (-6.06, 11.9)])[:2]]
    m = (pt[0][0] + pt[1][0]) / 2
    f = (pt[0][1] + pt[1][1]) / 2
    w = 1.9
    p.append(part(d.box(m - w, m + w, f - 3.2, f), 0, 3.5))
    for a in (m - w + 0.25, m + w - 0.25):
        for o in (f - 0.25, f - 2.4):
            p.append(part(d.circle(a, o, 0.28, 8), 3.5, 5.9))
    p.append(part(d.box(m - w, m + w, f - 3.2, f), 5.9, 7.1))
    p.append([[d.box(m - w - 0.25, m + w + 0.25, f - 6.5, f + 0.2)], 7.0, 10.8, 3.7, 'gabled', 45, 0])
    outer = s.ring([(2.4, -12.4), (14.8, -12.4), (14.8, -3.6), (5.7, -3.6), (5.7, 2.2), (N, 2.2), (N, E), (-2.3, E), (-3.7, 14.2),
                    (-6.06, 11.9), (S, 9.1), (S, -7.5), (0, -7.5), (2.4, -7.5)])
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '...##.##...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': [outer], 'p': p, 'v': 315, 'g': mark}
