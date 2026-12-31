"""Meritullinkatu 10, Helsinki: the Finnish Ministry of Education and Culture, on the corner of Rauhankatu.

Plan: OpenStreetMap's outline and courtyard. The city's building register (kartta.hel.fi) makes it two buildings on one plot:
Rauhankatu 4 of 1915, 29.6 by 31.3 m, and Kirkkokatu 3 of 1920 behind it, six storeys each with the basement.
The corner building is from a photograph (Commons, "Finnish Ministry of Education and Culture 2020-02-17"): a banded ground
floor, a balcony with a balustrade on brackets all round, three floors of windows, a porch with two statues at each end of
both fronts, wreaths, the frieze and the deep cornice on its blocks.
Estimated from that photograph: every height (19.5 m to the cornice). The street falls to the south and is drawn level.
The building behind shows only its edge there: its eaves (15 m) and its roof are estimated and its walls have no detail.
`along` runs east with Rauhankatu from the northwest corner, `out` runs south into the block.
"""


def draw(h):
    s = h.site(86.7, 60.171614, 24.957801)
    part, box = h.part, s.box
    W, D, E = 29.6, 31.3, 64.1
    whole, court = [(0, 0), (W, 0), (W, D), (0, D)], [(5.8, 10.2), (19.4, 10.2), (19.4, 25.3), (5.8, 25.3)]
    def ringed(outer, inner, base, top):
        q = part(s.ring(outer), base, top)
        q[0].append(s.ring(inner))
        return q
    p = [ringed(whole, court, 0, 4.5), ringed(whole, court, 4.5, 18.6)]
    # The roof: low slopes behind the cornice, a flat top.
    flat = s.inset(whole, 3.4)
    for i in range(4):
        j = (i + 1) % 4
        p.append(s.slope((whole[i], whole[j]), (flat[i], flat[j]), 19.5, 21.3))
    p.append(ringed(whole, court, 18.6, 19.5))
    p.append(ringed(flat, court, 19.5, 21.3))
    p.append(part(s.circle(17.4, 12.4, 2.6, 20), 0, 20.4))                   # the stair in the courtyard
    # The building behind it.
    back = [(0, D), (W, D), (W, E), (1, E), (0.1, 49.7), (14.3, 49.7), (14.3, 35.7), (0, 35.5)]
    p.append(part(s.ring(back), 0, 15))
    for ring in (box(19.4, W, D, 49.7), box(1, W, 49.7, E)):
        p.append(part(ring, 15, 18.4, 3.4, 'hipped'))
    def front(place, long, n, door):
        """One street front: `place` turns (from, to, outwards) into a ring; the windows run from the first corner."""
        bay = long / n
        for i in range(n):
            x, end = (i + 0.5) * bay, i in (0, n - 1)
            if i == door:
                p.append(part(place(x - 0.7, x + 0.7, 0, 0.18), 0, 3.5))
            else:
                p.append(part(place(x - 0.55, x + 0.55, 0, 0.12), 1.7, 3.6))
            for base, tall in ((5.5, 2.3), (9.5, 2.2), (13.4, 2.0)):
                p.append(part(place(x - 0.5, x + 0.5, 0, 0.12), base, base + tall))
            for t in (x - bay / 4, x + bay / 4):
                p.append(part(place(t - 0.15, t + 0.15, 0, 1.0), 18.1, 18.6))    # the blocks under the cornice
            if end:
                for t in (x - 1.05, x + 1.05):
                    p.append(part(place(t - 0.2, t + 0.2, 0.75, 1.15), 4.8, 8.2))
                    p.append(part(place(t - 0.2, t + 0.2, 0, 1.1), 3.7, 4.5))
                    p.append(part(place(t - 0.25, t + 0.25, 0.7, 1.15), 8.9, 10.3))
                    p.append(part(place(t - 0.13, t + 0.13, 0.8, 1.06), 10.3, 10.7))
                p.append(part(place(x - 1.5, x + 1.5, 0, 1.35), 8.2, 8.9))
                p.append(part(place(x - 1.5, x + 1.5, 0.95, 1.25), 4.8, 5.7))
            else:
                p.append(part(place(x - 0.45, x + 0.45, 0, 0.18), 8.2, 9.1))     # the wreath
        p.append(part(place(0, long, 0, 0.12), 0, 1.2))                      # the granite base
        p.append(part(place(0.6, long - 0.6, 0, 1.25), 4.5, 4.8))            # the balcony
        p.append(part(place(bay, long - bay, 1.0, 1.2), 5.5, 5.7))
        posts = (n - 2) * 3
        for i in range(posts + 1):
            t = bay + (long - 2 * bay) * i / posts
            p.append(part(place(t - 0.09, t + 0.09, 1.03, 1.17), 4.8, 5.5))
        p.append(part(place(0, long, 0, 0.16), 16.4, 17.6))                  # the frieze
        p.append(part(place(-0.0, long, 0, 1.2), 18.6, 19.5))                # the cornice
    front(lambda a, b, c, d: box(W - b, W - a, -d, -c), W, 9, 3)
    front(lambda a, b, c, d: box(W + c, W + d, a, b), D, 10, None)
    p.append(part(box(W, W + 1.2, -1.2, 0), 18.6, 19.5))
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.']
    return {'o': [s.ring([(0, 0), (W, 0), (W, E), (1, E), (0.1, 49.7), (14.3, 49.7), (14.3, 35.7), (0, 35.5)]), s.ring(court)], 'p': p, 'v': 222, 'g': mark}
