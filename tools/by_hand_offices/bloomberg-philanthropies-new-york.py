"""25 East 78th Street, New York: the Stuyvesant Fish house (McKim, Mead & White, about 1900), Bloomberg Philanthropies.

Plan and height: OpenStreetMap's outline, from the city's own survey, 30.6 m on 78th Street and 8.8 m on Madison Avenue,
22.8 m to the top of the parapet.
From photographs (Commons, "Stuyvesant Fish house"), scaled by that height: the stone ground floor, the tall windows under
pediments, two storeys of framed windows, the attic, the ovals, the balcony on its brackets over the door, the cornice.
Not drawn: the railings on 78th Street, the planting on the roof, the back walls, of which no photograph was found.
`along` is metres east of the point in `draw`, `out` metres south of it.
"""


def draw(h):
    s = h.site(90, 40.775954, -73.963153)
    part = h.part
    plan = [(11.9, 6.6), (38.7, 21.3), (43.0, 13.6), (19.7, 0.8), (16.1, -1.2), (15.6, -0.2)]
    mid = (27, 10)
    street, avenue = s.front(plan[0], plan[1], mid), s.front(plan[2], plan[1], mid)
    p = [part(s.ring(plan), 0, 6.3), part(s.ring(plan), 6.3, 22)]
    wide, deep = street.long, avenue.long
    def bands(low, high, out):
        p.append(part(street(0, wide + out, 0, out), low, high))
        p.append(part(avenue(0, deep, 0, out), low, high))
    bands(0, 1.3, 0.25)
    bands(5.9, 6.5, 0.4)
    bands(11.7, 12.0, 0.15)
    bands(18.1, 18.4, 0.15)
    bands(20.7, 21.2, 0.5)
    bands(21.2, 22.0, 1.15)
    for z in (2.3, 3.2, 4.1, 5.0):                                             # the courses of the stone ground floor
        bands(z, z + 0.7, 0.1)
    for front, ends in ((street, (0, wide - 0.9)), (avenue, (0, deep - 0.9))):   # the stone corners
        for a in ends:
            for z in range(12):
                p.append(part(front(a, a + 0.9, 0, 0.1), 6.6 + 1.17 * z, 7.4 + 1.17 * z))
    def bay(front, x, door=False):
        def on(half, out, low, high):
            p.append(part(front(x - half, x + half, 0, out), low, high))
        if door:
            on(1.5, 0.45, 1.3, 5.2)
            on(0.9, 0.55, 1.3, 4.6)
        else:
            on(0.95, 0.2, 2.6, 5.2)
        on(1.15, 0.2, 6.5, 10.1)
        on(0.7, 0.28, 6.5, 9.8)
        on(1.5, 0.45, 10.1, 10.4)
        a, b = front.at, front
        for e in (-1, 1):                                                       # the pediment, in two slopes
            p.append(s.slope((a(x + e * 1.5, 0), a(x + e * 1.5, 0.45)), (a(x, 0), a(x, 0.45)), 10.4, 11.3))
        on(0.95, 0.15, 12.1, 14.4)
        on(0.6, 0.22, 12.1, 14.2)
        on(1.15, 0.35, 14.4, 14.7)
        on(0.9, 0.15, 15.4, 17.7)
        on(0.6, 0.22, 15.6, 17.4)
        on(1.0, 0.3, 15.1, 15.4)
        on(0.75, 0.12, 18.7, 20.3)
        on(0.45, 0.2, 18.9, 20.1)
    def oval(front, x, z, r):
        for i in range(5):
            half = r * 0.75 * (1 - ((i - 2) / 2.6) ** 2) ** 0.5
            p.append(part(front(x - half, x + half, 0, 0.2), z + (i - 2.5) * 0.4 * r, z + (i - 1.5) * 0.4 * r))
    for i, f in enumerate((0.12, 0.31, 0.5, 0.69, 0.88)):
        bay(street, wide * f, i == 2)
    for f in (0.405, 0.595):
        oval(street, wide * f, 16.6, 0.85)
    for f in (0.29, 0.71):
        bay(avenue, deep * f)
    oval(avenue, deep / 2, 19.5, 0.7)
    # The balcony over the door.
    x = wide / 2
    for d in (-2.6, -1.4, 1.4, 2.6):
        p.append(part(street(x + d - 0.2, x + d + 0.2, 0.4, 1.0), 4.7, 5.9))
    p.append(part(street(x - 3, x + 3, 0.4, 1.3), 5.9, 6.3))
    p.append(part(street(x - 3, x + 3, 1.1, 1.3), 6.3, 7.2))
    for d in (-3, 2.8):
        p.append(part(street(x + d, x + d + 0.2, 0.45, 1.1), 6.3, 7.2))
    for i in range(3):
        p.append(part(street(x - 1.3, x + 1.3, 0.25, 1.6 - 0.4 * i), 0.3 * i, 0.3 * i + 0.3))
    q = part(s.ring(plan), 22, 22.8)                                           # the parapet
    q[0].append(s.ring(s.inset(plan, 0.6)))
    p.append(q)
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.##.##.#.',
            '.####.####.']
    return {'o': [s.ring(plan)], 'p': p, 'v': 330, 'g': mark}
