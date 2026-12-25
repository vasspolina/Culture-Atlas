"""Fondazione Palazzo Strozzi, Florence: the Palazzo Strozzi (for Filippo Strozzi, begun 6 August 1489; wooden model
by Giuliano da Sangallo, design credited by Vasari to Benedetto da Maiano; works directed from 1490 by Simone del
Pollaiolo, il Cronaca, who built the crowning cornice, 1502, and the courtyard, 1503; restored by Giuseppe Poggi
1863 to 1865 and by Ugo Giovannozzi 1938 to 1940). The foundation, set up in 2006, runs the whole palace, so the
record stands for the whole building.

The palace stands between Via de' Tornabuoni to the west, Via degli Strozzi to the north and Piazza degli Strozzi to the
east, each with a rusticated front and a portal; the plain fourth side faces the narrow Vicolo degli Strozzi to the
south. Three storeys divided by string courses, a stone bench round the foot, and the great cornice, never finished: it
crowns the whole piazza front and the eastern half of the front on Via degli Strozzi, and stops there. The other half
and the Tornabuoni front have only its lower mouldings, with a plain wall above them. The roof is a high ring over the
outer rooms, falling inward from the west, north and east fronts and ridged along the south, and a lower ring of roof
round the courtyard.

Plan: the outline and the courtyard are OpenStreetMap's (relation 2951949, "Palazzo Strozzi"), about 57 by 44 m. They
match the Regione Toscana orthophoto of 2009, where the outer line is the edge of the roof and the cornice, so the walls
are drawn inside it. The same orthophoto gives the place where the cornice stops, the two rings of roof and the ridge.
Heights: the regional surface model of 2021 (1 m, from aerial photographs) over the regional ground model (47.8 m): the
outer edge of the roof 33.5 m, its inner edge 31.8 m, the south ridge 33.8 m, the roof round the courtyard about 26 m.
The surface model reads streets up to 2 m too high, so these may be a metre or two out.
Checked against photographs on Wikimedia Commons: from the corner of Via de' Tornabuoni and Via degli Strozzi ("North and
West facade"), the broken cornice ("cornicione interrotto"), the piazza front ("View East"), from the campanile of the
cathedral ("from Giotto's Bell Tower"), and the roof and unfinished west top from the south-west ("Hotel beacci
tornabuoni, terrazza, vista 06", "Torre dei gianfigliazzi, veduta sulla loggia").
Estimated: the string courses (12.5 and 22 m) and the depth of the cornice (3 m), by proportion from the photographs; its
projection (2 m); the slope of the roof round the courtyard.

`along` runs east (bearing 90), from the Tornabuoni front (along -47) to the piazza front (along 10); `out` runs south,
from the Via degli Strozzi front (out -53) to the vicolo (out -8.5). The courtyard lies at along -26.6 to -11.4, out
-34.9 to -26.3. The frame starts at 43.771, 11.252, about 9 m south of the palace; the pin is in the palace.
"""


def draw(h):
    s = h.site(90, 43.771, 11.252)
    part = h.part
    outline = s.ring([(-46.6, -8.5), (7.3, -9.1), (10.3, -9.1), (10.1, -31.2), (9.8, -53.1), (-18.6, -52.8),
                      (-47.1, -52.5), (-46.9, -30.5)])
    W, E, N, S = -46.4, 8.0, -51.0, -8.7           # the walls
    xW, xE, yN, yS = -34.6, -3.1, -40.8, -22.0     # the inner edge of the high ring of roof
    cW, cE, cN, cS = -26.6, -11.4, -34.9, -26.3    # the courtyard
    court = s.box(cW, cE, cN, cS)
    EDGE, INNER, RIDGE = 33.5, 31.8, 33.8
    LOW, COURT = 26.5, 25.0
    STOP = -20.0                                   # where the great cornice breaks off on Via degli Strozzi

    def slope(pts, top, roof, bearing):
        """A wing under one slope, falling toward the bearing."""
        q = part(s.ring(pts), 0, top, roof, 'skillion')
        q[5] = bearing
        return q

    p = []
    # The high ring: three wings falling inward, and the south wing with a ridge.
    p.append(slope([(W, N), (E, N), (xE, yN), (xW, yN)], EDGE, EDGE - INNER, 180))
    p.append(slope([(W, N), (xW, yN), (xW, S), (W, S)], EDGE, EDGE - INNER, 90))
    p.append(slope([(E, N), (E, S), (xE, S), (xE, yN)], EDGE, EDGE - INNER, 270))
    p.append(part(s.box(xW, xE, yS, S), 0, RIDGE, 2.0, 'gabled'))
    # The low ring round the courtyard.
    p.append(slope([(xW, yN), (xE, yN), (cE, cN), (cW, cN)], LOW, LOW - COURT, 180))
    p.append(slope([(xW, yN), (cW, cN), (cW, cS), (xW, yS)], LOW, LOW - COURT, 90))
    p.append(slope([(xE, yN), (xE, yS), (cE, cS), (cE, cN)], LOW, LOW - COURT, 270))
    p.append(slope([(xW, yS), (cW, cS), (cE, cS), (xE, yS)], LOW, LOW - COURT, 0))

    def band(d, base, top):
        """A course along the three dressed fronts, d metres proud of the wall."""
        p.append(part(s.box(W - d, W, N - d, S), base, top))
        p.append(part(s.box(W, E, N - d, N), base, top))
        p.append(part(s.box(E, E + d, N - d, S), base, top))

    band(0.6, 0, 0.6)          # the bench
    band(0.35, 12.5, 13.1)     # the string courses
    band(0.35, 22.0, 22.6)
    # The lower mouldings on the unfinished fronts.
    p.append(part(s.box(W - 0.6, W, N - 0.6, S), 30.5, 31.3))
    p.append(part(s.box(W, STOP, N - 0.6, N), 30.5, 31.3))
    # The great cornice: the whole piazza front, and the eastern half of the front on Via degli Strozzi.
    for d, base, top in ((0.8, 30.5, 31.5), (2.0, 31.5, EDGE)):
        p.append(part(s.box(STOP, E, N - d, N), base, top))
        p.append(part(s.box(E, E + d, N - d, S), base, top))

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
    # Looking south-west at the corner of the piazza and Via degli Strozzi, where the great cornice runs on both fronts.
    return {'o': [outline, court], 'p': p, 'v': 220, 'g': mark}
