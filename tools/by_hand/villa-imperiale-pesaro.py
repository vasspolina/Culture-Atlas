"""Villa Imperiale, Monte San Bartolo, Pesaro: the old square villa with its court and tower, and, joined to it by a bridge, Girolamo Genga's wing,
set into the hillside: an arcaded front, a sunken court behind it, roof terraces with corner loggias.

Plan: the region's 1:10,000 map (OpenStreetMap has one rough outline round everything), checked against its aerial of 2022 and Esri's of 2023 to 2025.
No open roof heights exist for the Marche. Heights are solved from three aerial photographs together, whose viewpoints were found from the mapped
corners; they agree to about 1 m and give, above the yard between the two buildings: villa eaves 8.7, ridge 11.7, tower 27.5, Genga's terrace 16.2,
the eaves of the loggias on it 21.3, the bridge 15.5, the floor of the court about 7 and its retaining wall 12.7. The tower's plan comes from the
same solution. The ground falls about 3 m to the villa's south front and rises behind; it is drawn level at the yard.
Estimated: the depth of the arcades, the number of bays hidden by trees (five taken), the arches drawn square, the small pavilions at the far corners.
Left out: the gardens, the balustrades, the terrace below the villa.

Two frames: `a` runs along the villa's west front (nearly north), `b` square to Genga's front; `out` runs east in both.
"""


def draw(h):
    a = h.site(8.2, 43.921043, 12.87925)
    b = h.site(2.3, 43.92143, 12.87905)
    part = h.part

    def lean(s, turn, ring, high, low, falls):
        q = part(s.ring(ring), low, high, high - low, 'skillion')
        q[5] = (falls + turn) % 360
        return q
    # the villa: four ranges round the court
    E, R = 8.7, 11.7
    S, N, W, O = -16, 14.6, -16.5, 15.4          # walls
    s, n, w, o = -7.6, -.2, -4.2, 3              # court
    rs, rn, rw, ro = -12, 9.6, -11.6, 10.4       # ridge
    x = .6
    p = [part(a.box(S, N, W, w), 0, E), part(a.box(S, N, o, O), 0, E), part(a.box(S, s, w, o), 0, E), part(a.box(n, N, w, o), 0, E)]
    p += [lean(a, 8.2, [(S - x, W - x), (N + x, W - x), (rn, rw), (rs, rw)], R, E, 270),
          lean(a, 8.2, [(S - x, O + x), (N + x, O + x), (rn, ro), (rs, ro)], R, E, 90),
          lean(a, 8.2, [(S - x, W - x), (S - x, O + x), (rs, ro), (rs, rw)], R, E, 180),
          lean(a, 8.2, [(N + x, W - x), (N + x, O + x), (rn, ro), (rn, rw)], R, E, 0),
          lean(a, 8.2, [(s, w), (n, w), (rn, rw), (rs, rw)], R, E, 90),
          lean(a, 8.2, [(s, o), (n, o), (rn, ro), (rs, ro)], R, E, 270),
          lean(a, 8.2, [(s, w), (s, o), (rs, ro), (rs, rw)], R, E, 0),
          lean(a, 8.2, [(n, w), (n, o), (rn, ro), (rn, rw)], R, E, 180)]
    p += [part(a.box(-5.1, -.1, 9.2, 15), 0, 21.8), part(a.box(-5.6, .4, 8.7, 15.5), 21.8, 27.5)]
    # the bridge, over its passage
    p += [part(b.box(-28, -24.2, 11.8, 16.2), 0, 7), part(b.box(-28, -16.5, 11.8, 16.2), 7, 14.6), part(b.box(-28.3, -16.5, 11.5, 16.5), 14.6, 15.5, .9, 'hipped')]
    # Genga's wing: arcade to the yard, three arches to the court, terrace on top
    T, F, B, L, Q = 16.2, -16.5, -5, -15, 13.4
    p += [part(b.box(-12.5, B - 4, L, Q), 0, T), part(b.box(F, -12.5, L, Q), 6.2, T), part(b.box(B - 4, B, L, Q), 12, T),
          part(b.box(B - 4, B, L, -6.7), 0, 12), part(b.box(B - 4, B, 2.9, Q), 0, 12), part(b.box(B - 4, B, -6.7, 2.9), 0, 7)]
    edge = [L, -14.6, -10.8, -8.9, -5.1, -3.3, .5, 2.3, 6.1, 7.9, 11.7, Q]
    p += [part(b.box(F, -12.5, edge[i], edge[i + 1]), 0, 6.2) for i in range(0, 12, 2)]
    p += [part(b.box(B - .8, B, c - .4, c + .4), 7, 12) for c in (-3.5, -.3)]
    # arms of the terrace round the court, which lies between them and a retaining wall
    p += [part(b.box(F, 20.4, Q, 17.8), 0, T), part(b.box(F, 20.6, -21.5, L), 0, T),
          part(b.box(B, 6.8, L, Q), 0, 7), part(b.box(6.8, 20.4, L, Q), 0, 12.7)]
    # west end of the front, standing forward
    p += [part(b.box(-22.5, F, -21.5, L), 0, T), part(b.box(-27.5, -22.5, -23.6, -14.8), 0, T)]
    # loggias on the terrace: the east one open in three arches
    p += [part(b.box(F, -5.3, 17.6, 18.4), T, 20), part(b.box(F, -5.3, 13.4, 18.4), 20, 21.3)]
    p += [part(b.box(c, c + d, 13.4, 14.2), T, 20) for c, d in ((F, 1.2), (-12.8, 1), (-9.9, 1), (-6.5, 1.2))]
    p += [part(b.box(F - .4, -4.9, 13, 18.8), 21.3, 22.5, 1.2, 'hipped'),
          part(b.box(-19, F, 13.4, 16), 15, 18.8),
          part(b.box(F, -5.3, -21.3, -16), T, 21.3), part(b.box(F - .4, -4.9, -21.7, -15.6), 21.3, 22.7, 1.4, 'hipped'),
          part(b.box(20.2, 24, 11.8, 18), 0, 20.8), part(b.box(19.9, 24.3, 11.5, 18.3), 20.8, 21.8, 1, 'hipped'),
          part(b.box(20.6, 24.4, -22.7, -15.5), 0, 20.8), part(b.box(20.3, 24.7, -23, -15.2), 20.8, 21.8, 1, 'hipped')]
    wing = [(-27.5, -23.6), (-22.5, -23.6), (-22.5, -21.5), (20.6, -21.5), (20.6, -22.7), (24.4, -22.7), (24.4, -15.5), (20.6, -15), (20.4, 11.8), (24, 11.8),
            (24, 18), (-16.5, 18), (-16.5, 16.2), (-28, 16.2), (-28, 11.8), (-16.5, 11.8), (-16.5, -14.8), (-27.5, -14.8)]
    return {'o': [a.box(S, N, W, O), b.ring(wing)], 'p': p, 'v': 48,
            'g': ['........##.',
                  '........##.',
                  '##....#.##.',
                  '#.#...#.##.',
                  '#######.##.',
                  '#.#.#.#.##.',
                  '######.####',
                  '#.#.#.#####',
                  '#.#.#.#.#.#',
                  '#.#.#.#####']}
