"""Te Uru Waitakere Contemporary Gallery, 420 Titirangi Road, Titirangi, Auckland (Mitchell & Stout Architects,
opened 2014), the new gallery building beside Lopdell House (1930, heritage list 9823), joined to it by a glass bridge.

The record is the gallery organisation; by the organisation rule it is drawn as the building it occupies, the 2014
gallery. Lopdell House next door (staff offices, roof sculpture court) is not drawn here.

The building is a block clad in green-painted aluminium shingles on a site that falls away south from Titirangi Road
into the bush: six levels, three above the street and three partly sunk into the slope (Dezeen), about 1,700 m2
(ArchDaily, Dezeen). Its stacked galleries match the height of Lopdell House (Architizer). On the street front a
photograph (Patrick Reynolds, on Dezeen) shows a solid full-height mass at the west and, at the east next to Lopdell
House, a low curved volume (the almond-shaped stair) set back under a deep overhang of the top gallery. A glazed
porthole in the roof lights the double-height top gallery. A glass stair is attached at the back.

Sources: OpenStreetMap way 541451439 ('Te Uru Waitakere Contemporary Gallery'), kept as the outline and the frame;
Dezeen (19 Jul 2015, photographs and text), ArchDaily, Architizer. Published: the outline, six levels (three above the
street), the floor area. Estimated: the street-side height 16 m (Lopdell House's street parapet, four storeys), the
overhang from 10.5 m, the stair drum 9 m, the roof porthole, the glazed stair bumps 13 m. The model stands on the
street level; the three lower levels down the slope at the back cannot be shown.

`along` runs east-north-east along the Titirangi Road front from the north-west corner (bearing 72); `out` runs south
into the site, away from the road.
"""


def draw(h):
    s = h.site(72, -36.9382859, 174.6550481)
    P = h.part
    TOP = 16.0
    ring = [[174.6552545, -36.9382324], [174.6553309, -36.9384395], [174.6553327, -36.9384451],
            [174.6553331, -36.9384462], [174.6551737, -36.9384823], [174.6551803, -36.9384955],
            [174.6551372, -36.9385074], [174.6551325, -36.938493], [174.6551282, -36.9384798],
            [174.6551096, -36.9384829], [174.6550756, -36.9383933], [174.6550696, -36.9383777],
            [174.6550851, -36.9383726], [174.6550481, -36.9382859], [174.6552545, -36.9382324]]
    p = [
        # the gallery block behind the street front
        P(s.box(0, 18.6, 6, 24.0), 0, TOP),
        # solid full-height west part of the street front, its lower corner cut back
        P(s.ring([(0, 0), (9.5, 0), (9.5, 6), (0, 6)]), 3.5, TOP),
        P(s.ring([(1.0, 1.0), (9.5, 1.0), (9.5, 6), (0.6, 6)]), 0, 3.5),
        # east part: the curved stair volume set back under the top gallery's overhang
        P(s.ring([(9.5, 6), (9.5, 3.2), (11, 2.0), (13, 1.4), (15.5, 1.6), (17.5, 2.6), (18.8, 4.2), (18.8, 6)]), 0, 9.0),
        P(s.ring([(9.5, 0), (19.3, 0), (18.8, 6), (9.5, 6)]), 10.5, TOP),
        # roof porthole over the double-height top gallery
        P(s.circle(10, 14, 2.6, 24), TOP, TOP + 1.0),
        # glazed stairs on the west side and at the back
        P(s.ring([(-1.4, 12.1), (0, 12.1), (0, 22.6), (-1.6, 22.5)]), 0, 13.0),
        P(s.ring([(0, 24.0), (4.0, 24.0), (4.0, 25.8), (-0.1, 25.9)]), 0, 13.0),
    ]
    g = ['...........',
         '.#########.',
         '.#########.',
         '.#########.',
         '......####.',
         '..###.####.',
         '.####.####.',
         '.####.####.',
         '.####.####.',
         '.#########.',
         '...........']
    return {'o': [ring], 'p': p, 'v': 162, 'g': g}
