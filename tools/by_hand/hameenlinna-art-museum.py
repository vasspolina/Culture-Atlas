"""Hämeenlinna Art Museum, Viipurintie 2: two former crown granaries facing each other across a yard. The yellow plastered one (Carl Ludvig
Engel, finished 1838, a museum since 1952) is nearly a cube under a tent roof with a glazed lantern; the red brick one (Ernst Bernhard
Lohrmann, 1852, museum since 1997) is longer, with a hipped roof and three small glazed lanterns along the ridge.
(Names and dates: the museum's own history page.)

Measured: every roof height and edge, from the National Land Survey's open laser scan of 2023, above the yard at the two entrances (88.8 m
above sea). Yellow building: eaves 9.2 m, lantern eaves 13.8, top 14.9. Red building: eaves 8.3, ridge 12.5, lanterns 13.8. Escape stair 7.2.
The plans are OpenStreetMap's, which agree with the scan to about half a metre. The ground falls 2 to 3 m towards the street and the river,
so there the yellow building stands on a stone base that much taller than drawn.
Estimated: the doorway of the yellow building, the canopy of the red one and the size of its lanterns, from photographs and the scan together.
Left out: the museum's wooden store and its office villa in the same yard, the glass bridge from the red building to the mill next door,
chimneys, weathervane, sculpture.

`along` runs east-north-east with the street (bearing 66), `out` south-south-east, away from it.
"""
B = 66


def draw(h):
    s = h.site(B, 60.99785, 24.4753)
    p = []

    def grow(r, d):
        a, o = sum(x for x, _ in r) / 4, sum(y for _, y in r) / 4
        return [(x + (d if x > a else -d), y + (d if y > o else -d)) for x, y in r]

    # the yellow granary
    e = [(-29.4, -19.3), (-7.1, -19.3), (-7, 2.7), (-29.3, 2.7)]
    p.append(h.part(s.ring(e), 0, 8.9))
    p.append(h.part(s.ring(grow(e, .35)), 8.9, 13.6, 4.4, 'pyramidal'))
    p.append(h.part(s.box(-21.2, -14.8, -11.9, -5.5), 11, 13.6))
    p.append(h.part(s.box(-21.6, -14.4, -12.3, -5.1), 13.6, 14.9, 1.1, 'pyramidal'))
    # its doorway on the yard, and the escape stair at the back
    p.append(h.part(s.box(-7, -6.5, -10.7, -7.5), 0, 3.6))
    q = h.part(s.box(-7, -6.3, -10.9, -7.3), 3.6, 4.6, .8, 'gabled')
    q[6] = 1
    p.append(q)
    p.append(h.part(s.box(-26.2, -23.2, 2.7, 5.2), 0, 7.2))
    # the red granary
    r = [(50.8, -24.5), (69.4, -24.2), (68.9, 9), (50.3, 8.8)]
    p.append(h.part(s.ring(r), 0, 8.1))
    p.append(h.part(s.ring(grow(r, .45)), 8.1, 12.5, 4.2, 'hipped'))
    for o, d in ((-14.6, 1.3), (-7.8, 2.2), (-1.4, 1.3)):
        a = 59.86 - .017 * (o + 7.7)
        p.append(h.part(s.box(a - 1.3, a + 1.3, o - d, o + d), 11.6, 13.3))
        p.append(h.part(s.box(a - 1.6, a + 1.6, o - d - .3, o + d + .3), 13.3, 13.8, .4, 'hipped'))
    # its canopy on two posts, and the doorstep
    p.append(h.part(s.box(48.6, 50.6, -9.9, -5.9), 3.6, 3.8))
    for o in (-9.7, -6.2):
        p.append(h.part(s.box(48.7, 48.85, o, o + .15), 0, 3.6))
    p.append(h.part(s.box(49, 50.6, -9.4, -6.4), 0, .25))
    return {'o': [s.ring(e), s.ring(r)], 'p': p, 'v': 132,
            'g': ['...#.......',
                  '..###......',
                  '.#####.....',
                  '#######..#.',
                  '#.....#####',
                  '#.#.#.#####',
                  '#.....#.#.#',
                  '#.###.#####',
                  '###.###.#.#']}
