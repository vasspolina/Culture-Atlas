"""MABA, Maison d'art Bernard Anthonioz, 16 rue Charles VII, Nogent-sur-Marne.

A long stone house of three floors under a low slate roof with hipped ends; on both long sides a shallow middle bay ends in a pediment. The
Fondation des Artistes, which owns it, calls the chateau at number 16 "today the MABA" (fondationdesartistes.fr, patrimoine); its sign
is over the door on the street side. OpenStreetMap maps it as a building of its own (way 580159419). The link and the slate-roofed
wing on its west side lead to the library and to the artists' retirement home at number 14: they are left out.

Sources: IGN LiDAR HD for the walls and every height, the mapped outline for the middle bay, the IGN aerial, and photographs of the
street front (tourisme-valdemarne.com, ikeros.net) and of the garden front (ville-nogentsurmarne.com). Measured above the court
before the street front: eaves 9.9, ridge 12.8, pediments 11.4. The garden lies 1.3 m lower. Nothing is estimated.
Left out: the chimneys, the sign, the lamps, the balconies.

`along` runs north from the garden to the street, `out` east along the front, from the pin, which is in the court, 10 m before the front.
"""


def draw(h):
    s = h.site(4.9, 48.836144, 2.486986)
    a0, a1, W, E = -19.2, -9.8, -13.6, 14.4
    w, m, e = -3.0, 0.3, 3.6                     # the middle bay
    p = [h.part(s.box(a0, a1, W, E), 0, 9.9), h.part(s.box(a0, a1, W, E), 9.9, 12.8, 2.9, 'hipped')]
    for wall, back in ((-9.2, -12.5), (-19.8, -16.5)):
        p += [h.part(s.box(min(wall, back), max(wall, back), w, e), 0, 9.9),
              s.slope([(wall, w), (back, w)], [(wall, m), (back, m)], 9.9, 11.4),
              s.slope([(wall, e), (back, e)], [(wall, m), (back, m)], 9.9, 11.4)]
    o = [s.ring([(a1, W), (a1, w), (-9.2, w), (-9.2, e), (a1, e), (a1, E), (a0, E), (a0, e), (-19.8, e), (-19.8, w), (a0, w), (a0, W)])]
    return {'o': o, 'p': p, 'v': 185, 'g': [
        '.....#.....',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####',
        '#.#.#.#.#.#']}
