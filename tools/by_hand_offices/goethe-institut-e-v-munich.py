"""Oskar-von-Miller-Ring 18, Munich: built for Siemens (Eduard von der Lippe and Hans Maurer, 1954-56), Goethe-Institut since 2019.

Plan: OpenStreetMap's outline, 53 by 50 m.
From photographs (Commons, "Oskar-von-Miller-Ring 18") and the description there: the arcade on round columns, four floors of
windows between concrete ribs that end above the arcade, the blank ends of the front on the ring, the set-back top floor whose
roof dips along every side and rises to the corners.
Estimated: all heights, scaled from the photographs (17.6 m to the main roof); the size of the courtyard, which is described but
not in the map; the arcade's depth. The east and south fronts were not photographed and repeat the north front.
`along` is metres east of the pin, `out` metres south of it.
"""


def draw(h):
    s = h.site(90, 48.144986, 11.574952)
    part = h.part
    plan = [(-5.6, -22.1), (42.1, -7.3), (26.8, 43.3), (-21.3, 28.3)]             # north-west, north-east, south-east, south-west
    mid = (10.5, 10.5)
    court = s.inset(plan, 14)
    def ringed(outer, inner, low, high):
        q = part(s.ring(outer), low, high)
        q[0].append(s.ring(inner))
        p.append(q)
    p = []
    soffit, roof, floor = 3.8, 17.6, 3.45
    ringed(s.inset(plan, 4.5), court, 0, soffit)
    ringed(plan, court, soffit, roof)
    for i in range(4):
        j = (i + 1) % 4
        front = s.front(plan[i], plan[j], mid)
        blank = 5.2 if i == 3 else 0.6                                         # only the front on the ring has blank ends
        bays = round((front.long - 2 * blank) / 1.75)
        step = (front.long - 2 * blank) / bays
        p.append(part(front(0, front.long, 0, 0.12), soffit, soffit + 0.6))
        p.append(part(front(0, front.long, 0, 0.2), roof - 0.5, roof))
        for n in range(4):
            z = soffit + 1.35 + floor * n
            p.append(part(front(blank, front.long - blank, 0, 0.06), z, z + 1.8))
        for n in range(bays + 1):
            x = blank + step * n
            p.append(part(front(x - 0.14, x + 0.14, 0, 0.4), soffit + 0.35, roof - 0.5))
        posts = round((front.long - 1.2) / 3.6)
        for n in range(posts):
            x, o = front.at(0.6 + (front.long - 1.2) * n / posts, -0.7)
            p.append(part(s.circle(x, o, 0.28, 10), 0, soffit))
    # The top floor: walls and roof in eight lengths a side, lowest in the middle.
    outer, inner = s.inset(plan, 3.4), s.inset(plan, 11)
    eave_out, eave_in = s.inset(plan, 2.4), s.inset(plan, 11.6)
    n = 8
    def height(t):
        return 18.9 + 2.3 * (2 * t - 1) ** 2
    def between(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for i in range(4):
        j = (i + 1) % 4
        for k in range(n):
            t0, t1 = k / n, (k + 1) / n
            low = min(height(t0), height(t1))
            p.append(part(s.ring([between(outer[i], outer[j], t0), between(outer[i], outer[j], t1),
                                  between(inner[i], inner[j], t1), between(inner[i], inner[j], t0)]), roof, low))
            a, b = (between(eave_out[i], eave_out[j], t0), between(eave_in[i], eave_in[j], t0)), (between(eave_out[i], eave_out[j], t1), between(eave_in[i], eave_in[j], t1))
            if height(t0) > height(t1):
                a, b = b, a
            q = s.slope(a, b, low, max(height(t0), height(t1)))
            q[1], q[2] = round(low, 2), round(q[2] + 0.35, 2)
            p.append(q)
    mark = ['#.........#',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#']
    return {'o': [s.ring(plan), s.ring(court)], 'p': p, 'v': 125, 'g': mark}
