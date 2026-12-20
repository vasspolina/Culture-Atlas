"""Dr. Bhau Daji Lad Mumbai City Museum, Jijamata Udyan, Byculla, Mumbai.

Built 1862-1871 as the Victoria and Albert Museum, Bombay, opened 2 May 1872; a Palladian block of two tall storeys
under a flat roof hidden by a balustrade, restored 2003-2008 (conservation architect Vikas Dilawari). The David Sassoon
clock tower at the garden gate is a separate structure and is not drawn.

Sources: the OpenStreetMap outline (way 53369531, tagged with the museum's name and Wikidata Q5303985), a plain
rectangle of 54.4 by 25.8 m whose long axis runs at bearing 12.8; Wikimedia Commons photographs of the entrance front
(five bays: two rusticated corner pavilions, three bays between them with Corinthian columns on the upper floor and a
triple arched entrance below, up a flight of steps) and of the building from the southeast (the entrance front and the
long east side with its corner pavilions and an upper colonnade). Published: the plan size (as mapped) and the dates.
Estimated from the photographs against a visitor's height: the cornice at about 15.5 m and the balustrade's top at about
17 m, the plinth at 1.5 m, the pavilions about 6 m square, projecting 0.5 m.

Frame: `along` runs north up the long axis (bearing 12.8) from the southwest corner of the mapped outline; `out` runs
east (bearing 102.8). The entrance front is the short south side, at along = 0.
"""


def draw(h):
    s = h.site(12.8, 18.9789581, 72.8346331)
    part = h.part
    L, W = 54.4, 25.8
    p = []
    # The plinth the building stands on, the full mapped footprint.
    p.append(part(s.box(0, L, 0, W), 0, 1.5))
    # The main block between the pavilions, a little behind their faces, to the cornice.
    p.append(part(s.box(0.5, L - 0.5, 0.5, W - 0.5), 0, 15.5))
    # The four corner pavilions with rusticated quoins, standing a little proud and higher, their balustrade posts on top.
    pv = 6.0
    for a0, a1 in ((0, pv), (L - pv, L)):
        for o0, o1 in ((0, pv), (W - pv, W)):
            p.append(part(s.box(a0, a1, o0, o1), 0, 16.0))
    # The balustrade round the roof's edge, between the pavilions.
    t, b0, b1 = 0.5, 15.5, 17.0
    p.append(part(s.box(pv, L - pv, 0.5, 0.5 + t), b0, b1))
    p.append(part(s.box(pv, L - pv, W - 0.5 - t, W - 0.5), b0, b1))
    p.append(part(s.box(0.5, 0.5 + t, pv, W - pv), b0, b1))
    p.append(part(s.box(L - 0.5 - t, L - 0.5, pv, W - pv), b0, b1))
    # The pavilions' own balustrades, higher, with the corner posts.
    for a0, a1 in ((0, pv), (L - pv, L)):
        for o0, o1 in ((0, pv), (W - pv, W)):
            p.append(part(s.box(a0, a1, o0, o1), 16.0, 17.6, 0))
    # The entrance steps on the south front, between the pavilions.
    p.append(part(s.box(-4.0, 0.5, 7.5, W - 7.5), 0, 1.5))
    o = s.box(0, L, 0, W)
    # Its mark: the entrance front, two pavilions with the columned centre and the balustrade above.
    mark = ['#.#.#.#.#.#',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '...#####...']
    # The camera looks north up the axis at the entrance front, a little from the east to show the long side.
    return {'o': [o], 'p': p, 'v': 20, 'g': mark}
