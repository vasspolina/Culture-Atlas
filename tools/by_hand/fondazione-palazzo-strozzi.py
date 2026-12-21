"""Fondazione Palazzo Strozzi, Florence: the Palazzo Strozzi (for Filippo Strozzi, begun 6 August 1489; wooden model
by Giuliano da Sangallo, design credited by Vasari to Benedetto da Maiano; works directed from 1490 by Simone del
Pollaiolo, il Cronaca, who built the crowning cornice, 1502, and the courtyard, 1503; restored by Giuseppe Poggi
1863 to 1865 and by Ugo Giovannozzi 1938 to 1940). The foundation, set up in 2006, runs the whole palace, so the
record stands for the whole building.

The palace stands free on its block: Via de' Tornabuoni to the west, Via degli Strozzi to the north and Piazza degli
Strozzi to the south, each with a rusticated front and a portal; the plain fourth side faces the private Vicolo degli
Strozzi to the east. There is no mapped file; the outline and the courtyard are OpenStreetMap's (relation 2951949,
"Palazzo Strozzi", fetched from the OSM API on 21 Dec 2026), a near-rectangle of about 57 by 44 m that matches the
published plan, symmetrical on both axes. Sources: it.wikipedia and en.wikipedia (floors, streets, history), the
foundation's history pages, and the well-known views of the corner of Via de' Tornabuoni and Via degli Strozzi.

Published: three storeys divided by string courses; a rusticated bench (panca di via) round the foot; the great
cornice on a tall plain frieze, left unfinished, so that it stops part-way along Via degli Strozzi. Estimated: the
walls to the top of the cornice at 32 m (ground floor to the first string course 12.5 m, piano nobile to 21.5 m,
top storey and frieze above), the cornice 1.6 m deep projecting 2.2 m, tiled hipped roofs over the four wings round
the courtyard rising 3.5 m. The cornice is drawn along the whole west front and the western halves of the north and
south fronts; how far it runs on the piazza side is an estimate.

`along` runs east (bearing 90), from the Tornabuoni front (along -47) to the vicolo (along 10); `out` runs south,
from the Via degli Strozzi front (out -53) to the piazza front (out -8.5). The courtyard lies at along -26.6 to
-11.4, out -34.9 to -26.3. The pin stands in Piazza degli Strozzi about 9 m south of the palace's south front.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    W, E, N, S = -47.0, 10.2, -53.0, -8.5          # the fronts, in along / out
    cW, cE, cN, cS = -26.6, -11.4, -34.9, -26.3    # the courtyard
    TOP, ROOF = 32.0, 3.5

    outline = s.ring([(-46.6, -8.5), (7.3, -9.1), (10.3, -9.1), (10.1, -31.2), (9.8, -53.1), (-18.6, -52.8),
                      (-47.1, -52.5), (-46.9, -30.5)])
    court = s.box(cW, cE, cN, cS)

    def grown(d):
        return s.box(W - d, E + d, N - d, S + d)

    p = []
    # The four wings round the courtyard, each under its own hipped roof.
    p.append(part(s.box(W, E, S - 17.8, S), 0, TOP + ROOF, ROOF, 'hipped'))     # piazza wing (south)
    p.append(part(s.box(W, E, N, cN), 0, TOP + ROOF, ROOF, 'hipped'))           # Via degli Strozzi wing (north)
    p.append(part(s.box(W, cW, N, S), 0, TOP + ROOF, ROOF, 'hipped'))           # Tornabuoni wing (west)
    p.append(part(s.box(cE, E, N, S), 0, TOP + ROOF, ROOF, 'hipped'))           # vicolo wing (east)
    # The stone bench round the foot and the two string courses.
    p.append(part(grown(0.6), 0, 0.6))
    p.append(part(grown(0.35), 12.5, 13.1))
    p.append(part(grown(0.35), 21.5, 22.1))
    # The great cornice: the whole Tornabuoni front, and the western halves of the north and south fronts.
    c, mid = 2.2, -18.4
    p.append(part(s.box(W - c, W + 3, N - c, S + c), TOP - 1.6, TOP))
    p.append(part(s.box(W + 3, mid, N - c, N + 3), TOP - 1.6, TOP))
    p.append(part(s.box(W + 3, mid, S - 3, S + c), TOP - 1.6, TOP))

    mark = [
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '###########',
        '#.#.#.#.#.#',
        '#.........#',
        '###########',
        '#.#.#.#.#.#',
        '#....#....#',
        '#...###...#',
    ]
    return {'o': [outline, court], 'p': p, 'v': 120, 'g': mark}
