"""Fundacion Andreani, Avenida Don Pedro de Mendoza 1987, La Boca, Buenos Aires (rebuilt to Clorindo Testa's design, opened 2020).

The old tenement front, five bays, two tall storeys and an attic under a balustrade, was kept as a screen; behind it lie a
patio with a red steel frame, a flat roof terrace, and a new block of four floors in corrugated sheet under a blue roof
that stands up straight towards the river and curves down to the back.

Which building: the photographs show the front between the red corner house and a green-fronted house (since repainted to
match, with the foundation's sign). On the city's parcel map that is parcel 10-120-023, 12.8 m wide, with the blue roof
behind it. OpenStreetMap puts the name on the parcel to its north, where the pin stands.
Measured: the parcel (city of Buenos Aires, Tejido Urbano) and the roofs (Esri World Imagery, 0.05 m a pixel shown).
Estimated: heights, from the front's width and the door in the photographs: balcony 4.3 m, cornice 10.4 m, balustrade
11.8 m, blue roof 17 m. How deep the patio runs, the terrace height, and everything behind the blue roof are guesses.
Seen: the front three times, the patio from inside, Testa's two sketches, the aerial view.

`u` runs along the front from its north end (0) to its south end (1); `t` runs from the front to the back of the parcel.
"""


def draw(h):
    s = h.site(0)
    p = []

    def Q(u, t):
        n = (6.1 - 24.8 * t, -2.1 - 15.3 * t)
        q = (9.4 - 23.6 * t, -14.5 - 15.5 * t)
        return (n[1] + (q[1] - n[1]) * u, n[0] + (q[0] - n[0]) * u)

    def add(u0, u1, t0, t1, base, top):
        """A piece between two places along the front; t0 and t1 are (at the north side, at the south side) or one number."""
        f = lambda t, u: t if not isinstance(t, tuple) else t[0] + (t[1] - t[0]) * u
        p.append(h.part(s.ring([Q(u0, f(t0, u0)), Q(u1, f(t0, u1)), Q(u1, f(t1, u1)), Q(u0, f(t1, u0))]), base, top))

    # The old front: wall, plinth piers either side of the door, balcony and rail, two cornices, balustrade with its piers.
    add(0, 1, 0, .03, 0, 10.8)
    for u in (0, .35, .6, .94):
        add(u, u + .06, -.012, 0, 0, 4.3)
    add(0, 1, -.035, 0, 4.2, 4.45)
    add(0, 1, -.035, -.031, 5.2, 5.35)
    for u in (0, .245, .495, .745, .99):
        add(u, u + .01, -.035, -.031, 4.45, 5.2)
    add(0, 1, -.01, 0, 8.7, 8.9)
    add(-.01, 1.01, -.022, .03, 10.1, 10.5)
    add(0, 1, 0, .02, 11.4, 11.6)
    for u0, u1 in ((0, .07), (.17, .24), (.34, .62), (.74, .8), (.9, 1)):
        add(u0, u1, 0, .02, 10.8, 11.8)
    # The patio's side walls, the strip of roof against the front, and the red steel frame.
    add(0, .03, .03, .17, 0, 9.5)
    add(.97, 1, .03, .17, 0, 9.5)
    add(.32, .62, .03, .08, 9, 9.4)
    for u in (.08, .28):
        for t in (.05, .15):
            add(u, u + .025, t, t + .012, 0, 11.4)
    for z in (4, 7.6, 11.2):
        add(.08, .305, .05, .062, z, z + .25)
        add(.08, .305, .15, .162, z, z + .25)
        add(.08, .105, .05, .162, z, z + .25)
        add(.28, .305, .05, .162, z, z + .25)
    # The terrace between the patio and the blue block, with its rail.
    add(0, 1, .17, (.46, .31), 0, 9.8)
    add(0, 1, .17, .175, 10.7, 10.85)
    # The blue block: straight wall to the river, the roof curving down to the back in strips.
    e, w = (.46, .31), (.79, .71)
    n = 8
    for i in range(n):
        f0, f1 = i / n, (i + 1) / n
        mid = (f0 + f1) / 2
        top = 12.6 + 4.4 * (1 - mid ** 2.2) ** .5
        a = tuple(e[k] + (w[k] - e[k]) * f0 for k in (0, 1))
        b = tuple(e[k] + (w[k] - e[k]) * f1 for k in (0, 1))
        add(.02, .98, a, b, 0, round(top, 1))
    # Behind it: a balcony strip with white walls, and the low back of the parcel.
    add(.05, .95, w, (.85, .85), 0, 9)
    add(.05, .95, (.84, .84), (.85, .85), 9, 10)
    add(.05, .95, (.85, .85), (1, 1), 0, 5.6)
    outline = s.ring([Q(0, 0), Q(1, 0), Q(1, 1), Q(0, 1)])
    # The front: balustrade, blue roof behind it, five tall windows over the balcony, wide doors and the arch.
    mark = ['######.....',
            '########...',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#...#.#...#',
            '#...#.#...#',
            '#...#.#...#']
    return {'o': [outline], 'p': p, 'v': 262, 'g': mark}
