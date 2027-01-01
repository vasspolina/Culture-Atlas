"""Gobi Museum of Nature and History, Dalanzadgad: the new museum of Umnugovi province (opened 2021): one block faced
in sand-coloured stone whose top slopes down from the south corner, a dark glazed wedge pushed out of its front, and in
front of it a low terrace that carries the museum's name and ends in the entrance pavilion.

The plan is OpenStreetMap's outline (mapped while it was being built), with the fussy back edge drawn straight; the
terrace and pavilion are placed from the Esri aerial picture, which is coarse here, and from the photographs. No
dimensions are published. Heights are read from photographs of the front with the name on the terrace wall (Alamy,
bumantourmongolia.com, Tripadvisor): the terrace wall is nearly twice a standing man (3.2 m), the pavilion about 4 m
by the people at its door, the front about 3.6 pavilions at its right end (14.5 m) and 4.3 at the south corner
(17.5 m). The outward lean of the walls is left out. How far the terrace runs forward is an estimate.
`along` runs north-east with the front (bearing 52), `out` runs south-east, to the forecourt.
"""


def draw(h):
    s = h.site(52, 43.583833, 104.426611)
    part, box = h.part, s.box
    plan = [(22.7, -16.3), (-1.3, -16.3), (-16.7, -8.6), (-17.9, -2.7), (-14.4, 12.3), (11.5, 12.1), (26.6, 4.6)]
    top = s.slope(((24.6, -16.3), (24.6, 12.3)), ((-17.9, -16.3), (-17.9, 12.3)), 14.5, 17.5)
    top[0] = [s.ring(plan)]
    p = [
        part(s.ring(plan), 0, 14.5),
        top,
        # The glazed wedge in the front, leaning back as it rises.
        part(box(-8.5, 9.0, 12.1, 15.6), 3.2, 6.4),
        part(box(-7.0, 7.5, 12.1, 14.0), 6.4, 9.0),
        # The terrace with the name on its wall, and the entrance pavilion at its north-east end.
        part(box(-23.0, 4.5, 12.1, 21.0), 0, 3.2),
        part(box(4.5, 13.5, 11.0, 20.0), 0, 4.0),
    ]
    outline = s.ring([(22.7, -16.3), (-1.3, -16.3), (-16.7, -8.6), (-17.9, -2.7), (-14.4, 12.1), (-23.0, 12.1), (-23.0, 21.0), (4.5, 21.0),
                      (4.5, 20.0), (13.5, 20.0), (13.5, 11.1), (26.6, 4.6)])
    # The block with its sloping top, the dark wedge in the front, the low terrace and the door.
    mark = ['##.........',
            '#####......',
            '########...',
            '###########',
            '###########',
            '##.......##',
            '###.....###',
            '###########',
            '###########',
            '########..#',
            '########..#']
    return {'o': [outline], 'p': p, 'v': 322, 'g': mark}
