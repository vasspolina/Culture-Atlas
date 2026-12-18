"""Teatro Massimo Vittorio Emanuele, Piazza Verdi, Palermo (G. B. F. Basile, competition 1864; built 1875 to 1897,
finished by Ernesto Basile).

OpenStreetMap outlines the theatre well (way 24937131, Teatro Massimo Vittorio Emanuele, 6,760 m2; it lies on the
Esri aerial view) but gives it one height of 60 m, so it stood as a tall slab. Here the outline is kept and the
volumes are set on it from the aerial view and photographs (Wikimedia Commons: "Teatro Massimo (Palermo) 01.jpg" and
"Teatro Massimo Vittorio Emanuele, Palermo.jpg" from the piazza, "Teatro Massimo Palermo 2016.jpg" and
"Il Teatro Massimo di Palermo.jpg" of the north side, "Teatro Massimo Fianco meridionale.jpg", "Via Donizetti
Palermo.jpg"). The parts: the front block on Piazza Verdi with the hexastyle Corinthian pronaos on its staircase;
the side wings under hipped tiled roofs; the two curved stair bays half way along, lower, under half cones; the
drum and low copper dome over the hall, with its bronze crown; behind the dome the large stage house under a gabled
roof, and the rear wings.

Published: the dome's span, 28.73 m (it.wikipedia), here a drum 31 m across as the aerial view measures it; the
building's 7,730 m2. Wikipedia's 60 m is not the height seen outside (it is OpenStreetMap's height too); one guide
gives the dome about 50 m. Estimated from the photographs, scaled by the front block's mapped width (68 m) and people
on the steps: front block cornice 15.3 m and attic 17.3 m; pronaos on a 4 m podium, columns to 16.7 m, pediment apex
24.6 m; curved bays 13.5 m with attic to 15.3 m; drum to 35 m, dome to 43 m, crown to 47 m; stage house walls
28 m, ridge 33.5 m. The dome's and stage house's places are read from the aerial view, corrected for its lean.

`along` runs from the back of the stage (along = -62.8) east-north-east down the theatre's axis to the front of the
pronaos (along = 59) and on down the steps; `out` runs square to it, to the south-south-east (negative: the north side,
via Bara all'Olivella; positive: the south side). The axis lies near out = 1.
"""

import math

OUTLINE = [[13.3577084, 38.1204757], [13.3575902, 38.1204298], [13.3574658, 38.1206279], [13.3573194, 38.1205711],
           [13.3573572, 38.1205109], [13.3571849, 38.120444], [13.357138, 38.1205013], [13.3570756, 38.1205281],
           [13.3570019, 38.1205274], [13.3569308, 38.1205006], [13.3568857, 38.1204406], [13.3568853, 38.1203671],
           [13.3569146, 38.120314], [13.3567381, 38.1202396], [13.3566854, 38.120317], [13.3565186, 38.1202467],
           [13.3566165, 38.1201028], [13.3564368, 38.1200271], [13.3566116, 38.1197703], [13.3567838, 38.1198429],
           [13.3568809, 38.1197003], [13.357033, 38.1197644], [13.3569893, 38.1198285], [13.357164, 38.1199021],
           [13.3571962, 38.1198548], [13.3572562, 38.1198254], [13.3573415, 38.1198267], [13.3574125, 38.1198535],
           [13.3574485, 38.1198912], [13.3574681, 38.1199459], [13.3574319, 38.1200035], [13.3576393, 38.1200841],
           [13.3576734, 38.1200298], [13.3577974, 38.120078], [13.3576811, 38.1202633], [13.3578102, 38.1203134],
           [13.3577084, 38.1204757]]


def draw(h):
    s = h.site(62.8, 38.12017, 13.35715)
    part = h.part
    p = []

    def gable_along(ring, base, top, roof):
        # a gabled roof whose ridge runs along the axis, across the part's long side
        p.append([[ring], base, top, roof, 'gabled', None, 1])

    # The whole ground the theatre covers, to the height of the curved bays.
    p.append([[OUTLINE], 0, 13.5, 0, '', None, 0])
    # The front block on the piazza and the side wings, to the attic, with their tiled roofs.
    wings = [(33.6, 47.9, -32.9, 35.0),       # front block
             (13.5, 33.6, -25.6, 28.0),       # side wings beside the dome
             (-11.0, 13.5, -23.7, 27.3),      # between the curved bays
             (-28.5, -11.0, -23.4, 27.2),     # beside the stage
             (-45.2, -28.5, -33.0, 35.6),     # rear cross wing
             (-62.8, -45.2, -14.5, 18.0)]     # rear block
    for a0, a1, o0, o1 in wings:
        p.append(part(s.box(a0, a1, o0, o1), 0, 17.3))
        p.append(part(s.box(a0 + 1, a1 - 1, o0 + 1, o1 - 1), 17.3, 20.3, 3.0, 'hipped'))
    # The two curved stair bays half way along: attic ring and a half cone with a small skylight dome.
    def half(a, o, r, deg0, face, n=16):
        # the outer half of a bay, run back to the wing's face
        pts = [(a + r * math.cos(math.radians(deg0 + 180 * i / n)), o + r * math.sin(math.radians(deg0 + 180 * i / n)))
               for i in range(n + 1)]
        return s.ring(pts + [(pts[-1][0], face), (pts[0][0], face)])
    for a, o, r, deg0, face in ((3.2, -28.0, 13.9, 180, -23.0), (0.8, 27.9, 14.3, 0, 26.5)):
        p.append(part(half(a, o, r - 0.3, deg0, face), 13.5, 15.3))
        p.append(part(half(a, o, r - 1.2, deg0, face), 15.3, 19.5, 4.2, 'cone'))
        p.append(part(s.circle(a, o, 2.6, 16), 18.0, 20.8, 1.6, 'dome'))
    # The pronaos: the podium at the head of the steps, the steps, six columns in front and one behind at each end,
    # the entablature and the pediment.
    p.append(part(s.box(47.5, 59.0, -8.0, 12.2), 0, 4.0))
    for i, (a0, z) in enumerate(((59.0, 3.0), (61.0, 2.0), (63.0, 1.0))):
        p.append(part(s.box(a0, a0 + 2.0, -6.0, 10.2), 0, z))
    cols = [-6.6 + i * 3.76 for i in range(6)]
    for o in cols:
        p.append(part(s.circle(57.9, o, 0.85, 12), 4.0, 16.7))
    for o in (cols[0], cols[-1]):
        p.append(part(s.circle(53.6, o, 0.85, 12), 4.0, 16.7))
    p.append(part(s.box(47.9, 50.5, -8.0, 12.2), 4.0, 16.7))
    p.append(part(s.box(47.9, 59.0, -8.0, 12.2), 16.7, 19.3))
    gable_along(s.box(47.9, 59.0, -8.0, 12.2), 19.3, 24.6, 5.3)
    # The dome over the hall: a stepped tiled skirt, the drum, its cornice, the low cap and the bronze crown.
    da, do = 12.5, 0.5
    p.append(part(s.circle(da, do, 17.5), 17.3, 20.5))
    p.append(part(s.circle(da, do, 16.5), 20.5, 23.0))
    p.append(part(s.circle(da, do, 15.5), 23.0, 34.0))
    p.append(part(s.circle(da, do, 16.1), 34.0, 35.0))
    p.append(part(s.circle(da, do, 15.0), 35.0, 43.0, 8.0, 'dome'))
    p.append(part(s.circle(da, do, 2.0, 16), 43.0, 47.0, 1.5, 'dome'))
    # The stage house behind the dome, under a gabled roof with its ridge on the axis.
    p.append(part(s.box(-34.0, -3.0, -19.5, 21.5), 0, 28.0))
    gable_along(s.box(-34.0, -3.0, -19.5, 21.5), 28.0, 33.5, 5.5)
    # Its mark: the dome and its crown over the pediment and the six columns on the steps.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Piazza Verdi: the camera looks west-south-west at the pronaos.
    return {'o': [OUTLINE], 'p': p, 'v': 243, 'g': mark}
