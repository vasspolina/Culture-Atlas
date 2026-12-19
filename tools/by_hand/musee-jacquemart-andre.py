"""Musee Jacquemart-Andre, 158 boulevard Haussmann, Paris (hotel of Edouard Andre, Henri Parent, 1869 to 1875; museum
since 1913).

The house stands across its plot with two faces. To the boulevard (south) it shows its garden front, raised on a
terrace above a rusticated street wall, with a rounded central bay under a dome and a low pavilion with a square domed
roof at each end of the terrace. To the north lies the cour d'honneur, entered through a covered gateway from the
boulevard and closed by a one-storey hemicycle wing with a balustraded flat roof. The courtyard front has two storeys,
a balustrade, a mansard with dormers, a pedimented central bay and a single-storey Ionic portico.

Sources: OpenStreetMap way 68804399, "Musee Jacquemart-Andre" (cadastre, one flat block with no heights). Its outline
matches the Esri World Imagery aerial to about 2 m and is kept as the outline. The hemicycle is the curved inner edge of
way 311694444; its outer edge and depth (about 4.5 m) come from the aerial. Photographs seen, on Wikimedia Commons:
"Musee Jacquemart-Andre, Paris 8e 4-1" (the boulevard front), "Musee Jacquemart Andre, Paris May 2014" (courtyard
portico), "Musee Jacquemart Andre 2007 - Recoura" (the courtyard with the hemicycle), and "Musee Jacquemart Andre
terrasse" (the terrace, rotunda and east pavilion). French Wikipedia describes the layout. Published: none of the
heights. Estimated from the photographs: the terrace 3.3 m above the boulevard; the courtyard and terrace at that
level, so every height adds 3 m; the main cornice and balustrade at 17 m, the mansard to 21.5 m, the courtyard
pediment bay to 24 m, the rotunda dome to 25 m, the end pavilions to 14.5 m, the hemicycle wing 9.5 m, the portico
10 m. The plan comes from OpenStreetMap and the aerial. The rotunda's radius (6.5 m) and the boulevard front's line
(12 m back from the terrace edge) are measured on the aerial.

Frame: h.site(86.7) at the house's south-west corner on the boulevard: `along` runs east along boulevard Haussmann,
0 to 55 m; `out` runs south, toward the boulevard, so the house and the courtyard lie at negative out. The courtyard
front is at out = -37, the boulevard front at out = -12, the terrace edge at out = 0.
"""
import math

LAT, LON = 48.8752297, 2.3101886
BEARING = 86.7

# OpenStreetMap way 68804399 in (along, out), the cadastre outline of the house, its terrace and the east strip.
OUTLINE = [(0.0, 0.0), (15.9, 0.0), (44.0, -0.1), (54.9, -0.1), (54.6, -60.9), (46.0, -56.6), (48.5, -52.5),
           (50.4, -48.7), (51.2, -43.5), (51.7, -40.3), (51.3, -33.4), (46.6, -33.7), (46.8, -37.1), (31.4, -37.0),
           (31.5, -37.6), (23.0, -37.5), (23.0, -36.9), (7.8, -36.9), (7.9, -33.7), (2.8, -33.3), (2.8, -39.1),
           (2.6, -42.6), (0.1, -42.7), (0.0, -15.7)]

G = 3.0   # the courtyard and terrace stand about this far above the boulevard


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    # Terrace, raised on its rusticated wall along the boulevard.
    p.append(part(s.box(0.3, 54.6, -12.5, -0.3), 0, 3.3))
    # Main body: two storeys to the balustrade, then the mansard with its dormers.
    p.append(part(s.box(0.3, 52.0, -37.0, -12.0), 0, G + 18.5, 4.5, 'mansard'))
    # Courtyard front: the pedimented central bay, and the Ionic portico before it.
    p.append(part(s.box(21.5, 33.5, -38.0, -31.0), 0, G + 21.0, 5.0, 'hipped'))
    p.append(part(s.box(20.5, 34.5, -40.0, -37.0), 0, G + 7.0))
    # Boulevard front: the rounded central bay under its dome.
    p.append(part(s.circle(27.2, -14.0, 6.5, 32), 0, G + 22.0, 7.5, 'dome'))
    # The two pavilions at the ends of the terrace, one storey under square domed roofs.
    for a0, a1 in ((0.5, 10.0), (45.0, 54.5)):
        p.append(part(s.box(a0, a1, -12.5, -0.8), 0, 14.5, 4.0, 'dome'))
    # The hemicycle wing closing the courtyard: a half ellipse, one storey with a flat balustraded roof.
    ca, co = 27.2, -38.0
    ai, bi, ao, bo = 19.5, 24.0, 24.2, 28.0
    n = 12
    for i in range(n):
        t0, t1 = math.pi * i / n, math.pi * (i + 1) / n
        ring = [(ca - ai * math.cos(t0), co - bi * math.sin(t0)), (ca - ao * math.cos(t0), co - bo * math.sin(t0)),
                (ca - ao * math.cos(t1), co - bo * math.sin(t1)), (ca - ai * math.cos(t1), co - bi * math.sin(t1))]
        p.append(part(s.ring(ring), 0, G + 6.5))
    outline = s.ring(OUTLINE)
    arc = [(ca - ao * math.cos(math.pi * i / 24), co - bo * math.sin(math.pi * i / 24)) for i in range(25)]
    arc += [(ca - ai * math.cos(math.pi * i / 24), co - bi * math.sin(math.pi * i / 24)) for i in range(24, -1, -1)]
    # Its mark: the boulevard front, the domed rotunda between the two wings, over the terrace wall.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the boulevard, looking north at the garden front and its rotunda.
    return {'o': [outline, s.ring(arc)], 'p': p, 'v': 357, 'g': mark}
