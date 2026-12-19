"""Bauhaus-Archiv / Museum fuer Gestaltung, Berlin (Walter Gropius and TAC, designed 1964 for Darmstadt; built in
Berlin 1976 to 1979 by Alex Cvijanovic and Hans Bandel; extension by Staab Architekten, 2019 to 2026).

Drawn in its state of late 2026: the Gropius building with its fourteen shed roofs, and of the extension the parts that
stand above ground, the glass tower and the long cafe and shop building beside Von-der-Heydt-Strasse. The exhibition
halls of the extension lie under a plateau and are not drawn. The tower is seen finished, clad and glazed, in a photograph
from the Landwehrkanal (Wikimedia Commons, "Bauhaus Archive Extension from the Landwehrkanal"); the Bauhaus-Archiv's
press release of September 2025 calls it built ("has gained ... a 20-metre glass-encased tower"); the building work as a
whole was to be finished at the end of 2026, the museum opens in winter 2027/28.

Sources: OpenStreetMap (the museum outline, way 747465416, and its parts: the two-storey blocks, the one-storey hall and
the fourteen sheds, four in the north group and five in each of the two southern groups; the tower, way 1201707168);
Esri World Imagery, which matches the mapped sheds to a metre and shows the cafe building, about 50 by 11 m, not yet
mapped; photographs on Wikimedia Commons of the shed ends from the canal path, from the entrance ramp and along a row.
Published: the tower's 20 m. Estimated from the photographs: the blocks at 7 m, the one-storey link at 4 m, the sheds
rising from 7.2 m to 10 m with a quarter-round back (rise about equal to the shed's width, as the end walls show), the
glazed high side facing north-north-west, as in the photograph from the west end; the cafe building at 6 m.

Each shed is three stacked slices stepping down from its high (glazed) side, so the row reads as a saw. `along` runs
east-north-east (68 degrees), with Von-der-Heydt-Strasse and the canal; `out` runs south-south-east, toward the
Landwehrkanal. The Gropius building lies between along = -31 and 33; the tower and the cafe stand to its west, toward
Klingelhoeferstrasse.
"""


def draw(h):
    s = h.site(68)
    part = h.part
    box = s.box
    p = []
    BLOCK, LINK, EAVE, TOP = 7.0, 4.0, 7.2, 10.0

    # The two-storey north block (L-shaped), with the round stair at its north-west corner.
    p.append(part(box(-12.1, 33.3, -21.9, -14.0), 0, BLOCK))
    p.append(part(box(-19.7, -12.1, -21.9, -8.0), 0, BLOCK))
    p.append(part(box(8.2, 33.3, -14.0, -5.4), 0, BLOCK))
    p.append(part(box(5.5, 8.2, -14.0, -0.8), 0, BLOCK))
    p.append(part(box(-12.3, -8.4, -28.2, -21.9), 0, BLOCK))
    p.append(part(box(8.1, 12.5, -0.7, 3.5), 0, BLOCK))
    # The one-storey link between the north and south wings (entrance level).
    p.append(part(box(-9.1, 8.2, -0.7, 7.3), 0, LINK))
    # The south wing along the canal: a lower middle between the two shed halls.
    p.append(part(box(-20.6, 10.4, 7.2, 21.0), 0, 6.5))

    # The three shed halls: a block to the eaves, then each shed in three slices.
    def shed_hall(a0, a1, outs):
        o_lo, o_hi = min(o for o, _ in outs), max(o for _, o in outs)
        p.append(part(box(a0, a1, o_lo, o_hi), 0, EAVE))
        for o0, o1 in outs:
            w = o1 - o0
            p.append(part(box(a0, a1, o0, o1), EAVE, 8.8))
            p.append(part(box(a0, a1, o0, o0 + w * 2 / 3), 8.8, 9.6))
            p.append(part(box(a0, a1, o0, o0 + w / 3), 9.6, TOP))
    south = [(7.3, 10.0), (10.5, 13.1), (13.5, 16.2), (16.6, 19.3), (19.6, 22.2)]
    shed_hall(-31.2, -20.6, south)
    shed_hall(10.4, 21.1, south)
    shed_hall(-9.1, 5.5, [(-14.3, -11.8), (-10.7, -8.4), (-6.9, -4.5), (-3.1, -0.7)])

    # Staab's extension above ground: the glass tower and the long cafe and shop building.
    tower = box(-76.1, -58.7, -17.8, -1.0)
    cafe = box(-81.0, -30.0, -35.0, -24.0)
    p.append(part(tower, 0, 20.0))
    p.append(part(cafe, 0, 6.0))

    museum = s.ring([(-19.7, -21.9), (-12.3, -21.9), (-12.3, -28.2), (-8.4, -28.2), (-8.4, -21.9), (33.3, -21.9),
                     (33.3, -5.3), (8.2, -5.3), (8.2, -0.7), (12.5, -0.7), (12.5, 3.5), (8.1, 3.5), (8.1, 7.2),
                     (21.1, 7.2), (21.1, 22.0), (10.4, 22.0), (10.4, 21.0), (-20.6, 21.0), (-20.6, 22.2),
                     (-31.2, 22.2), (-31.2, 7.3), (-9.1, 7.3), (-9.1, -14.3), (-12.1, -14.3), (-12.1, -8.0),
                     (-19.7, -8.0)])
    # Its mark: the row of sheds, each with its upright glazed side and its quarter-round back.
    mark = ['#...#...#..',
            '##..##..##.',
            '###.###.###',
            '###########',
            '###########',
            '###########']
    # From the canal path at the south-west, looking north-east at the shed ends and the canal front.
    return {'o': [museum, tower, cafe], 'p': p, 'v': 40, 'g': mark}
