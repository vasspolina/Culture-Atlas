"""Villa Medicea, Cerreto Guidi: a plain two-storey block under a low hipped roof, set on a brick terrace above the square, which is climbed by the "Medici
bridges": two pairs of long stair ramps, one before the other, meeting in front of the villa.

Measured, from Tuscany's open data (2021 1 m surface model, building survey of 2009, aerials of 2016 and 2019), counted from the square at the foot of the
ramps, 112.2 m above the sea: terrace 12.1, middle landings of the ramps 7, eaves 25.2 (13 m above the terrace), ridge 28.5. The villa is
36.5 by 18.6 m, from the survey; the surface model lies about 1.5 m north-west of the survey here and elsewhere, so plan positions follow the survey and aerials.
Photographs seen: the front from the square and from the air (several), both ends of the front, the ramps close to.
Estimated: the parapets of the ramps (1 m), the exact foot of the lower flights (about 1 m).
The hill is not drawn: at the back and on both sides the villa stands on ground level with the terrace, so only some 13 m of it shows there.
Left out: chimneys, the garden, the gallery to the church, the church.

`along` runs south (bearing 178.1), `out` west to the square, which the front faces.
"""


def draw(h):
    s = h.site(178.1, 43.758631, 10.87905)
    b, part = s.box, h.part
    T, M, c = 12.1, 7, -.4                              # terrace, middle landings, axis of the ramps
    p = [part(b(-18, 18.5, -26.4, -7.8), 0, 25.2), part(b(-19.5, 20, -27.9, -6.3), 25.2, 28.5, 3.3, 'hipped'),
         part(b(-24.3, 22, -7.8, 7), 0, T), part(b(-24.3, c - 4, 6.4, 7), T, T + .8), part(b(c + 4, 22, 6.4, 7), T, T + .8),
         part(b(c - 4, c + 4, 7, 12.3), 0, T), part(b(c - 4, c + 4, 11.8, 12.3), T, T + 1)]

    def flight(x0, x1, o0, o1, high, low, sign):
        """Falls from x0 to x1, measured from the axis on the side given by sign."""
        for lo, hi, up in ((o0, o1 - .5, 0), (o1 - .5, o1, 1)):
            q = part(b(min(c + sign * x0, c + sign * x1), max(c + sign * x0, c + sign * x1), lo, hi), 0, high + up, high - low, 'skillion')
            q[5] = 178.1 if (x1 > x0) == (sign > 0) else 358.1
            p.append(q)
    for sign, end in ((-1, -24.3), (1, 22)):
        flight(4, 17, 7, 12.3, T, M, sign)
        flight(17, 7.5, 12.3, 16.6, M, .1, sign)
        x = c + sign * 17
        p.append(part(b(min(x, end), max(x, end), 7, 16.6), 0, M))
        p.append(part(b(min(x, end), max(x, end), 16.1, 16.6), M, M + 1))
    return {'o': [s.ring([(-24.3, -7.8), (-18, -7.8), (-18, -26.4), (18.5, -26.4), (18.5, -7.8), (22, -7.8), (22, 16.6), (-24.3, 16.6)])], 'p': p, 'v': 75,
            'g': ['..#######..',
                  '.#########.',
                  '..#.#.#.#..',
                  '..#######..',
                  '..#.#.#.#..',
                  '###########',
                  '####.#.####',
                  '##.#####.##',
                  '#.#######.#',
                  '##.#####.##',
                  '####.#.####']}
