"""Staatstheater Stuttgart: the Opernhaus, or Grosses Haus (Max Littmann, 1909 to 1912), Oberer Schlossgarten 6.

The record stands for the opera house, the Littmann building on the Eckensee; OpenStreetMap names it Opernhaus
(way 442911745, Wikidata Q17128255) and the pin lies inside it. The Schauspielhaus to the north and Stirling's
Kammertheater to the east are separate buildings and are not drawn. OpenStreetMap's outline is right and is kept
(copied into this file in metres), but it stood as one 19 m block under a gable.

The building splits into auditorium, stage house and rear stage, on one axis that runs east-south-east from the lake.
To the lake it turns a convex front with paired Ionic columns, whose curve follows the auditorium; behind the portico
terrace the auditorium rises one more storey under a low copper roof, and behind that the stage house stands far
above everything, under a gable whose pediments face the lake and the street at the back. A transept with a pediment
crosses the building at the stage on the south side (the side stage lies on the north). Sources: the German Wikipedia
article on the Staatstheater (layout, convex front); photographs on Wikimedia Commons: the front across the Eckensee,
the south side, the rear on Konrad-Adenauer-Strasse, the view from the Fernsehturm, and 1912 postcards. The north side
was not seen: its transept is drawn as the south one, with the later side-stage extension beyond it kept low.

Published: the stage's fly gallery (Schnurboden) at about 25.2 m and the machine floor at about 27.5 m above the stage,
the gallery about 28 by 21.8 m (Kunkel survey of the stage, 2014, for the state renovation study). From these the stage
house's eaves are put at 30 m and, with its pediment scaled from the rear photograph, its ridge at 38.5 m. Estimated
from the photographs: cornice of the main body 15 m, auditorium upper storey 19 m and its roof 21.5 m, transept
pediments 23 m, rear stage 20.5 m. The front's curve is fitted to the mapped outline: radius about 32 m.

`along` runs on the axis from the convex front (along about -48) to the rear facade (along 42); `out` runs square to
it, to the south-south-west; the axis lies at out = -1.
"""
import math


def draw(h):
    s = h.site(114.5)
    part = h.part
    # OpenStreetMap's outline of the Opernhaus, in this frame (to 0.1 m).
    plan = [(-23.0, 22.2), (-23.1, 25.4), (-34.1, 25.6), (-34.0, 22.2), (-41.1, 22.4), (-41.2, 17.8), (-43.2, 15.3),
            (-46.0, 10.1), (-48.2, 2.0), (-48.3, -4.1), (-46.2, -12.5), (-43.3, -18.1), (-41.3, -20.3), (-41.3, -24.7),
            (-4.0, -24.7), (-3.9, -38.5), (16.7, -38.7), (19.7, -38.6), (20.0, -24.9), (41.5, -24.8), (41.5, -23.6),
            (42.0, -23.5), (42.1, -16.8), (41.6, -16.9), (41.7, -15.4), (40.4, -15.5), (40.5, 13.1), (41.9, 13.1),
            (41.9, 14.3), (42.2, 14.3), (42.3, 21.0), (42.0, 20.9), (41.9, 22.5), (19.9, 22.3), (19.9, 26.4),
            (15.6, 26.5), (15.6, 31.1), (0.6, 31.0), (0.5, 26.4), (-3.8, 26.5), (-3.8, 22.5)]
    outline = [s.ring(plan)]
    # The whole outline stands to the main cornice, less the strip under the carriage canopy (plan[1:3]) and the
    # porch in front of the south transept (plan[35:38]), which are drawn low.
    body = s.ring(plan[:1] + plan[3:35] + plan[38:])
    p = [part(body, 0, 15.0)]
    # The porch with its balcony, in front of the south transept.
    p.append(part(s.box(0.6, 15.6, 26.4, 31.1), 0, 6.5))
    # The carriage canopy on the south side.
    p.append(part(s.box(-34.1, -23.0, 22.2, 25.6), 4.2, 5.0))
    # The auditorium's upper storey behind the portico terrace, its front curved on the facade's centre, under the
    # low copper roof; the lantern on top.
    ca, co, r = -16.6, -1.0, 27.0
    front = [(ca - math.sqrt(r * r - (o - co) ** 2), o) for o in [17 - 36 * i / 12 for i in range(13)]]
    p.append(part(s.ring(front + [(-5, -19), (-5, 17)]), 15.0, 21.5, 2.5, 'hipped'))
    p.append(part(s.box(-25, -20, -3.5, 1.5), 21.5, 23.0))
    # The stage house: eaves 30 m, the ridge on the axis, pediments to the lake and to the rear.
    p.append(part(s.box(-5, 25, -13, 11), 15.0, 38.5, 8.5, 'gabled'))
    # The transepts at the stage, each with a pediment to the side.
    p.append(part(s.box(0.5, 19.9, 0, 26.4), 15.0, 23.0, 5.0, 'gabled'))
    p.append(part(s.box(0.5, 19.9, -28.4, -2), 15.0, 23.0, 5.0, 'gabled'))
    # The rear block's raised middle and, over it, the rear stage.
    p.append(part(s.box(20, 41, -17, 15), 15.0, 17.5))
    p.append(part(s.box(25, 36, -12, 10), 17.5, 20.5))
    # Its mark: the stage house's pediment over the auditorium and the curved front of paired columns.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    # Seen from the Eckensee, looking east-south-east at the columned front.
    return {'o': outline, 'p': p, 'v': 115, 'g': mark}
