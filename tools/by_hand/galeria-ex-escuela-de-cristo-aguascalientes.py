"""Galeria de la Ex-Escuela de Cristo (Escuela Pia), Andador Juarez 107, Aguascalientes (1773; the vaulted hall of 1830).

Sources: OpenStreetMap's outline, which carries the building's name; Esri's aerial, which shows the long vaulted hall, the
round turret on each corner and five buttresses on each side; a Wikimedia Commons photograph of the west front across
its raised court; the dates from Spanish Wikipedia.
Measured: the plan and the buttresses' places. Estimated: the front, about 10.4 m above the terrace, scaled from its
width in the photograph, and the terrace, 0.8 m. The sides and back are seen only from above, so the buttresses' height
and the flat roof level behind the front are guesses. The painted walls beside the court are the neighbours', left out.
`along` runs from the front to the back (bearing 73.2), `out` runs south, both from 21.881917 N, 102.295523 W.
"""


def draw(h):
    s = h.site(73.2, 21.881917, -102.295523)
    part = h.part
    p = [part(s.box(-12.5, 28.6, 5.4, 18.9), 0, 0.8)]                 # the terrace
    p.append(part(s.box(-13.0, -12.5, 7.0, 17.4), 0, 0.5))
    p.append(part(s.box(-13.5, -13.0, 7.0, 17.4), 0, 0.25))
    p.append(part(s.box(-5.0, 27.6, 6.3, 18.0), 0.8, 10.0))
    for i in range(5):                                                # the vaults, one to a bay
        a = -4.0 + i * 6.3
        p.append(part(s.box(a, a + 5.9, 6.9, 17.4), 10.0, 10.6, 0.6, 'hipped'))
    p.append(part(s.box(-5.4, -4.2, 6.3, 18.0), 0.8, 11.2))           # the front wall
    p.append(part(s.box(26.8, 27.9, 6.3, 18.0), 0.8, 10.8))
    for a, top in ((-4.7, 11.4), (27.2, 11.0)):
        for o in (6.6, 17.7):
            p.append(part(s.circle(a, o, 1.35, 16), 0.8, top))
    for a in (1.3, 7.2, 13.2, 19.0, 24.0):
        p.append(part(s.box(a - 0.6, a + 0.6, 5.1, 6.3), 0, 8.5))
        p.append(part(s.box(a - 0.6, a + 0.6, 18.0, 19.2), 0, 8.5))
    # The stone door case.
    p.append(part(s.box(-5.7, -5.4, 10.6, 11.2), 0.8, 5.0))
    p.append(part(s.box(-5.7, -5.4, 13.1, 13.7), 0.8, 5.0))
    p.append(part(s.box(-5.8, -5.4, 10.4, 13.9), 5.0, 5.9))
    mark = ['##.......##',
            '###########',
            '###########',
            '###########',
            '###########',
            '####...####',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '...........',
            '###########']
    return {'o': [s.box(-13.5, 28.6, 5.1, 19.2)], 'p': p, 'v': 73, 'g': mark}
