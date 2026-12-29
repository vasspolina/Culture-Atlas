"""Musée des Beaux-Arts, Tournai: Victor Horta's museum, its rooms spread like petals round a glass-roofed hall.

Drawn by Horta before the First World War and finished in 1928 (museum and tourist office pages). A long hall with a rounded
end runs through the middle; two galleries with glazed roofs swing out from it on either side of the entrance, two smaller
eight-sided rooms at the back, and a fan of roof glass lies between the hall and the curved porch. The porch bows out over
round steps, with a pair of columns in each of its two doorways and a bronze group of figures on its parapet.

Measured: the outline from OpenStreetMap (Walloon base map); heights from the Walloon region's open lidar surface model of
2021-22, sampled every metre and a half, above the level of the entrance court. The ground behind lies a little higher.
Seen in photographs: the porch from in front (Wikimedia Commons) and from the side (pss-archi.eu), and all the roofs from
above on the Walloon aerial photograph.
Estimated: the parapets and the walls set back above them, the openings, columns and steps of the porch, and the bronze.

`along` runs down the middle of the building to the entrance, to the north-east; `out` runs to the right, to the
south-east. The middle line is at out = 6.2.
"""
import math


def draw(h):
    s = h.site(56, 50.602643, 3.385556)
    part = h.part
    M = 6.2
    pol = lambda r, d: (-5 + r * math.cos(math.radians(d)), M + r * math.sin(math.radians(d)))
    # The walls, up to their parapets, with the two doorways of the porch left open.
    outer = [(16.3, 33.5), (15.0, 35.8), (11.2, 37.8), (7.2, 37.7), (5.7, 36.7), (-1.9, 23.5), (-18.6, 23.6), (-22.6, 30.5), (-23.9, 31.2),
             (-27.9, 31.1), (-31.7, 29.0), (-33.8, 25.6), (-33.8, 23.9), (-29.7, 16.8), (-31.8, 13.3), (-44.2, 13.2), (-46.4, 9.7),
             (-46.4, 2.9), (-44.3, -0.7), (-31.9, -0.8), (-29.7, -4.5), (-33.8, -11.4), (-33.8, -13.1), (-31.8, -16.6), (-27.9, -18.8),
             (-23.9, -18.8), (-22.5, -17.9), (-18.7, -11.1), (-2.0, -11.2), (6.5, -25.6), (11.4, -25.5), (15.3, -23.3), (17.4, -19.3),
             (11.3, -9.4), (9.8, -6.0), (9.8, -4.4), (11.9, -2.7), (13.7, -1.8)]
    front = [(15.0, 0.4), (12.4, 0.4), (12.4, 3.2), (15.3, 3.2), (15.4, 4.2), (15.4, 6.2), (15.3, 9.2), (12.4, 9.2), (12.4, 12.0), (14.6, 12.0)]
    back = [(13.6, 14.4), (12.2, 15.0), (10.1, 16.8), (9.8, 18.3), (11.3, 21.7), (17.2, 31.9)]
    p = [
        part(s.ring(outer + front + back), 0, 9.2),
        # The porch: the beam over the doorways, and the parapet.
        part(s.box(12.4, 15.0, 0.4, 3.2), 7.4, 9.2),
        part(s.box(12.4, 15.0, 9.2, 12.0), 7.4, 9.2),
        part(s.ring([(10.2, -2.6)] + [pol(20.5, d) for d in range(-24, 25, 6)] + [(10.2, 15.0)]), 9.2, 10.6),
        # The round steps.
        part(s.arc(-5, M, 20.3, 23.0, -29, 29, 14), 0, 0.8),
        part(s.arc(-5, M, 23.0, 24.6, -29, 29, 14), 0, 0.4),
        # The hall, its glass roof rounded at the entrance end.
        part(s.ring([(-46.2, 9.6), (-46.2, 2.8), (-44.0, -0.4), (-5.0, -0.4)] + [pol(6.6, d) for d in range(-60, 61, 30)] + [(-5.0, 12.8), (-44.0, 12.8)]),
             9.2, 14.2, 2.8, 'hipped'),
        # The fan of roof glass between the hall and the porch.
        part(s.arc(-5, M, 6.6, 15.2, -58, 58, 10), 9.2, 11.6),
        # The bronze on the parapet: a low band, a mass at each end, and the standing figure.
        part(s.arc(-5, M, 18.2, 19.8, -15, 15, 6), 10.6, 11.5),
        part(s.arc(-5, M, 18.2, 19.8, -16, -11, 2), 10.6, 12.6),
        part(s.arc(-5, M, 18.2, 19.8, 11, 16, 2), 10.6, 12.6),
        part(s.arc(-5, M, 18.0, 19.9, -6, 6, 4), 10.6, 12.3),
        part(s.box(13.4, 14.4, 5.7, 6.7), 12.3, 14.1),
    ]
    for o in (0.2, 3.4, 9.0, 12.2):      # the columns of the porch
        p.append(part(s.circle(14.9, o, 0.45, 12), 0.8, 7.4))
    for f in (1, -1):                    # the two sides, each the other's mirror
        m = lambda pts: s.ring([(a, M + f * o) for a, o in pts])
        # A gallery beside the entrance: walls set back above the parapet, and a glazed roof. t runs out along it, w across.
        g = lambda t, w: (3.4 + 0.509 * t + 0.861 * w, 14.2 + 0.861 * t - 0.509 * w)
        p.append(part(m([g(-3, -4.9), g(15.0, -4.9), g(17.6, -2.6), g(17.6, 2.6), g(15.0, 4.9), g(-3, 4.9)]), 9.2, 13.7, 2.4, 'hipped'))
        # The gallery along the hall, the link behind it, the eight-sided room at the back.
        p.append(part(m([(-18.4, 6.6), (-2.0, 6.6), (-2.0, 16.2), (-18.4, 16.2)]), 9.2, 11.0, 1.4, 'gabled'))
        p.append(part(m([(-30.6, 6.6), (-18.4, 6.6), (-18.4, 11.0), (-29.0, 11.0)]), 9.2, 10.3))
        p.append(part(m([(-26.3 + 6.4 * math.cos(math.radians(22.5 + 45 * i)), 17.6 + 6.4 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]),
                      9.2, 11.7, 1.9, 'pyramidal'))
    o = s.ring(outer + [(15.4, 4.2), (15.3, 8.2)] + back)
    # Its mark: the figures over the bowed porch, two doorways, the wings.
    mark = ['.....#.....',
            '..#.###.#..',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '###.###.###',
            '###.###.###',
            '###.###.###',
            '..#######..',
            '.#########.']
    # From the court, to the porch.
    return {'o': [o], 'p': p, 'v': 236, 'g': mark}
