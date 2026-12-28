"""Lebedyn Municipal Art Museum (Borys Rudnev), a single-storey brick house on ploshcha Voli, Lebedyn.

A long low front to the square with a taller room under its own hipped roof near the south end, beside the door; two
wings run back round a small yard.

Sources: OpenStreetMap (way 497438704), whose shape agrees with Esri's aerial of 2010, which lies about 2 m from it;
six photographs from the ground, all from the square (igotoworld.com, travel.lebedyn.city, foto-planeta.com, plaso.pro,
a school slide on ppt-online.org and a picture on twitter.com).
Heights, no survey: solved from five or six of those together on the outline's front corners, above the pavement:
front wall 4.4, door bay and south wing 4.6, taller room's eaves 5.3 (to about 0.3 m), its top 6.6, main ridges 6.1 (to
0.5 m). OpenStreetMap gives 5.54 without a source. Estimated: the north wing's roof and everything on the yard side,
which no photograph from the ground shows.

`along` runs south (bearing 180.4) from the record's pin along the square, `out` runs west, to the front.
"""


def draw(h):
    s = h.site(180.4, 50.58251, 34.48398)
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': h.part(s.box(a0, a1, o0, o1), b, t, r, k)
    p = [
        # front range
        B(-12.2, 6.2, -7.8, 7.8, 0, 4.4),
        B(-12.5, 10.5, -8.1, 8.1, 4.4, 6.1, 1.7, 'hipped'),
        # north wing
        B(-12.2, -5.6, -19, -7.8, 0, 4.4),
        B(-12.5, -5.3, -19.3, -4, 4.4, 5.8, 1.4, 'hipped'),
        # south wing, with the door bay at its front end
        B(4.8, 13.5, -16.8, 7.8, 0, 4.6),
        B(4.5, 13.7, -17.1, 8, 4.6, 6.1, 1.5, 'hipped'),
        # the taller room
        B(6.2, 10.5, 1.2, 7.9, 0, 5.3),
        B(5.6, 11.1, 0.7, 8.6, 5.3, 6.6, 1.3, 'hipped'),
    ]
    o = [(-12.2, 7.8), (13.5, 7.8), (13.5, -16.8), (4.8, -16.8), (4.8, -7.8), (-5.6, -7.8), (-5.6, -19), (-12.2, -19)]
    return {'o': [s.ring(o)], 'p': p, 'v': 60, 'g': [
        '......###..',
        '.....#####.',
        '######.####',
        '###########',
        '#.#.##.##.#',
        '#.#.##.##.#',
        '########.##']}
