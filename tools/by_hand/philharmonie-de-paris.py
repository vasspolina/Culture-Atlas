"""Philharmonie de Paris, Parc de la Villette, Porte de Pantin (Ateliers Jean Nouvel, 2007 to 2015).

There is no mapped file for this record. OpenStreetMap outlines the building as one plain way (21502894, named, with
the right Wikidata item), with no heights; the outline matches the IGN orthophoto and is kept here as the plinth. From
the orthophoto: the long blade along the south edge (its top a 5 m strip with solar panels, about 100 m long), the
flat belvedere in the middle of a faceted roof, the zigzag paths climbing the north slope, the low block at the
south-west corner and the long sloping parvis that runs south between the Cite de la musique and the boulevard down to
the Porte de Pantin. From photographs (Wikimedia Commons, "Philharmonie de Paris in July 2026.jpg" and "Philharmonie de
Paris at night.jpg", from the south-west; Danica O Kus for Dezeen, 2015, from the parvis looking north): the tall
south face, a plane that rises from the plinth at its west end and overhangs an open terrace, under which the steel
carapace of the hall bulges between two ledges.

Published: 52 m total height and the belvedere at 37 m (9th level); the projection face about 100 by 50 m.
Estimated: the plinth and terrace at 10 m, the upper ledge at 22 to 24 m, the steps of the roof between, the parvis
falling from 9 m to the street, and the blade's thickness. The orthophoto leans tall parts north, so the blade top
and the belvedere are moved back south by a few metres. `along` runs east-north-east along the blade (bearing 72);
`out` runs south-south-east, toward the parvis; the south face stands at out = 74, from along = -60 to 40.
"""


def draw(h):
    s = h.site(72, 48.89192, 2.39414)
    part = h.part
    p = []
    # The plinth: OpenStreetMap's outline, to the terrace level.
    plinth = [[2.393414, 48.8921195], [2.3935728, 48.8913972], [2.3936787, 48.8911165], [2.3938808, 48.8911385],
              [2.3939488, 48.8911489], [2.3941423, 48.8911958], [2.3943386, 48.8912457], [2.3948043, 48.8913614],
              [2.3949642, 48.8914012], [2.3948388, 48.8914314], [2.3948495, 48.8916665], [2.3948419, 48.8917722],
              [2.3947975, 48.8920703], [2.3947657, 48.8922246], [2.3947237, 48.8921702], [2.3946614, 48.8924127],
              [2.394733, 48.8924526], [2.3946431, 48.8927111], [2.3942639, 48.8925554], [2.393414, 48.8921195]]
    p.append([[plinth], 0, 10.0, 0, '', None, 0])
    # The low block at the south-west corner, in front of the blade's foot.
    p.append(part(s.box(-64, -48, 65, 93), 0, 9.0))
    # The parvis: a level terrace before the building, then the long ramp down to the Porte de Pantin, in steps.
    p.append(part(s.ring([(-48, 75), (-40, 95), (-19, 104), (23, 89), (35, 75)]), 0, 9.0))
    west, east = ((-19, 104), (2, 239)), ((23, 89), (13, 218))

    def edge(e, t):
        return (e[0][0] + (e[1][0] - e[0][0]) * t, e[0][1] + (e[1][1] - e[0][1]) * t)
    steps = (8.0, 6.5, 5.0, 3.5, 2.0)
    for i, z in enumerate(steps):
        t0, t1 = i / len(steps), (i + 1) / len(steps)
        p.append(part(s.ring([edge(west, t0), edge(west, t1), edge(east, t1), edge(east, t0)]), 0, z))
    p.append(part(s.ring([(2, 239), (-6, 252), (8, 248), (13, 218)]), 0, 1.0))
    # The body above the terrace, set in from the plinth behind the walkways on the west and north.
    body = [(-30, -30), (-52, 45), (-58, 72), (39, 72), (31, 66), (42, 30), (50, -18), (48, -42)]
    north = [(-30, -30), (-45, 24), (45, 18), (50, -18), (48, -42)]
    p.append(part(s.ring(north), 10.0, 18.0))
    # The roof climbs in faceted steps to the belvedere, round a point near its middle.
    ca, co = 0.0, 33.0

    def shrink(ring, f):
        return [(ca + (a - ca) * f, co + (o - co) * f) for a, o in ring]
    p.append(part(s.ring(shrink([(-30, -30), (-50, 40), (43, 38), (50, -18), (48, -42)], 0.92)), 18.0, 24.0))
    for z0, z1, f in ((24.0, 29.0, 0.8), (29.0, 33.0, 0.64)):
        p.append(part(s.ring(shrink(body, f)), z0, z1))
    belvedere = [(-26, 11), (0, 3), (27, 14), (35, 41), (21, 63), (-15, 60), (-32, 38)]
    p.append(part(s.ring(belvedere), 33.0, 37.0))
    # The hall's steel carapace, bulging in the open storey between the terrace and the upper ledge.
    for z0, z1, ra, ro in ((10.0, 13.0, 34, 17), (13.0, 19.0, 40, 22), (19.0, 22.0, 35, 18)):
        p.append(part(s.ring([(-8 + ra * c, 44 + ro * d) for c, d in
                              ((1, 0), (0.92, 0.38), (0.71, 0.71), (0.38, 0.92), (0, 1), (-0.38, 0.92), (-0.71, 0.71),
                               (-0.92, 0.38), (-1, 0), (-0.92, -0.38), (-0.71, -0.71), (-0.38, -0.92), (0, -1),
                               (0.38, -0.92), (0.71, -0.71), (0.92, -0.38))]), z0, z1))
    # The upper ledge and the overhang above the carapace.
    p.append(part(s.ring([(-55, 38), (-58, 72), (39, 72), (31, 66), (43, 38)]), 22.0, 24.0))
    # The blade: the south face, 100 m long, to 52 m; thicker low down, its west end coming down to the plinth.
    p.append(part(s.box(-60, 40, 60, 74), 24.0, 40.0))
    p.append(part(s.box(-60, 40, 67, 74), 40.0, 52.0))
    p.append(part(s.box(-60, -50, 62, 74), 10.0, 24.0))
    # The ground it covers: the plinth, the corner block and the parvis.
    parvis = s.ring([(-48, 75), (-40, 95), (-19, 104), (2, 239), (-6, 252), (8, 248), (13, 218), (23, 89), (35, 75)])
    o = [plinth, s.box(-64, -48, 65, 93), parvis]
    # Its mark: the south face, the blade over the open storey where the carapace bulges, on the plinth.
    mark = ['###########',
            '###########',
            '###########',
            '#.........#',
            '#..#####..#',
            '#.#######.#',
            '#..#####...',
            '###########',
            '###########']
    # Seen from the parvis, as in the photographs: the camera looks north-north-west at the south face.
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
