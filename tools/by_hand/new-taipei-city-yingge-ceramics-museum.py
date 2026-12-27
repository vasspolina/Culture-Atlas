"""New Taipei City Yingge Ceramics Museum, Wenhua Road, Yingge (Chien Hsueh-yi, opened 2000).

Three volumes side by side: a dark clad block of four floors raised on concrete columns, a taller hall of bare concrete
frames filled with glass, and in front of it a lens of glass with a long curved face; towards the street a free-standing
concrete wall with a great opening. From the museum's photographs on bella.tw and those on filmassist.ntpc.gov.tw and newtaipei.travel,
from the street side, the north-east and the west. The plan follows OpenStreetMap's outline, which agrees with Esri's
satellite picture once the lean of the roofs there (about 11 m to the north) is taken off; the street wall is read from
that picture and a panorama. No height is published: 25 m for the hall is measured against its 15 m front, the block
(21 m), the lens (15 m) and the street wall (9 m, a loose estimate) against the hall. Heights start from the
entrance bridge; the sunken pool and court below it are not drawn, nor the small glass passage on the west.
The south side is seen only from above. `along` runs 62 degrees, towards the street, and `out` runs 152 degrees, to the south.
"""
import math


def draw(h):
    s = h.site(62, 24.9492281, 121.3520952)
    p = []

    def add(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The dark block: a glass ground floor set back behind columns, four floors above.
    add(-38.5, 24, -9, 16, 0, 4.6)
    add(-38.5, 27.2, -9, 16.4, 4.6, 21)
    for o in (-8.2, -2.3, 3.6, 9.5, 15.4):
        add(26, 27, o - 0.5, o + 0.5, 0, 4.6)
    # The concrete and glass hall.
    add(-26.6, 17, -24.2, -9, 0, 25)
    # The lens of glass: an arc through its two tips and its crown.
    lens = [(29.4, -22.0), (24.8, -25.9), (19.5, -29.2), (14, -31.9), (8.2, -33.8), (2.2, -35.3), (-3.9, -36.1), (-10.2, -36),
            (-16.3, -35.0), (-22.2, -33.5), (-27.6, -31.2), (-33.2, -28.1), (-38.1, -24.4)]
    p.append(h.part(s.ring(lens), 0, 15))
    # The street wall, with its great opening and a small one.
    add(47.6, 49.8, -11, 13, 0, 9)
    add(47.6, 49.8, -36.6, -32, 0, 9)
    add(47.6, 49.8, -48, -40, 0, 9)
    add(47.6, 49.8, -32, -11, 7, 9)
    add(47.6, 49.8, -40, -36.6, 7, 9)
    o = s.ring([(-38.5, 16.4), (-38.5, -9), (-26.6, -9), (-26.6, -23.9)] + lens[::-1] + [(17, -22.5), (17, -9), (27.2, -9), (27.2, 16.4)])
    street = s.box(47.6, 49.8, -48, 13)
    mark = ['.....###...',
            '.....#.#...',
            '####.###...',
            '.....#.####',
            '####.######',
            '.....#.####',
            '####.######',
            '.....#.####',
            '#.#..######']
    return {'o': [o, street], 'p': p, 'v': 215, 'g': mark}
