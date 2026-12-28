"""La Piscine, Musee d'art et d'industrie Andre Diligent, 23 rue de l'Esperance, Roubaix: the town's old swimming baths, turned into a
museum and later enlarged with a new wing beside the garden (the museum's plan calls it the aile neuve).

The great pool hall is a barrel vault with a half-round window at each end. Lower ranges close a cloister garden on its west side;
the glazed entrance hall under a broad flat canopy and the exhibition halls stand north of it; flat-roofed galleries run from there
to the street, behind the tall brick mill wall that carries the word MUSEE. The baths' old entrance, on the street to the west, and the
former College Sevigne belong to the museum too, as its own plan of the enlarged museum shows.

Sources: photographs from the street, the garden and the air (museum, architects, press; Panoramax street view of 2023); the museum's
plan; IGN's outline and aerial photograph; IGN LiDAR HD. Measured, to about half a metre: the plan, vault 17.1 m, exhibition halls
11.4 m, canopy 10.4 m, new wing 8.4 m, older gallery 8.9 m, cloister ranges 6.4 to 8.5 m, street wall 11 m, old entrance 12.5 and
14.8 m, Sevigne block 19.9 m. Estimated: the canopy's posts and the brick volume below it. Left out: the saw-tooth hall next
door (Le Vestiaire, not the museum), the school's long wing to the south, the new wing's street patio, whose walls the lidar does not
show, roof plant and rooflights. The openings in the street wall are not cut out.

Frame: h.site(107) at 50.6925, 3.1674 (in the cloister garden): `along` runs east-south-east, `out` south-south-west, in metres;
the street is at out = -66. The pool hall lies about six degrees off this frame.
"""


def draw(h):
    s = h.site(107, 50.6925, 3.1674)
    P, b, r = h.part, s.box, s.ring

    def hall(x0, x1, y0, y1):                                           # the pool hall's own frame: x across, y along the vault
        return r([(39.4 + .994 * x - .107 * y, -10.6 + .107 * x + .994 * y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
    p = [
        # pool hall: aisles, vault, south end
        P(r([(29.5, -12), (54.9, -13.5), (52.5, 8), (50.8, 23), (47.3, 54), (22.2, 52.8), (24.5, 20)]), 0, 8),
        P(hall(-9.3, 9.3, 0, 61.2), 0, 17.1, 8.7, 'round'),
        P(b(20.5, 26.5, 43.5, 52.6), 0, 11.6),
        # cloister ranges
        P(r([(-14.7, 2.5), (-7.6, 2.5), (-7.4, 6.8), (-10.8, 37.6), (-16.6, 41), (-15.1, 25.3)]), 0, 8.2),
        P(r([(-16.6, 41), (-10.8, 37.6), (-8.6, 40.5), (13.9, 43), (16.6, 40.8), (22.2, 41), (22.2, 52.8), (0.5, 51.6), (-17.9, 49.9)]), 0, 8.5),
        P(r([(18.2, 1.8), (29.5, 1.8), (24.5, 42), (16.8, 40.8), (14.5, 36.3), (16.9, 13.8), (19.4, 14.1), (20, 9.9), (17.6, 7)]), 0, 6.4),
        P(b(-20.5, -4, -5, 2.5), 0, 6.8),
        P(b(-4, 28.5, -4.8, 1.8), 0, 4.5),
        # exhibition halls and entrance
        P(b(-4.6, 20.6, -22.4, -4.8), 0, 11.5),
        P(b(20.6, 30, -12, -3.6), 0, 9.9),
        P(r([(-5, -23.6), (29.8, -25.8), (29.8, -12), (-5, -12)]), 0, 9.8),
        P(r([(-20.3, -23.8), (29.8, -27), (29.8, -12), (20.6, -12), (20.6, -17), (-19.8, -16.8)]), 9.8, 10.5),
        P(b(-19.4, -4.6, -18.6, -5), 0, 4.5),
        P(b(-19.8, -19.3, -23.4, -22.9), 0, 9.8), P(b(-12.5, -12, -23.9, -23.4), 0, 9.8),
        # galleries from the street to the entrance
        P(r([(10.4, -65), (27.8, -66), (28.8, -26.5), (10.8, -25.5)]), 0, 8.9),
        P(r([(27.8, -66.8), (36, -67.2), (36.2, -58), (53, -58.8), (55.2, -13.6), (30, -12.2), (28.8, -26.5)]), 0, 8.4),
        P(b(43, 53.6, -43.2, -39.4), 8.4, 9.9),
        # the mill wall on the street, and what is left of the mill's chimney
        P(r([(-8.6, -64.6), (27.8, -67.2), (27.8, -66.4), (-8.6, -63.8)]), 0, 11),
        P(r([(-25, -64.6), (-12, -64.6), (-12, -64), (-25, -64)]), 0, 5.6),
        P(s.circle(-6.8, -45.6, 1.4, 16), 0, 6.3),
        # the baths' old entrance
        P(r([(-53.8, -7.6), (-42.6, -8.1), (-42.2, .5), (-53.3, 1)]), 0, 14.8, 2.6, 'hipped'),
        P(r([(-42.6, -8.1), (-39.4, -8.2), (-39, .3), (-42.2, .5)]), 0, 9.5),
        P(r([(-39.4, -8.2), (-28.4, -8.8), (-28.1, -.2), (-39, .3)]), 0, 12.5),
        P(r([(-28.4, -8.8), (-14.3, -9.5), (-14.4, -.9), (-28.1, -.2)]), 0, 8.6),
        P(r([(-53.3, 1), (-23.3, -.4), (-23, 4), (-53.1, 5.7)]), 0, 7),
        # link and the former College Sevigne
        P(r([(-23.3, -.4), (-14.4, -.9), (-15.1, 25.4), (-22.3, 25.8)]), 0, 6.9),
        P(r([(-52, 31.7), (-15.3, 29.9), (-16.9, 40.6), (-51.6, 42.3)]), 0, 19.9, 1.7, 'gabled'),
        P(r([(-39.6, 26.6), (-28.4, 26), (-28.2, 30.6), (-39.3, 31.2)]), 0, 17.2),
        P(r([(-52.2, 27.2), (-39.6, 26.6), (-39.3, 31.2), (-52, 31.7)]), 0, 4.8),
        P(r([(-28.4, 26), (-15.1, 25.4), (-15.2, 30), (-28.2, 30.6)]), 0, 4.8)]
    o = [(-53.8, -7.6), (-19.4, -9.2), (-20.3, -23.8), (10.8, -25.8), (10.4, -65), (-8.6, -63.8), (-8.6, -64.6), (36, -67.2), (36.2, -58), (53, -58.8), (55.2, -13.6),
         (52.5, 8), (50.8, 23), (47.3, 54), (22.2, 52.8), (-17.9, 49.9), (-16.9, 40.6), (-51.6, 42.3), (-52.2, 27.2), (-22.3, 25.8), (-23, 4), (-53.1, 5.7)]
    # The pool hall's half-round window, a rising sun, over the water.
    return {'o': [r(o)], 'p': p, 'v': 190, 'g': [
        '...#####...',
        '.##..#..##.',
        '.#.#.#.#.#.',
        '#...###...#',
        '#.#######.#',
        '###########',
        '#.........#',
        '#.##.##.#.#',
        '#.........#',
        '###########']}
