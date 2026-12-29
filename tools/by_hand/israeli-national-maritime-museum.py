"""Israeli National Maritime Museum, 198 Allenby Road, Haifa.

A long stone-faced box carried over a glazed ground floor, with a shorter blind wing standing out towards the street
that bears the museum's name and an iron ship. By the architect Yitzhak Yavetz (the museum's own site); the museum
moved in in 1972 or 1973.

Sources: OpenStreetMap way 171785181 (the outline); Flickr photographs of the forecourt from the south-west and of the
entrance under the box; Esri World Imagery (one flat roof, a lower strip along its north end, a plant box on the wing).
Measured: the outline (OSM). Estimated from the photographs, with the terrace railing taken as 1.05 m: glazed floor
3.2 m, wing 9.4 m, box 10 m above the forecourt. The ground falls away to the north and there is a floor below the
forecourt on that side; the drawing takes the forecourt as the ground. The lower strip at the north end (6 m) is a guess.

`along` runs up the long side (bearing 353.2, towards the sea), `out` to its right, eastwards, from the mapped
south-west corner.
"""


def draw(h):
    g = h.site(0, 32.828944, 34.972302)
    c = g.at(-19.4, 0.7)
    s = h.site(353.2, c[1], c[0])
    P = h.part
    outline = g.ring([(n, e) for e, n in [(-2.3, 5.8), (0.7, -19.4), (19.9, -17.1), (14.5, 28.3), (-4.7, 26.0),
                                          (-3.4, 15.0), (-13.4, 13.8), (-12.3, 4.6)]])
    W, L, N = 19.3, 45.7, 40.7
    p = [P(s.box(0.8, N, 1.8, W - 1.0), 0, 3.2),            # glazed ground floor, set back
         P(s.box(0, N, 0, W), 3.2, 8.2),                    # the stone box
         P(s.box(0.4, N - 0.4, 0.5, W - 0.5), 8.2, 8.8),    # the shadow gap under the roof edge
         P(s.box(0, N, 0, W), 8.8, 10.0),
         P(s.box(N, L, 0, W), 0, 6.0),                      # lower strip at the north end
         P(s.box(25.4, 34.6, -11.1, 1.0), 0, 9.4),          # the wing with the name
         P(s.box(27.0, 31.0, -8.5, -3.5), 9.4, 10.6)]       # plant box on it
    # the ship's mast on the forecourt
    p.append(P(s.circle(17.5, -3.8, 0.22, 8), 0, 9.0))
    p.append(P(s.circle(17.5, -3.8, 0.6, 10), 9.0, 9.8))
    return {
        'o': [outline],
        'p': p,
        'v': 38,
        'g': ['...........',
              '...########',
              '...#......#',
              '####......#',
              '#.##......#',
              '######.####',
              '#..#.#.#.#.',
              '#..#.#.#.#.',
              '###########'],
    }
