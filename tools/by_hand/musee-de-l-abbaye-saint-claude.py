"""Musee de l'Abbaye, donations Guy Bardone et Rene Genis, 3 place de l'Abbaye, Saint-Claude.

The former abbot's palace, a plain white house in the row along the square, doubled at the back by a new building clad in a gold-coloured
metal that carries the house's roof down to a flat edge over the garden terrace. OpenStreetMap names the building for the museum (way
135040388); the sign is painted on its front. The renovation is by Adelfo Scaranello, opened 2008 (caue-observatoire.fr, POP M1169);
the museum has the cellars, the ground floor and the floors above.

Sources: IGN LiDAR HD for every height and for the back wall, the mapped outline for the sides, the IGN aerial, and photographs of the
front (leprogres.fr, actu.fr) and of the back from the garden (jura-tourism.com, levasiondessens.com). Measured above the square in
front: eaves 11.9, ridge 16.1, flat edge over the garden 12.9 on the east half, 11.5 on the west. The terrace behind lies 2.6 m below the
square, so the back stands that much taller than drawn; the slatted pavilion on the terrace is given its height above the terrace, 3.4.
The stair before the door is measured at its landing (2.5); the ends of its two flights are read from a photograph.
Left out: the chimneys, the stair's railings, the wooden cabin that stands beside it, the houses on both sides.

`along` runs north to the square, `out` east along the front, from the pin, which is on the pavement just before the door.
"""


def draw(h):
    s = h.site(0, 46.386244, 5.865246)
    R = -13.9                                   # the ridge
    W, E = -8.9, 9.4                            # front half, between the neighbours
    w, m, e = -11.3, -2.3, 12.2                 # back half: west end, the step in the back, east end
    p = [h.part(s.box(R, -5.3, W, E), 0, 11.9), s.slope([(-5.3, W), (-5.3, E)], [(R, W), (R, E)], 11.9, 16.1)]
    # the back's west half: roof down to 11.5, with a flat strip beside the neighbour's lower roof
    p += [h.part(s.box(-24, R, w, m), 0, 11.5), s.slope([(-23.1, -9.6), (-23.1, m)], [(R, -9.6), (R, m)], 11.5, 16.1)]
    # the back's east half: roof down to a deeper flat top
    p += [h.part(s.box(-24, R, m, e), 0, 12.9), s.slope([(-20.3, m), (-20.3, e)], [(R, m), (R, e)], 12.9, 16.1)]
    # stair: landing and two flights
    p += [h.part(s.box(-5.3, -3.6, -0.6, 2.6), 0, 2.5),
          s.slope([(-5.3, 6.2), (-3.4, 6.2)], [(-5.3, 2.6), (-3.4, 2.6)], 0.01, 2.5),
          s.slope([(-5.3, -4.8), (-3.4, -4.8)], [(-5.3, -0.6), (-3.4, -0.6)], 0.01, 2.5)]
    # slatted pavilion on the terrace
    p += [h.part(s.box(-37.2, -28.4, 3.4, 11.6), 0, 3.4)]
    o = [s.ring([(-5.3, W), (-5.3, E), (R, E), (R, e), (-24, e), (-24, w), (R, w), (R, W)]), s.box(-37.2, -28.4, 3.4, 11.6)]
    return {'o': o, 'p': p, 'v': 180, 'g': [
        '.#########.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '####.#.####',
        '###.###.###']}
