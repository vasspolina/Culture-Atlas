"""WIELS, in the Blomme building, the former brewhouse of the Wielemans-Ceuppens brewery, avenue Van Volxem 354,
Forest, Brussels (Adrien Blomme, 1930; restored and converted to an art centre 2005 to 2008).

A modernist concrete block on the corner of the avenue Van Volxem and the avenue du Pont de Luttre: a glazed colonnade
on the ground floor, four floors of window bands above it under projecting slabs, and on the narrow front to the
avenue Van Volxem a slightly taller middle bay with one tall window and the lettering WIELEMANS CEUPPENS at its top.
Behind it, to the west, a lower grey-clad link and then the brewery's tower, with WIELEMANS and FORST painted on it
and a taller stair core with a glazed box at its top.

Sources: the OpenStreetMap outline (way 259019943, "Tour Wielemans", Adrien Blomme, 1930), used as it is for the
footprint and split into the three volumes along its steps; photographs on Wikimedia Commons, category "Exterior of
Wielemans Tower": "Ancienne brasserie Wielemans-Ceuppens.JPG" and "Bruxelles - WIELS (40254258093).jpg" (the front and
the north side), "Brüssel Museum Wiels 300620.jpg" and "Wiels 01.JPG" (the front and the south side on the avenue du
Pont de Luttre), "Wiels Brussel 01.JPG" (the whole north side, from the car park). No heights are published that I
found; all are estimated from the photographs by counting floors: the main block to its cornice 22 m (a tall ground
floor and four floors), its front part with the top storey 25 m, the floor slabs over the south window bands every 4 m, the lettered middle bay 28 m; the link 21 m; the
tower 25 m, its stair core 31 m and the glazed box on top 33.5 m.

`along` runs west from the avenue Van Volxem front (bearing 271.2), `out` runs north from the avenue du Pont de Luttre
front. The origin is the south-east corner, at the crossing. The pin stands on the front to the avenue Van Volxem.
"""


def draw(h):
    s = h.site(271.2, 50.8243107, 4.3259534)
    part = h.part
    outline = s.ring([(0.0, 0.0), (62.9, -2.6), (62.4, 7.8), (45.9, 6.8), (45.6, 13.0), (35.2, 12.3), (34.6, 20.6),
                      (-0.8, 14.8), (-0.4, 7.6)])
    p = []
    # The Blomme block: the brewhouse, now the galleries.
    p.append(part(s.ring([(0.0, 0.0), (35.0, -1.4), (35.2, 12.3), (34.6, 20.6), (-0.8, 14.8), (-0.4, 7.6)]), 0, 22))
    # Its front part, with the top storey and the slot window, towards the avenue Van Volxem.
    p.append(part(s.ring([(0.2, 0.3), (13.5, -0.2), (13.3, 16.8), (-0.6, 14.6)]), 22, 25))
    # The middle bay of the front with WIELEMANS CEUPPENS, standing a little proud and higher.
    p.append(part(s.box(-0.8, 4.0, 4.6, 10.4), 0, 28))
    # The projecting floor slabs over the window bands on the side to the avenue du Pont de Luttre.
    for z in (6.0, 10.0, 14.0, 18.0):
        p.append(part(s.box(4.0, 34.0, -1.5, 0.0), z, z + 0.4))
    # A low roof box on the block, behind the front part.
    p.append(part(s.box(14.0, 30.0, 4.0, 13.0), 22, 24))
    # The grey link between the block and the tower.
    p.append(part(s.ring([(35.0, -1.4), (45.8, -1.9), (45.6, 13.0), (35.2, 12.3)]), 0, 21))
    # The brewery tower, with WIELEMANS and FORST.
    p.append(part(s.ring([(45.8, -1.9), (62.9, -2.6), (62.4, 7.8), (45.9, 6.8)]), 0, 25))
    # Its stair core at the west end, and the glazed box on it.
    p.append(part(s.box(56.0, 62.8, -2.4, 4.5), 25, 31))
    p.append(part(s.box(57.0, 62.0, -1.6, 3.6), 31, 33.5))
    return {
        'o': [outline],
        'p': p,
        'v': 315,
        'g': [
            '....###....',
            '....#.#....',
            '.####.####.',
            '.#..#.#..#.',
            '.####.####.',
            '.#..#.#..#.',
            '.####.####.',
            '.#..#.#..#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
        ],
    }
