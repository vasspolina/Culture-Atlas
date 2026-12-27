"""Rodin Museum, 2151 Benjamin Franklin Parkway, Philadelphia (Paul Cret and Jacques Greber, opened 1929).

Sources: OpenStreetMap's outline (26.9 m of front, 22 m deep) and its raised glass roof; the City of Philadelphia's
building footprints, which give about 41 ft (12.5 m) for the building and 43.5 ft (13.3 m) for its highest point;
photographs of the front (SAH Archipedia, Metropolis, the museum's own site) and Esri's aerial view.
Measured: the plan and those two heights. Read off the front photograph, scaled by its width: the plinth, the loggia
7.2 m wide and 8 m high with its two columns, the cornice, the balustrades and the raised middle with the name on it.
Estimated: the depth of the loggia and the shape of the raised roof. The garden, its pool and the Meudon gate by the
Parkway are left out; the garden lies about 2.5 m below the terrace, which is taken as the ground here.
`along` runs along the front from northwest to southeast; `out` runs from the building towards the Parkway.
"""


def draw(h):
    s = h.site(135.6, 39.961910844, -75.173947173)
    part = h.part
    a0, a1, o0, o1 = -15.1, 11.8, -12.3, 9.8
    m = (a0 + a1) / 2
    p = []
    p.append(part(s.box(a0 - 0.3, a1 + 0.3, o0 - 0.3, o1 + 0.3), 0, 1.0))                     # the plinth
    lo, back = 3.6, o1 - 4.0
    p.append(part(s.box(a0, a1, o0, back), 1.0, 9.6))                                         # the galleries
    p.append(part(s.box(a0, m - lo, back, o1), 1.0, 9.6))                                     # the front, either side of the loggia
    p.append(part(s.box(m + lo, a1, back, o1), 1.0, 9.6))
    p.append(part(s.box(m - lo, m + lo, back, o1), 8.0, 9.6))                                 # over the loggia
    for c in (-2.0, 2.0):
        p.append(part(s.circle(m + c, o1 - 0.7, 0.48, 14), 1.0, 8.0))                         # its two columns
    p.append(part(s.box(m - 2.0, m + 2.0, back, back + 0.4), 1.0, 7.2))                       # the Gates of Hell
    for i in range(3):                                                                        # the steps
        p.append(part(s.box(m - lo, m + lo, o1 + 0.3, o1 + 1.5 - 0.4 * i), i * 0.3, (i + 1) * 0.3))
    p.append(part(s.box(a0 - 0.6, a1 + 0.6, o0 - 0.6, o1 + 0.6), 9.6, 10.2))                  # the cornice
    t = 0.5                                                                                   # the parapet, a wall round a flat roof
    for b in ((a0, a1, o1 - t, o1), (a0, a1, o0, o0 + t), (a0, a0 + t, o0 + t, o1 - t), (a1 - t, a1, o0 + t, o1 - t)):
        p.append(part(s.box(*b), 10.2, 11.5))
    p.append(part(s.box(m - 4.7, m + 4.7, o1 - 1.0, o1 + 0.15), 10.2, 12.5))                  # its raised middle
    p.append(part(h_ring(s), 10.2, 13.3, 1.2, 'hipped'))                                      # the roof light of the main gallery
    mark = ['...#####...',
            '###########',
            '...........',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 46, 'g': mark}


def h_ring(s):
    k = s.k
    pts = [(-9.1, 5.6), (2.7, -6.5), (9.9, 0.5), (-2.0, 12.6)]      # OpenStreetMap's, metres east and north of the pin
    r = [[round(s.lon + e / k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
    return r + [r[0]]
