"""Carnegie Building (the Old Public Library), Kingstown: seat of the St Vincent and the Grenadines National Trust and the Alliance Francaise.

Built 1907-1909 with a gift of 2000 pounds from Andrew Carnegie (Searchlight). Measured: the plan, from
OpenStreetMap; the portico and the row of roofs behind the parapet from Esri World Imagery. From photographs (Searchlight, 2009 and
2022): the street front with its two-storey columned portico, balcony and small pediment; the north end with the door and
steps. Estimated: heights, from a person and the door: basement 1.6 m, floor band 5.7 m, parapet 10.4 m. The back has been seen only from above.
`along` runs south-east down the street from the north corner (bearing 159), `out` runs away from the street.
"""


def draw(h):
    s = h.site(159, 13.153006, -61.223038)
    b = s.box
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    plan = [(0, 0), (17.3, 0), (17.3, 9.8), (12.7, 9.8), (12.7, 13.9), (3.3, 13.9), (3.3, 10.9), (0, 10.9)]

    def shell(d):
        return s.ring([(-d, -d), (17.3 + d, -d), (17.3 + d, 9.8 + d), (12.7 + d, 9.8 + d), (12.7 + d, 13.9 + d), (3.3 - d, 13.9 + d), (3.3 - d, 10.9 + d), (-d, 10.9 + d)])
    add(shell(.1), 0, 1.6)
    add(shell(0), 1.6, 5.5)
    add(shell(.12), 5.5, 5.85)
    add(shell(0), 5.85, 9.3)
    add(shell(.2), 9.3, 9.65)
    # Parapet walls round the roof.
    for q in ((0, 17.3, 0, .3), (0, .3, 0, 10.9), (17.0, 17.3, 0, 9.8), (12.7, 17.3, 9.5, 9.8), (12.4, 12.7, 9.5, 13.9), (3.3, 12.7, 13.6, 13.9),
              (3.3, 3.6, 10.9, 13.9), (0, 3.6, 10.6, 10.9)):
        add(b(*q), 9.65, 10.4)
    # Roofs: one along the street, three running back from it.
    add(b(.4, 16.9, .4, 6.4), 9.65, 11.6, 1.95, 'hipped')
    add(b(.4, 5.0, 3.4, 10.5), 9.65, 11.3, 1.65, 'gabled')
    add(b(5.0, 9.7, 3.4, 13.5), 9.65, 11.3, 1.65, 'gabled')
    add(b(9.7, 13.0, 3.4, 9.6), 9.65, 11.3, 1.65, 'gabled')
    # Portico on the street: floor, balcony, four columns, entablature, pediment.
    A0, A1, F = 6.5, 10.9, -3.0
    add(b(A0, A1, F, 0), 0, 1.5)
    add(b(A0, A1, F, 0), 5.45, 5.8)
    for q in ((A0 + .15, A1 - .15, F + .15, F + .25), (A0 + .15, A0 + .25, F, 0), (A1 - .25, A1 - .15, F, 0)):
        add(b(*q), 5.8, 6.7)
    for a in (A0 + .35, A1 - .35):
        for o in (F + .35, -.4):
            add(s.circle(a, o, .27, 10), 1.5, 5.45)
            add(s.circle(a, o, .25, 10), 5.8, 9.0)
    add(b(A0 - .15, A1 + .15, F - .15, 0), 9.0, 9.65)
    add(b(A0, A1, F, 0), 9.65, 10.4)
    m = (A0 + A1) / 2
    add(b(m - 1.2, m + 1.2, F - .1, 3.0), 10.4, 11.7, 1.3, 'gabled')
    for i in range(3):
        q = 1.2 - .4 * i
        add(b(m - q, m + q, F - .15, F + .1), 10.4 + .43 * i, 10.83 + .43 * i)
    # North end: door hood and steps.
    add(b(-.3, 0, 4.3, 6.7), 4.6, 5.1)
    for i in range(5):
        add(b(-3.0 + .45 * i, 0, 3.5, 7.5), 0, .32 * (i + 1))
    # Its mark: the portico with its pediment and two tiers of columns before the stone front.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(plan), b(A0, A1, F, 0)], 'p': p, 'v': 222, 'g': mark}
