"""Teatro Regio di Torino, Piazza Castello 215, Turin (front wing by Benedetto Alfieri, 1738 to 1740; the theatre behind it
burnt in 1936 and was rebuilt by Carlo Mollino with Marcello Zavelani Rossi, engineers Sergio Musmeci and Felice
Bertone, 1967 to 1973).

The ground is OpenStreetMap's outline (way 111499553, named Teatro Regio, Wikidata Q183202), which fits the satellite
image: the old porticoed wing along Piazza Castello, the foyer behind it, the auditorium walled by two curved brick
walls that swell towards Via Verdi and the street to the south, and the stage block square to Via Rossini. That outline
is kept. Sources for the rest: Esri satellite imagery (the oval shell of the auditorium roof, the square fly tower with
its ring of folded-plate pleats, the flat terraces round both), the photographs on Wikimedia Commons "Teatro Regio -
foto aerea.jpg" and "Torino 2014 (13).JPG" (both from above Palazzo Madama, looking east over the wing at the shell and
tower), "Teatro Regio (Turin).jpg" (the arcaded front), and street photographs of the brick walls, the dark-clad stage
block and the glazed foyer on manchesterhistory.net. Published: the plan (from the outline, 110 m by 87 m), the
hyperbolic-paraboloid shell over the hall, the arcade and three floors of the Alfieri front. Estimated: the wing's eaves
at 21 m and ridge at 25.5 m (from its storeys); the brick walls, foyer and terraces at 18 m; the stage block at 18 m
with a set-back top storey to 21.5 m; the shell's crown at 27 m and the fly tower at 33 m with pleats to 35 m, both
measured against the wing in the photograph from Palazzo Madama; the shell's and tower's plan from the satellite image.
`along` runs east-south-east from the front on Piazza Castello (0) to the back on Via Rossini (about 110); `out` runs
south-south-west from the north-west corner, so Via Verdi lies near out = 18 and the hall's axis at out = 52.5.
"""
import math


def draw(h):
    s = h.site(117.0, 45.0711494, 7.6876283)     # the north-west corner of the wing on Piazza Castello
    part = h.part
    p = []
    outline = [(0.0, 0.0), (17.1, 0.0), (17.2, 10.5), (17.3, 14.4), (17.0, 22.9), (25.6, 22.9), (25.6, 21.1), (25.2, 20.6),
               (25.4, 19.9), (26.0, 19.1), (26.6, 18.7), (27.6, 18.4), (28.5, 18.2), (31.4, 17.8), (32.7, 17.9), (34.2, 18.3),
               (37.4, 19.7), (40.6, 21.4), (44.6, 23.3), (46.1, 23.8), (47.6, 23.8), (50.7, 23.9), (55.8, 21.6), (62.5, 19.6),
               (66.5, 18.8), (69.9, 18.2), (75.9, 17.6), (80.5, 17.4), (84.8, 17.4), (89.7, 17.6), (94.1, 17.8), (98.8, 18.1),
               (102.3, 18.6), (109.1, 19.8), (109.3, 41.0), (109.7, 85.3), (101.2, 86.4), (97.5, 86.7), (94.1, 86.8),
               (91.8, 87.0), (89.2, 87.0), (84.5, 87.0), (72.3, 86.4), (68.7, 86.0), (65.2, 85.4), (61.2, 84.2), (56.4, 82.6),
               (51.9, 81.1), (50.4, 80.7), (48.9, 80.4), (47.0, 80.6), (45.7, 81.1), (42.7, 82.3), (33.7, 86.4), (32.5, 86.8),
               (30.8, 86.9), (26.7, 86.7), (25.9, 86.5), (25.6, 86.3), (25.5, 85.9), (25.8, 85.3), (25.8, 79.8), (13.9, 79.7),
               (14.1, 85.2), (9.6, 85.3), (5.5, 85.4), (1.2, 85.5), (1.2, 84.0), (1.2, 80.8), (1.2, 78.2), (1.7, 78.2),
               (1.7, 77.5), (1.1, 12.1), (1.0, 5.4), (0.0, 3.0), (0.0, 1.8)]
    o = s.ring(outline)
    # The body: foyer, the two curved brick walls of the hall and the stage block, all to the terraces at 18 m.
    p.append(part(o, 0, 18.0))
    # Alfieri's wing on Piazza Castello: arcade and three floors, a hipped tiled roof; deeper at its north end.
    p.append(part(s.box(0.6, 14.0, 0.0, 85.5), 0, 25.5, 4.5, 'hipped'))
    p.append(part(s.box(14.0, 17.1, 0.0, 22.9), 0, 21.0))
    # The stage block towards Via Rossini, clad in dark panels, with a set-back top storey.
    p.append(part(s.box(70.0, 107.0, 23.0, 82.0), 18.0, 21.5))
    # The auditorium's shell: an oval rising from the terraces to a low crown, the stage's end hidden in the tower.
    ca, co, ra, ro = 51.0, 52.5, 20.0, 23.5
    shell = s.ring([(ca + ra * math.cos(2 * math.pi * i / 40), co + ro * math.sin(2 * math.pi * i / 40)) for i in range(40)])
    p.append(part(shell, 18.0, 27.0, 9.0, 'dome'))
    # The fly tower: a box over the stage, its roof edged with a ring of folded-plate pleats.
    t0, t1, u0, u1 = 67.0, 92.0, 36.0, 69.0
    p.append(part(s.box(t0, t1, u0, u1), 0, 33.0))
    w = 2.1
    for i in range(6):                                   # six pleats on each 25 m side, seven on each 33 m side
        a = t0 + w + i * (t1 - t0 - 2 * w) / 5
        for u in (u0 + w, u1 - w):
            p.append(part(s.box(a - w, a + w, u - w, u + w), 33.0, 35.0, 2.0, 'pyramidal'))
    for i in range(1, 6):
        u = u0 + w + i * (u1 - u0 - 2 * w) / 6
        for a in (t0 + w, t1 - w):
            p.append(part(s.box(a - w, a + w, u - w, u + w), 33.0, 35.0, 2.0, 'pyramidal'))
    # Its mark: the fly tower and the shell rising behind the long arcaded front on Piazza Castello.
    mark = ['.......###.',
            '.......###.',
            '....######.',
            '..########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # The front faces west-south-west onto Piazza Castello: the camera looks east-south-east over it.
    return {'o': [o], 'p': p, 'v': 117, 'g': mark}
