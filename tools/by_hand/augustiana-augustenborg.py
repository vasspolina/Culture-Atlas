"""Augustiana Kunstpark og Kunsthal, Augustenborg: the White Palace (Det Hvide Palae, once Princess Louise's), the exhibition house in
the park of Augustenborg Palace. A white two-storey block of seven bays under a tall broken roof, with a portico to the garden and a
recessed one to the forecourt. Built in 1788 as a residence for one of the duke's daughters (visitdenmark.com).

Seen in photographs (visitdenmark.com, augustiana.dk): the garden front straight on, the forecourt side at an angle, an old view.
Measured: the plan, from OpenStreetMap, which is about 1.5 m north-west of Esri's aerial. The ridge length agrees with the aerial.
Estimated: all heights, scaled on the garden front by its mapped length: eaves 8.8 m, the break in the roof 12.7, ridge 16.2; the depth
of the portico, the recess and the steps.
Left out: chimneys, dormers, window heads. The Red Palace, Stalden and the potato house round the forecourt are other houses.

`along` runs east with the garden front (bearing 84.9); `out` runs south to the garden.
"""


def draw(h):
    s = h.site(84.9, 54.94505, 9.86152)
    b, part = s.box, h.part
    a0, a1, o0, o1, c = -11.5, 13.3, -6.9, 6.7, 0.9
    EAVE, BREAK, TOP, i = 8.8, 12.7, 16.2, 1.65

    def slope(pts, fall):
        q = part(s.ring(pts), EAVE, BREAK, BREAK - EAVE, 'skillion')
        q[5] = fall % 360
        return q

    p = [part(b(a0, a1, o0 + 1.3, o1), 0, EAVE),
         part(b(a0, c - 4.2, o0, o0 + 1.3), 0, EAVE), part(b(c + 4.2, a1, o0, o0 + 1.3), 0, EAVE),   # beside the recess to the forecourt
         part(b(c - 4.2, c + 4.2, o0, o0 + 1.3), 0, 1.0), part(b(c - 4.2, c + 4.2, o0, o0 + 1.3), 8.0, EAVE),
         # the steep lower roof, its four sides
         slope([(a0, o1), (a1, o1), (a1 - i, o1 - i), (a0 + i, o1 - i)], 174.9),
         slope([(a0, o0), (a1, o0), (a1 - i, o0 + i), (a0 + i, o0 + i)], 354.9),
         slope([(a1, o0), (a1, o1), (a1 - i, o1 - i), (a1 - i, o0 + i)], 84.9),
         slope([(a0, o0), (a0, o1), (a0 + i, o1 - i), (a0 + i, o0 + i)], 264.9),
         part(b(a0 + i, a1 - i, o0 + i, o1 - i), EAVE, TOP, TOP - BREAK, 'hipped')]
    # The garden portico: its podium, six supports, the beam and the low attic; the steps in front.
    p += [part(b(c - 4.2, c + 4.2, o1, o1 + 1.2), 0, 1.0), part(b(c - 4.2, c + 4.2, o1, o1 + 1.2), 8.3, 9.2),
          part(b(c - 3.6, c + 3.6, o1, o1 + 1.0), 9.2, 10.3)]
    p += [part(b(c + x - .35, c + x + .35, o1 + .4, o1 + 1.1), 1.0, 8.3) for x in (-3.8, -3.0, -1.0, 1.0, 3.0, 3.8)]
    p += [part(b(c - 4.2 - k * .1, c + 4.2 + k * .1, o1 + 1.2 + (k - 1) * .4, o1 + 1.2 + k * .4), 0, 1.0 - k * .25) for k in (1, 2, 3)]
    # The forecourt side: two piers and two columns in the recess, and its steps.
    p += [part(b(c + x - .4, c + x + .4, o0, o0 + .8), 1.0, 8.0) for x in (-3.8, 3.8)]
    p += [part(s.circle(c + x, o0 + .45, .4, 12), 1.0, 8.0) for x in (-1.25, 1.25)]
    p += [part(b(c - 2.6, c + 2.6, o0 - k * .4, o0 - (k - 1) * .4), 0, 1.0 - k * .25) for k in (1, 2, 3)]
    outline = b(a0, a1, o0, o1)
    # Its mark: the garden front, the broken roof over it, the columns in the middle.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, a little to the left of the axis.
    return {'o': [outline], 'p': p, 'v': 10, 'g': mark}
