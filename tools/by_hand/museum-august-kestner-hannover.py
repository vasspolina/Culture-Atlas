"""Museum August Kestner, Platz der Menschenrechte 3, Hannover: a plain block beside the New Town Hall, two storeys of white concrete grid
over a stone ground floor, a stone band along the roof edge, a set-back roof storey, and a curved white screen round the entrance.

Measured: plan, Lower Saxony's open LoD2 building model, which agrees with the state's 20 cm aerial and OpenStreetMap to about 0.3 m; heights
above the pavement at the entrance, the state's open 1 m surface model (edge of the roof 15.3 m, roof storey 18.0, entrance screen 3.5).
Worked out from a frontal photograph, within about 0.3 m: top of the stone ground floor 4.2 m, line between the two grid storeys 9.2, lower edge
of the stone band 14.1.
Estimated: the small setbacks between stone and grid. The grid itself, windows, roof lights and the red strip are left out.

`along` runs north with the front (bearing 16.3), `out` runs to the square.
"""


def draw(h):
    s = h.site(16.3, 52.368099, 9.736265)
    r, b, part = s.ring, s.box, h.part
    p = [part(b(-18.6, 19.0, -16.6, 16.2), 0, 4.2),
         part(b(-18.8, 19.2, -16.8, 16.4), 4.2, 9.2),
         part(b(-18.8, 19.2, -16.8, 16.4), 9.2, 14.1),
         part(b(-18.7, 19.1, -16.7, 16.3), 14.1, 15.3),
         part(b(-6.8, 3.9, -8.4, 8.4), 15.3, 18.0)]
    # the entrance: a short porch behind a screen curved in plan
    p += [part(b(4.5, 6.7, 16.0, 18.0), 0, 3.5),
          part(r([(1.5, 19.6), (2.9, 18.4), (4.0, 17.9), (5.6, 17.7), (7.5, 18.0), (8.6, 18.6), (9.7, 19.6), (9.3, 19.9), (8.3, 19.0), (7.3, 18.5),
                  (6.3, 18.2), (5.2, 18.2), (4.1, 18.4), (3.1, 18.8), (1.9, 19.9)]), 0, 3.5)]
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '###########',
            '######..###',
            '######..###']
    o = [(-18.8, -16.8), (19.2, -16.8), (19.2, 16.4), (6.7, 16.4), (9.7, 19.6), (9.3, 19.9), (7.3, 18.5), (5.2, 18.2), (3.1, 18.8), (1.9, 19.9),
         (1.5, 19.6), (4.5, 16.4), (-18.8, 16.4)]
    # The front, a little from its north end.
    return {'o': [r(o)], 'p': p, 'v': 262, 'g': mark}
