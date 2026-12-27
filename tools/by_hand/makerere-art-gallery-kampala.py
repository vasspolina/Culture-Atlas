"""Makerere Art Gallery, Makerere University, Kampala (1969, paid for by the Gulbenkian Foundation).

From photographs of the entrance front (Contemporary And, 2011; Wikimedia Commons, 2019; the gallery's own blog) and
Esri's aerial view, which is dark. One tall storey: four bays of white panels between brick piers on a brick plinth,
the glazed entrance in the last bay on the right up broad steps, and a deep corrugated band right round the roof's edge.
A lower wing with a red pitched roof runs back from the middle.

Measured: the outline, from OpenStreetMap (main block 19 by 10 m, wing 14 by 11 m), which the aerial view bears out. The
front in the photographs is about 19 m long with nothing standing forward of it, and only the west side fits that.
Estimated from the doors: 5 m to the top of the band, plinth 0.9 m; the wing's height (5 m) was not seen from the
ground. `along` runs north with the front, `out` east, away from it.
"""


def draw(h):
    s = h.site(3.6)
    part = h.part
    a0, a1, o0, o1 = -9.3, 9.75, -5.55, 4.5
    p = [part(s.box(a0, a1, o0, o1), 0, 4.2)]
    p.append(part(s.box(a0 - 0.5, a1 + 0.5, o0 - 0.6, o1 + 0.3), 4.0, 5.0))
    # Plinth, piers and the panels' lower edge on the front.
    p.append(part(s.box(a0 + 4.9, a1 + 0.1, o0 - 0.12, o0), 0, 0.9))
    for a in (a0 + 0.2, a0 + 4.9, a0 + 9.7, a0 + 14.5, a1 - 0.2):
        p.append(part(s.box(a - 0.25, a + 0.25, o0 - 0.3, o0), 0, 4.0))
    # The steps up to the door in the southern bay, wider at the bottom.
    for i, z in enumerate((0.9, 0.7, 0.5, 0.3, 0.15)):
        p.append(part(s.box(a0 - 0.2, a0 + 5.0 + 0.7 * i, o0 - 1.6 - 0.8 * i, o0 - (0.3 if i == 0 else 0.8 + 0.8 * i)), 0, z))
    p.append(part(s.box(a0 - 0.9, a0 - 0.2, o0 - 3.2, o0 - 0.3), 0, 1.2))
    # The wing.
    wing = [[3.8, -6.6], [18.5, -6.7], [18.8, 4.4], [4.6, 4.8]]
    k = s.k
    ring = [[round(s.lon + e / k, 6), round(s.lat + n / 111320, 6)] for e, n in wing]
    p.append(part(ring + [ring[0]], 0, 5.0, 1.9, 'gabled'))
    out = [(-6.1, -8.9), (-4.9, 10.1), (5.1, 9.4), (4.8, 4.8), (18.8, 4.4), (18.5, -6.7), (4.1, -6.3), (3.9, -9.6)]
    o = [[round(s.lon + e / k, 6), round(s.lat + n / 111320, 6)] for e, n in out]
    mark = ['###########',
            '###########',
            '...........',
            '#.##.##.###',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '#########.#',
            '.......####',
            '......#####']
    return {'o': [o + [o[0]]], 'p': p, 'v': 85, 'g': mark}
