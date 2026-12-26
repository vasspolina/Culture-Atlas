"""Weisman Art Museum, University of Minnesota, 333 East River Road, Minneapolis (Frank Gehry, 1993; enlarged by Gehry, 2011).

The plan is traced from the Esri aerial, on which OpenStreetMap's outline fits: brick galleries with raised skylights, the
three galleries of 2011 at the east end, the wavy steel canopy over the north terrace, and the crumpled steel front toward
the Mississippi. The front's pieces are placed from the aerial and from Commons photographs ("Weisman Art Museum 2015.jpg",
from the bridge; "building exterior - 01", "- 10", "- 20"; the view from across the river). No height is published that
I found: all heights are estimated from the photographs, with the garage doors and storeys for scale (the SAH Archipedia
counts five storeys and a peak one storey higher). The leaning and curling plates stand here as upright pieces.
Points are the aerial's own cells, 0.0741 m each: x runs east, y south.
"""
import math


def draw(h):
    s = h.site(0, 44.973096, -93.237206)
    part = h.part

    def m(x, y):
        return ((522 - y) * 0.0741, (x - 666) * 0.0741)

    def ring(*pts):
        return s.ring([m(*q) for q in pts])

    def box(x0, x1, y0, y1):
        return ring((x0, y0), (x1, y0), (x1, y1), (x0, y1))

    def drum(x, y, r):
        a, o = m(x, y)
        return s.circle(a, o, r * 0.0741, 20)

    def slope(r, base, top, roof, toward):
        q = part(r, base, top, roof, 'skillion')
        q[5] = toward
        return q

    p = [
        # The garage and plinth under the river front.
        part(ring((268, 455), (495, 430), (495, 755), (300, 755), (266, 735)), 0, 6),
        # The brick building: the tall west end, the galleries, the higher stepped spine, the north wing.
        part(ring((430, 480), (500, 475), (500, 755), (388, 755), (405, 700), (385, 655), (430, 615)), 0, 19),
        part(box(500, 675, 470, 755), 0, 20),
        part(box(675, 1218, 430, 750), 0, 16),
        part(ring((490, 430), (1025, 430), (1025, 582), (910, 582), (910, 542), (810, 542), (810, 503), (730, 503), (730, 470), (490, 470)), 0, 19),
        part(ring((480, 335), (750, 330), (750, 295), (1218, 295), (1215, 360), (1180, 425), (480, 425)), 0, 14.5),
        part(box(870, 1062, 238, 295), 0, 13),
        part(box(778, 1100, 190, 295), 0, 10.5),
        # The raised skylights over the galleries.
        part(ring((725, 625), (892, 625), (892, 690), (865, 690), (865, 730), (768, 730), (768, 708), (725, 708)), 16, 18.6),
        part(ring((1040, 625), (1132, 625), (1132, 655), (1165, 655), (1165, 708), (1132, 708), (1132, 730), (1040, 730), (1040, 708), (1000, 708), (1000, 645), (1040, 645)), 16, 18.6),
        part(box(902, 990, 380, 510), 16, 20.6),
        # The wavy canopy over the north terrace, and the smaller one over the west door.
        part(ring((748, 95), (858, 82), (858, 178), (742, 228)), 11.4, 13.0),
        part(ring((858, 82), (945, 85), (930, 172), (858, 178)), 13.2, 14.8),
        part(ring((945, 85), (1040, 105), (985, 182), (930, 172)), 14.2, 15.8),
        part(ring((1040, 105), (1200, 180), (1145, 230), (985, 182)), 11.8, 13.4),
        part(ring((655, 60), (720, 38), (790, 78), (750, 105)), 10.4, 11.8),
        slope(ring((535, 238), (705, 230), (690, 290), (620, 342), (562, 330)), 9.0, 12.4, 2.4, 270),
        # The deck to the bridge, with the name on its steel edge.
        part(ring((470, 235), (775, 235), (775, 330), (480, 335)), 5.6, 8.0),
        # The river front, from north to south. The tall round-nosed box and the drum beside it.
        part(ring((585, 335), (482, 335), (440, 332), (412, 350), (406, 378), (420, 405), (450, 425), (585, 425)), 7.0, 19.5),
        part(drum(395, 425, 60), 7.0, 15.0),
        part(drum(405, 435, 44), 4.5, 7.0),
        # A leaning shard, then the peak: a hooked plate, the lift tower behind it and a tall round bay.
        slope(ring((372, 462), (408, 488), (380, 535), (330, 500)), 4.0, 14.5, 3.0, 250),
        part(ring((385, 485), (445, 478), (440, 530), (372, 525)), 13.5, 24.8),
        part(box(432, 500, 482, 565), 19, 26.0),
        part(ring((440, 525), (440, 600), (400, 600), (385, 560), (400, 525)), 7.5, 23.6),
        part(drum(408, 600, 30), 12.0, 24.4),
        # The aprons that slide down over the plinth.
        slope(ring((385, 565), (395, 650), (285, 662), (300, 578)), 5.0, 12.0, 6.0, 270),
        slope(ring((392, 520), (398, 575), (325, 575), (335, 530)), 4.0, 13.5, 4.0, 270),
        part(ring((395, 645), (395, 690), (345, 690), (318, 672), (322, 650)), 6.0, 11.5),
        # The big swelling bay at the south corner, the smaller one on top of it, and the flat steel return.
        part(ring((395, 660), (350, 662), (312, 685), (292, 715), (290, 745), (330, 770), (395, 770)), 6.0, 16.4),
        part(ring((440, 650), (395, 655), (362, 680), (352, 712), (365, 745), (440, 755)), 16.4, 20.2),
        part(ring((286, 745), (330, 738), (385, 762), (580, 757), (580, 780), (440, 783), (372, 825), (296, 838)), 0, 16.0),
        part(box(635, 717, 755, 808), 0, 9),
        # The galleries of 2011: low brick boxes set askew, two with square lanterns.
        part(ring((1218, 425), (1358, 425), (1358, 572), (1218, 572)), 0, 13.0),
        part(ring((1218, 572), (1305, 572), (1440, 660), (1372, 782), (1300, 750), (1218, 750)), 0, 10.5),
        part(ring((1155, 755), (1300, 750), (1350, 825), (1222, 888)), 0, 10.0),
        part(ring((992, 797), (1070, 755), (1150, 755), (1188, 842), (1085, 920)), 0, 9.0),
        part(box(1278, 1370, 635, 722), 10.5, 15.5),
        part(ring((1236, 752), (1306, 727), (1340, 800), (1272, 832)), 10.0, 15.0),
    ]
    o = [(-24.4, -21.1), (-16.5, -16.9), (-6.9, -17.9), (-6.3, -15.8), (-2.2, -16.1), (-2.2, -21.0), (4.0, -20.9), (3.7, -16.1), (29.2, -15.6),
         (23.8, -19.2), (30.8, -27.7), (38.7, -21.7), (40.7, -25.5), (48.5, -21.1), (45.3, -14.9), (50.0, -17.7), (55.7, -9.6), (45.1, -2.2),
         (48.9, -2.3), (49.0, 8.2), (38.6, 8.0), (38.9, 15.8), (37.9, 17.8), (29.1, 18.3), (30.0, 24.3), (16.7, 26.7), (5.1, 24.9), (5.7, 18.1),
         (3.2, 18.0), (3.3, 15.7), (-2.6, 15.8), (0.2, 22.7), (-6.8, 21.9), (-17.5, 21.7), (-17.5, 16.2), (-20.2, 12.1), (-24.5, 9.3), (-24.4, 4.7),
         (-22.1, 3.4), (-21.1, 1.5), (-25.2, -2.9), (-29.4, -3.1), (-29.3, -15.1), (-28.4, -16.7), (-28.5, -21.9)]
    mark = ['.....##....',
            '....###....',
            '.##.####...',
            '.##.####.##',
            '.##########',
            '####.######',
            '#####.#####',
            '..#########',
            '..#########']
    # From the river, looking east at the steel front.
    return {'o': [s.ring([(n, e) for e, n in o])], 'p': p, 'v': 85, 'g': mark}
