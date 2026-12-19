"""Villa Empain, 67 avenue Franklin Roosevelt, Brussels (Michel Polak with Alfred Hoch, 1931-1934; Boghossian Foundation).

From OpenStreetMap's footprint of the villa (way 159475646, tagged Villa Empain, Michel Polak, art deco, 3 levels) and
the canopy over the door (way 1089799188, building=roof), and from photographs: the street front from the north-east
corner of the avenue (Wikimedia Commons, "Bruxelles - Fondation Boghossian-Empain.jpg"), the garden front across the
pool ("Villa Empain.jpg") and the entrance ("Villa Empain - European Heritage Awards Archive 08.jpg"). Published: the
four free fronts in polished granite, two storeys and a set-back attic under a low copper roof, the almost square plan
round a central hall, the pool behind the house. No heights are published; they are estimated from the garden photo,
scaled by the footprint's width (26 m between the side walls): the ground storey to about 6.3 m, the deep cornice at
10 to 10.7 m, overhanging about 1.4 m, the attic (about 20 m wide) to about 13.2 m with a thin roof slab; the low
entrance wing on the avenue to about 6.8 m, the canopy at about 4 m; the corner pergolas on the garden side on the
ground storey's roof, to about 8.9 m. The roof reads flat in every photo and is drawn flat.

`along` runs north-north-west (bearing 336.6) with the avenue, from the south side of the house to the north; `out`
runs away from the garden toward the avenue (east-north-east). The garden front is at out = -13.6, the main block's
front at out = 8 with rounded corners, the entrance wing out to 13.6, the canopy to 15.9; the pool lies behind, at
out = -24 to -44.
"""
import math


def draw(h):
    s = h.site(336.6, 50.807474, 4.384291)
    part = h.part

    def rounded(a0, a1, o0, o1, r_front, grow=0.0):
        """A block whose two corners on the avenue side (o1) are rounded."""
        a0, a1, o0, o1 = a0 - grow, a1 + grow, o0 - grow, o1 + grow
        r = r_front + grow
        pts = [(a0, o0), (a1, o0)]
        for i in range(7):
            t = math.radians(90 * i / 6)
            pts.append((a1 - r + r * math.cos(t), o1 - r + r * math.sin(t)))
        for i in range(7):
            t = math.radians(90 + 90 * i / 6)
            pts.append((a0 + r + r * math.cos(t), o1 - r + r * math.sin(t)))
        return s.ring(pts)

    p = []
    # The main block: two storeys of polished granite, its avenue corners rounded, under the deep cornice.
    p.append(part(rounded(-11.1, 14.0, -13.6, 8.0, 2.6), 0, 10.0))
    p.append(part(rounded(-11.1, 14.0, -13.6, 8.0, 2.6, 1.3), 10.0, 10.7))
    # The attic, set back on every side, with its thin roof slab.
    p.append(part(s.box(-8.6, 11.3, -11.8, 5.6), 10.7, 12.9))
    p.append(part(s.box(-8.9, 11.6, -12.1, 5.9), 12.9, 13.2))
    # The low entrance wing on the avenue, and the glazed canopy over the steps to the door.
    p.append(part(s.box(-8.4, 11.4, 7.5, 13.6), 0, 6.8))
    p.append(part(s.box(-3.4, 5.5, 13.6, 15.9), 3.8, 4.3))
    # The garden corners: one-storey ends beside the garden front, each with a pergola on its roof terrace.
    p.append(part(s.ring([(14.0, -13.6), (15.4, -13.6), (15.8, -13.2), (15.8, -6.7), (14.8, -6.2), (14.0, -6.2)]), 0, 6.3))
    p.append(part(s.ring([(-11.1, -13.6), (-12.6, -13.1), (-14.1, -12.7), (-15.2, -10.9), (-15.1, -8.5), (-13.9, -7.1), (-11.1, -6.5)]), 0, 6.3))
    for a0, a1 in ((14.0, 15.8), (-14.9, -11.1)):
        for o in (-13.2, -9.9, -6.9):
            ac = (a0 + a1) / 2 + (0.4 if a0 > 0 else -0.6)
            p.append(part(s.box(ac - 0.3, ac + 0.3, o - 0.3, o + 0.3), 6.3, 8.6))
        p.append(part(s.box(a0 - 0.2, a1, -13.6, -6.4), 8.6, 8.9))

    # The ground the house covers, as OpenStreetMap outlines it.
    o = s.ring([(13.9, 6.7), (13.5, 7.4), (12.8, 7.9), (11.4, 8.0), (11.4, 13.6), (-8.4, 13.6), (-8.5, 8.0), (-9.5, 7.9),
                (-10.2, 7.7), (-10.7, 7.1), (-11.0, 6.1), (-11.1, 5.5), (-11.1, -6.5), (-13.9, -7.1), (-15.1, -8.5),
                (-15.2, -10.9), (-14.1, -12.7), (-12.6, -13.1), (-11.1, -13.6), (14.7, -13.6), (15.8, -13.2),
                (15.8, -6.7), (14.8, -6.2), (14.0, -6.2), (14.0, 6.1)])
    # Its mark: the garden front over the pool, the attic over the wide cornice, pergola posts at the corners.
    mark = ['...#####...',
            '...#...#...',
            '.#########.',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the avenue's north-east corner, as in the lead photograph: the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
