"""Museo de Arte Moderno de Medellin (MAMM), Carrera 44 no. 19A-100, Ciudad del Rio, Medellin.

Two buildings side by side. To the west the Talleres Robledo, the steel workshops of the 1930s, refurbished for the
museum in 2009: three halls in a row, each with a pitched sheet-metal roof running east-west, the middle one tallest,
with a gabled end to the west carrying the name and a glazed lean-to arcade along the north side. To the east the
extension by Ctrl G and 51-1 Arquitectos (competition 2009, opened September 2015, about 7,000 m2 added to about
3,000 m2): boxes stacked and shifted on each other, a concrete box with the museum's name on the north front
overhanging the entrance on a slanted column, the auditorium under its east end, a long box of permanent galleries
above, and on top the events hall wrapped in a perforated metal screen with a roof garden.

Sources: OpenStreetMap way 191782365 (the outline of both buildings together, taken as it is); the north and east
elevations of the extension published by ArchDaily (with levels and a scale bar); photographs by Federico Cairoli
(ArchDaily) and on Wikimedia Commons ("Museo de Arte Moderno de Medellin desde Comfama 1/2.jpg", from the north,
during construction; "2018 Fachada del Museo de Arte Moderno de Medellin - Antiguos Talleres Robledo.jpg", the west
gable).

Published (elevations): roof of the extension 26.95 m, events hall floor 20.28, galleries floor 14.68, offices 4.88.
Read off the elevations at their scale: the boxes' extents and the underside of the overhang (from 2.9 m at its east
end to 7.7 m at the west). Estimated from photographs: the halls of the Talleres Robledo, their widths (12, 19 and
19.6 m) and heights (ridges 8.5, 12 and 10.5 m), and the low parts at the south-east corner.

`along` runs a little south of east (bearing 96.5), with the long north front of both buildings; `out` runs south.
The origin is the north-west corner of the Talleres Robledo; the old building runs along 0 to 51, the extension along
51 to 84, its north front at out 9.4 and its south front at about out 50.
"""


def draw(h):
    s = h.site(96.5, 6.2239383, -75.5744299)
    part = h.part
    outline = s.ring([
        (0.0, 0.0), (51.1, 0.0), (51.2, 1.4), (51.3, 9.9), (55.0, 9.9), (73.2, 9.5), (77.0, 9.4), (78.7, 9.4),
        (83.2, 9.3), (83.6, 24.3), (80.3, 24.4), (80.6, 37.6), (94.4, 36.8), (94.3, 44.9), (92.6, 44.9), (92.7, 48.9),
        (75.3, 49.3), (75.3, 50.8), (63.7, 51.1), (63.6, 49.0), (1.3, 50.6)])
    p = []
    # Talleres Robledo: three halls with pitched roofs running east-west.
    p.append(part(s.box(0.0, 51.2, 0.0, 12.0), 0, 8.5, 3.1, 'gabled'))     # north hall, arcade under it
    p.append(part(s.box(0.0, 51.2, 12.0, 31.0), 0, 12.0, 4.5, 'gabled'))   # middle hall, the named gable
    p.append(part(s.box(0.0, 51.2, 31.0, 50.6), 0, 10.5, 4.0, 'gabled'))   # south hall
    # Extension, the north box with the name: the auditorium under its east end, the entrance under its west end.
    p.append(part(s.box(68.3, 83.4, 9.4, 25.6), 0, 14.4))
    for a0, a1, base in ((64.8, 68.3, 3.0), (61.3, 64.8, 4.6), (57.8, 61.3, 6.2), (52.0, 57.8, 7.7)):
        p.append(part(s.box(a0, a1, 9.4, 25.6), base, 14.4))
    p.append(part(s.box(51.3, 68.3, 18.0, 25.6), 0, 7.7))                  # foyer behind the glass entrance
    p.append(part(s.box(57.5, 58.3, 9.8, 10.6), 0, 7.7))                   # the slanted column, stood upright
    # The middle: stairs and circulation that carry the galleries.
    p.append(part(s.box(54.0, 80.3, 25.6, 37.5), 0, 13.3))
    # South side: the low base, the patterned box and the grey box stacked on it.
    p.append(part(s.box(55.0, 80.3, 37.5, 50.0), 0, 4.7))
    p.append(part(s.box(57.0, 79.0, 34.0, 46.5), 4.7, 8.8))
    p.append(part(s.box(60.0, 77.0, 39.0, 49.0), 7.7, 13.3))
    p.append(part(s.ring([(80.3, 37.6), (94.4, 36.8), (94.3, 44.9), (92.6, 44.9), (92.7, 48.9), (75.3, 49.3),
                          (75.3, 50.8), (63.7, 51.1), (63.6, 50.0), (80.3, 50.0)]), 0, 4.7))
    # The permanent galleries, a long box above, set back from the north front.
    p.append(part(s.box(53.7, 84.3, 19.7, 50.9), 13.3, 20.0))
    # The events hall in its perforated screen, and the roof garden.
    p.append(part(s.box(51.5, 79.7, 17.5, 49.7), 20.0, 26.95))
    p.append(part(s.box(52.5, 78.7, 18.5, 48.7), 26.95, 28.0))
    # The grandstand steps at the north-east corner.
    p.append(part(s.box(83.4, 86.0, 11.0, 24.3), 0, 2.4))
    p.append(part(s.box(83.4, 84.7, 11.0, 24.3), 2.4, 3.5))
    g = [
        '...#####...',
        '...#####...',
        '..#######..',
        '..#######..',
        '.#####.....',
        '.#####..#..',
        '.####..###.',
        '.#...#####.',
        '.#..######.',
        '.#..######.',
        '...........',
    ]
    return {'o': [outline], 'p': p, 'v': 205, 'g': g}
