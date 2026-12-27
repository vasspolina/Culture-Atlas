"""Boston Athenaeum, 10 1/2 Beacon Street, Boston (Edward Clarke Cabot, 1847-49; upper floors Bigelow & Wadsworth, 1913-14).

A sandstone palazzo front on Beacon Street with a sloping metal roof behind its parapet, and above and behind that the
taller block of the two floors added in 1913, round at its east end, over the Granary Burying Ground. Sources:
OpenStreetMap's outline; the City of Boston's roofprints, which put the front roof at 84.9 ft (25.9 m) and the block
behind at 128 ft (39.1 m) above Beacon Street; photographs of the front (c. 1902 and 1980, in the 2020 application to the
Beacon Hill commission; SAH Archipedia) and Esri's aerial view, from which the setback, the round end and the roof
structures are measured.
Measured: the plan, the setback of 8 m, those two heights. Estimated from the photographs: the front's parapet (19.8 m),
the top of the upper wall (34.4 m; the 39.1 m is taken as the plant rooms on the roof) and the low rear wing (6 m).
The burying ground lies about 2.4 m below Beacon Street; the ground is drawn level. No photograph of the rear was seen.
`along` runs up the front from southwest to northeast; `out` runs from the street back to the burying ground.
"""


def draw(h):
    b = 64.6
    s = h.site(b, 42.357909304, -71.062040624)
    part = h.part
    a0, a1 = -16.3, 18.0
    m = (a0 + a1) / 2
    f, setb, r = -14.3, -6.2, 4.7        # the front, the upper block's wall, the rear wall
    p = []
    # The front of 1849: a rusticated ground floor, a tall upper order, cornice and parapet; the middle bay stands forward.
    p.append(part(s.box(a0, a1, f, setb), 0, 17.8))
    p.append(part(s.box(a0 - 0.1, a1 + 0.1, f - 0.25, f), 7.2, 7.8))
    p.append(part(s.box(m - 4.2, m + 4.2, f - 0.5, f), 0, 17.8))
    p.append(part(s.box(a0 - 0.2, a1 + 0.2, f - 0.8, setb), 17.8, 18.5))
    p.append(part(s.box(m - 4.5, m + 4.5, f - 1.3, f - 0.8), 17.8, 18.5))
    p.append(part(s.box(a0, a1, f, f + 0.7), 18.5, 19.8))
    p.append(part(s.box(m - 4.2, m + 4.2, f - 0.5, f), 18.5, 19.8))
    # The paired pilasters of the middle bay and the three on each side.
    for a in (m - 3.6, m - 2.5, m + 2.5, m + 3.6):
        p.append(part(s.box(a - 0.35, a + 0.35, f - 0.8, f - 0.5), 7.8, 17.8))
    for c in (-1, 1):
        for d in (8.0, 12.0, 16.2):
            p.append(part(s.box(m + c * d - 0.45, m + c * d + 0.45, f - 0.3, f), 7.8, 17.8))
    p.append(part(s.box(m - 2.0, m + 2.0, f - 1.0, f - 0.5), 0, 6.6))                         # the doorway
    # The roof behind the parapet slopes up to the wall of the upper block.
    p.append([[s.box(a0, a1, f + 0.7, setb)], 18.5, 25.9, 6.6, 'skillion', b - 90 + 360, 0])
    # The upper block, with its round east end.
    end = [(19.7, -6.0), (20.8, -5.2), (21.7, -4.0), (22.2, -2.6), (22.3, -0.9), (21.8, 0.7), (21.0, 2.1), (21.4, 3.4), (19.0, r)]
    block = [(a0, setb), (18.2, setb)] + end + [(-13.6, r)]
    p.append(part(s.ring(block), 0, 33.0))
    big = [(a0 - 0.3, setb - 0.5), (18.3, setb - 0.5)] + [(a + 0.4, o + (0.4 if o > 0 else -0.3)) for a, o in end] + [(-13.7, r + 0.5)]
    p.append(part(s.ring(big), 33.0, 33.6))                                                   # its cornice
    p.append(part(s.ring(block), 33.6, 34.4))
    # What stands on the roof, placed from the aerial view.
    p.append(part(s.box(-12.7, -3.4, -4.1, 4.2), 34.4, 39.1))
    p.append(part(s.box(4.1, 18.4, 0.2, 3.5), 34.4, 37.4))
    p.append(part(s.box(-2.1, 2.2, -3.9, -1.3), 34.4, 37.0))
    p.append(part(s.box(-2.1, 2.3, 0.9, 3.3), 34.4, 37.0))
    p.append(part(s.box(3.0, 11.6, -3.9, -2.1), 34.4, 36.4))
    p.append(part(s.box(12.5, 18.8, -3.6, -1.7), 34.4, 36.4))
    # The low wing behind the west end, against the graves.
    wing = [(-13.6, r), (-3.7, r), (-4.6, 6.2), (-6.0, 7.2), (-7.5, 7.7), (-9.3, 8.0), (-9.4, 9.5), (-13.3, 11.2)]
    p.append(part(s.ring(wing), 0, 6.0))
    # The stone balustrade of the front terrace.
    p.append(part(s.box(a0, m - 2.4, f - 3.0, f - 2.7), 0, 1.1))
    p.append(part(s.box(m + 2.4, a1, f - 3.0, f - 2.7), 0, 1.1))
    o = s.ring([(a0, f), (a1, f), (18.2, setb)] + end + wing[1:])
    mark = ['.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 128, 'g': mark}
