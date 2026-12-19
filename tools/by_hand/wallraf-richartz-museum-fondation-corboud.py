"""Wallraf-Richartz-Museum & Fondation Corboud, Obenmarspforten 40, Cologne (Oswald Mathias Ungers; competition won
1996, foundation stone 1998, opened 19 January 2001): a closed block of tuff with a dark basalt-lava base, between the
Rathaus and the Gürzenich, Obenmarspforten on its north, Martinstraße on its east, Gülichplatz and Quatermarkt on its
west.

Sources: OpenStreetMap's outline (way 334084512, named for the museum), which matches the photographs: a near-square
north block, a recess on the Martinstraße side, and on the west the saw-toothed row of stone slabs that step out
towards Quatermarkt, each with a tall window on its north face. Photographs on Wikimedia Commons ("Ungersbau"):
the north front from the Rathausplatz, the north-west corner with the painters' names cut into the stone, the slabs
from Gülichplatz and from Quatermarkt, the roof from the cathedral (north) and an oblique aerial from the north-east.
No height is published that I found; every height is an estimate. The roof parapet is level all round at about 28 m
(people at the north-west corner as the ruler, about 34 px to the metre over a 995 px corner; the slabs reach the
same height, by their stepping in the Quatermarkt photograph). On the roof: a stone box about 2.5 m high over the
middle of the north block (its width and setback measured on the cathedral view, its depth from the same view and
the aerial), a low glazed ridge over the joint between the north block and the southern part (aerial), and a glazed
top storey, about 3 m, over the south-west (cathedral view; its extent is the roughest estimate here). The low
annex in the notch at the south-east (OpenStreetMap way 334084514, towards the Gürzenich) is not part of the museum's
outline and is not drawn. Positions are in metres from the pin: `along` runs north and `out` runs east.
"""

TOP = 28.0


def draw(h):
    s = h.site(0)           # along = north, out = east
    part = h.part

    def ring(pts):          # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # The north block on Obenmarspforten, with the painters' names on its north and west fronts.
    p.append(part(ring([(-17.0, 14.5), (-18.0, -15.3), (-12.2, -15.5), (-12.25, -16.4), (17.4, -16.5), (17.5, -13.2),
                        (18.4, 13.3)]), 0, TOP))
    # The southern part, from the recess on Martinstraße to the south front, behind the slabs.
    p.append(part(ring([(-12.25, -16.4), (11.7, -16.3), (11.6, -18.5), (11.5, -20.1), (15.4, -20.2), (15.1, -28.8),
                        (14.4, -28.9), (1.7, -30.0), (1.7, -29.4), (-3.1, -29.3), (-3.5, -40.4), (-22.6, -40.2),
                        (-22.6, -32.4), (-19.2, -32.4), (-19.2, -25.8), (-16.0, -25.8), (-16.0, -19.2),
                        (-12.4, -19.3)]), 0, TOP))
    # The three stone slabs stepping out towards Quatermarkt; the last is the south-west corner.
    p.append(part(ring([(-16.0, -19.2), (-21.0, -19.0), (-21.2, -25.8), (-16.0, -25.8)]), 0, TOP))
    p.append(part(ring([(-19.2, -25.8), (-24.2, -25.7), (-24.4, -32.4), (-19.2, -32.4)]), 0, TOP))
    p.append(part(ring([(-22.6, -32.4), (-27.3, -32.3), (-27.8, -38.2), (-27.6, -40.1), (-22.6, -40.2)]), 0, TOP))
    # On the roof: the stone box over the north block, the glazed ridge over the joint, the glazed top storey.
    p.append(part(box(-6.6, 5.7, -8.3, 8.2), TOP, TOP + 2.5))
    p.append(part(box(-9.0, 15.0, -18.4, -14.6), TOP, TOP + 1.2))
    p.append(part(box(-21.0, -5.0, -35.0, -24.0), TOP, TOP + 3.0))

    o = [(-17.0, 14.5), (-18.0, -15.3), (-12.2, -15.5), (-12.4, -19.3), (-21.0, -19.0), (-21.2, -25.8), (-24.2, -25.7),
         (-24.4, -32.4), (-27.3, -32.3), (-27.8, -38.2), (-27.6, -40.1), (-3.5, -40.4), (-3.1, -29.3), (1.7, -29.4),
         (1.7, -30.0), (14.4, -28.9), (15.1, -28.8), (15.4, -20.2), (11.5, -20.1), (11.7, -16.3), (17.4, -16.5),
         (17.5, -13.2), (18.4, 13.3)]
    # Its mark: the block from the north-west, the box on its roof, two rows of name plates, the glazed base, the
    # slabs stepping away on the right.
    mark = ['...####....',
            '##########.',
            '##########.',
            '#.##.##.##.',
            '##########.',
            '#.##.##.##.',
            '########.#.',
            '########.##',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Obenmarspforten and Gülichplatz: the camera looks south-east at the north and west fronts.
    return {'o': [ring(o)], 'p': p, 'v': 150, 'g': mark}
