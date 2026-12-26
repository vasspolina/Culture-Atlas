"""Musée de l'Armée, Paris: the Hôtel des Invalides (Libéral Bruant, 1671-1674), with the soldiers' church of Saint-Louis
and the Dome church (Jules Hardouin-Mansart, dome finished in 1706).

The museum holds the ranges round the Cour d'Honneur and the Dome church; the lower courts to the south-west and
south-east belong to the Institution Nationale des Invalides. All of it is one connected building (OpenStreetMap relation
1463538), so it is drawn whole. The separate block on the boulevard to the south-east is left out.

Sources: plan positions from the mapped outline and its courts; heights measured in the national laser survey of France
(IGN LiDAR HD, surface model at 0.5 m), above the ground of the courts (38.7 m); photographs on Wikimedia Commons (an
aerial view from the south, the Dome from the Tour Montparnasse, the north front, the Dome from the south).
Measured: the high ranges 16 m to the eaves and 23.5 m to the ridge; the low ranges 7.5 and 11 m; the nave 25.5 and
35.2 m, its aisles 16 m; the body of the Dome church 28 m, its south front 33 m, the drum to 47 m, the attic to 57 m, the
foot of the lantern at 72 m, the lantern to 84 m. Published: 107 m to the tip of the spire. The survey caught the
north-east corner under a scaffold roof; it is drawn at the height of the rest. Estimated: the shape of the spire and
the round tops of the two small sacristies. Dormers and chimneys are left out.

`along` runs with the north front (bearing 94.2, west to east); `out` runs south from that front, through the Cour
d'Honneur and the churches. The axis is at along -1.8.
"""
import math


def draw(h):
    s = h.site(94.2)
    p = []

    def rng(a0, a1, o0, o1, eave, top, shape='gabled'):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, top - eave, shape))

    H = (16.0, 23.5)
    # The high ranges: north and south fronts, the four long ranges and the two that cross the side courts.
    rng(-98, 95, -13.1, 0.1, *H)
    rng(-98, 95, 103.0, 116.1, *H)
    for a0, a1 in ((-98.3, -85.3), (-46.7, -33.5), (30.8, 44.0), (81.8, 94.8)):
        rng(a0, a1, -6, 110, *H)
    rng(-92, -40, 44.8, 57.9, *H)
    rng(37, 88, 45.1, 58.1, *H)
    # Corner pavilions, outside and in the corners of the Cour d'Honneur.
    for box in ((-102.3, -85.1, -17.8, 0.1), (81.7, 98.8, -17.6, 0.7), (-102.2, -85.3, 102.7, 120.5), (81.5, 98.7, 102.6, 120.4),
                (-46.7, -28.7, -13.1, 4.7), (26.1, 44.0, -13.0, 4.9), (-47.0, -23.6, 98.3, 124.1), (20.2, 43.8, 98.3, 124.1)):
        rng(*box, 16.0, 24.3, 'hipped')
    # The great arch of the north entrance, and the arcaded front of the church on the court.
    q = h.part(s.box(-11.2, 8.6, -18.8, -6.5), 0, 24.0, 8.5, 'round')
    q[6] = 1
    p.append(q)
    rng(-9.3, 6.0, 100.8, 110.6, 18.5, 21.5)
    # The two ranges running south beside the soldiers' church.
    rng(-47.0, -34.0, 116, 171.2, *H)
    rng(-51.6, -34.0, 154.3, 171.2, 16.0, 23.5, 'hipped')
    rng(30.2, 43.6, 116, 171.6, *H)
    rng(30.2, 51.5, 154.4, 171.6, 16.0, 23.5, 'hipped')

    # The low ranges of the Institution, west and east.
    L = (7.5, 11.0)
    for a0, a1, o0, o1 in ((-140.1, -128.8, 111.8, 237.0), (-100.3, -89.3, 116, 237.0), (-51.9, -41.9, 171.2, 236.9),
                           (-140.1, -100, 111.8, 120.5), (-140.1, -41.9, 170.7, 182.5), (-140.1, -41.9, 225.9, 237.0),
                           (38.3, 51.3, 171.6, 237.0), (83.3, 92.6, 118, 237.0), (124.0, 133.0, 111.2, 237.0),
                           (97, 133.0, 111.2, 120.7), (50, 133.0, 154.5, 165.5), (38.3, 133.0, 191.4, 200.7),
                           (38.3, 133.0, 227.7, 237.0)):
        rng(a0, a1, o0, o1, *L)

    # Saint-Louis des Invalides: nave, aisles, the two round sacristies, the oval sanctuary that joins it to the Dome.
    rng(-9.5, 5.7, 110.6, 178.0, 25.5, 35.2)
    rng(-15.4, -9.3, 110.6, 173.3, 15.0, 18.0, 'gabled')
    rng(5.5, 11.8, 110.6, 174.3, 15.0, 18.0, 'gabled')
    p.append(h.part(s.circle(-14.0, 176.5, 4.6, 16), 0, 15.0, 6.0, 'dome'))
    p.append(h.part(s.circle(10.5, 176.8, 4.6, 16), 0, 15.0, 6.0, 'dome'))
    p.append(h.part(s.ring([(-1.6 + 10.3 * math.cos(t * math.pi / 12), 186.0 + 8.2 * math.sin(t * math.pi / 12)) for t in range(24)]),
                    0, 32.4, 5.6, 'dome'))
    # The Dome church: a square body with shallow arms, the pedimented south front.
    p.append(h.part(s.box(-26.3, 22.6, 189.7, 238.5), 0, 28.5))
    p.append(h.part(s.box(-29.4, 25.8, 203.5, 223.0), 0, 30.0))
    p.append(h.part(s.box(-15.1, 11.6, 232.0, 244.6), 0, 30.0))
    q = h.part(s.box(-9.2, 5.6, 232.0, 245.8), 0, 33.6, 3.6, 'gabled')
    q[6] = 1
    p.append(q)
    # The drum, the attic, the gilded dome, the lantern and its spire.
    c = (-1.8, 214.1)
    p.append(h.part(s.circle(*c, 16.6, 32), 28.5, 47.0))
    p.append(h.part(s.circle(*c, 14.6, 32), 47.0, 57.0))
    p.append(h.part(s.circle(*c, 13.8, 32), 57.0, 72.4, 15.4, 'dome'))
    p.append(h.part(s.circle(*c, 4.6, 16), 70.0, 73.6))
    p.append(h.part(s.circle(*c, 3.4, 12), 73.6, 84.0))
    p.append(h.part(s.circle(*c, 2.2, 12), 84.0, 107.0, 23.0, 'cone'))

    outline = s.ring([(-102.3, -17.8), (-85.1, -17.8), (-85.1, -13.1), (-11.2, -13.1), (-11.2, -18.8), (8.6, -18.8), (8.6, -13.0),
                      (81.7, -13.0), (81.7, -17.6), (98.8, -17.6), (98.8, 0.7), (94.8, 0.7), (94.8, 102.6), (98.7, 102.6),
                      (98.7, 111.2), (133.0, 111.2), (133.0, 237.0), (38.3, 237.0), (38.3, 171.6), (30.2, 171.6),
                      (30.2, 124.1), (20.2, 124.1), (20.2, 116.1), (11.8, 116.1), (11.8, 173.0), (15.1, 177.0), (9.0, 189.7), (22.6, 189.7),
                      (25.8, 203.5), (25.8, 223.0), (22.6, 238.5), (11.6, 238.5), (11.6, 244.6), (-15.1, 244.6), (-15.1, 238.5),
                      (-26.3, 238.5), (-29.4, 223.0), (-29.4, 203.5), (-26.3, 189.7), (-12.0, 189.7), (-18.6, 177.0), (-15.4, 173.0),
                      (-15.4, 116.1), (-23.6, 116.1), (-23.6, 124.1), (-34.0, 124.1), (-34.0, 171.2), (-41.9, 171.2),
                      (-41.9, 237.0), (-140.1, 237.0), (-140.1, 111.8), (-102.2, 111.8), (-102.2, 102.7), (-98.3, 102.7),
                      (-98.3, 0.1), (-102.3, 0.1)])
    # Its mark: the Dome church from the south.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # From the place Vauban, looking north at the Dome.
    return {'o': [outline], 'p': p, 'v': 4, 'g': mark}
