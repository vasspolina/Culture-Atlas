"""Nanjing Museum, 321 Zhongshan East Road (main hall Xu Jingzhi and Li Huibo, advised by Liang Sicheng and Liu Dunzhen,
1936 to 1948; Art Hall 1999; expansion by Cheng Taining, 2009 to 2013).

The record stands for the whole museum compound inside Zhongshan Gate; the building it is known by is the old main hall
(Laodian, now the Historical Hall), a nine-bay hall in the Liao manner under a hipped roof of brown glazed tiles, raised
on a white stone terrace at the north end of the long forecourt, with low winged side halls. There is no mapped file;
the outlines are OpenStreetMap's (ways 319998729 hall, 1517447676 and 319999662 side halls, 1517447675 Historical Hall,
1517447674 and parts 975251431-433 Special Exhibition Hall, 319999656 Art Hall, 319999658 visitor centre, 1517447685),
checked against Esri aerial imagery, where the red roof of the hall fits its outline (48.7 by 25.5 m) to about 3 m.
Published: nine bays, hipped roof, three-tier stone base, the hall jacked up 3 m in 2013 to the level of the entrance.
Estimated from Wikimedia Commons photographs (the forecourt views "Nanjing Museum.jpg" and "南京博物院外景20221230 01.jpg",
the close front views of the hall before and after 2009) and the roof's known width: terrace 5 m, eaves 12.5 m, ridge
18.5 m; side halls 12 m; the Special Exhibition Hall about 35 m to the top of its copper roof (OpenStreetMap gives 35
and 37.5 m, the forecourt photograph agrees); the Art Hall 14 to 20 m and the Historical Hall 14 m (both unseen behind
the hall in the photographs; OpenStreetMap's 40 m for the Art Hall does not match them). `along` runs east along the
hall's front from its south-west roof corner; `out` runs south, towards the forecourt (the hall's front eave is out = 0).
"""


def draw(h):
    s = h.site(94.834, 32.0434110, 118.8202282)
    part = h.part
    p = []
    # The old main hall: two terrace tiers, the hall body inside its eaves, the hipped roof.
    p.append(part(s.box(-12.5, 61.5, -23, 14), 0, 2.5))
    p.append(part(s.box(-1, 50, -24.5, 6), 2.5, 5.0))
    p.append(part(s.box(3, 45.7, -22, -3.5), 5.0, 11.5))
    p.append(part(s.box(0, 48.7, -25.5, 0), 11.5, 18.5, 6.0, 'hipped'))
    # The two side halls on the lower terrace, under hipped roofs.
    for a0, a1 in ((-12.5, -1.5), (50.5, 61.5)):
        p.append(part(s.box(a0, a1, -21.7, 8.7), 2.5, 12.0, 3.0, 'hipped'))
    # The Historical Hall of 2013 behind it, kept below the old roof, and the block north of it.
    hist = [(-42.0, -30.9), (0.1, -30.6), (0.0, -25.5), (48.7, -25.5), (48.8, -30.5), (56.9, -30.4), (57.3, -92.9),
            (-4.9, -93.2), (-5.2, -44.1), (-12.5, -44.1), (-12.4, -54.0), (-29.8, -54.1), (-29.9, -44.4), (-42.0, -44.4)]
    p.append(part(s.ring(hist), 0, 14.0))
    p.append(part(s.box(-4.5, 57.7, -116.2, -100.7), 0, 10.0))
    # The Special Exhibition Hall to the north-west: a low north end, a stone block, a copper band and its pyramid top.
    spec = [(-91.1, -106.6), (-42.0, -106.6), (-42.0, -23.6), (-86.8, -24.0), (-91.5, -24.0)]
    p.append(part(s.ring(spec), 0, 8.0))
    p.append(part(s.box(-91.3, -42.0, -80, -24), 8.0, 24.0))
    band = [(-80.1, -76.9), (-80.0, -71.4), (-86.1, -71.4), (-85.9, -36.9), (-79.7, -37.0), (-79.6, -31.6), (-45.8, -31.8),
            (-45.8, -38.0), (-41.6, -38.0), (-41.7, -70.6), (-47.0, -70.6), (-47.0, -77.2)]
    p.append(part(s.ring(band), 24.0, 29.0))
    p.append(part(s.box(-75.0, -49.0, -70.0, -43.8), 29.0, 35.0, 6.0, 'pyramidal'))
    # The Art Hall of 1999 along the west side of the forecourt: a stepped stone block with a glass pyramid.
    art = [(-93.2, 154.7), (-35.3, 155.7), (-35.4, 115.7), (-35.5, 89.9), (-33.2, 21.4), (-91.9, 20.2), (-92.5, 42.2),
           (-102.7, 42.1), (-103.2, 74.9), (-92.5, 75.1), (-92.9, 100.6), (-102.7, 100.4), (-103.3, 134.5), (-92.9, 134.7)]
    p.append(part(s.ring(art), 0, 14.0))
    p.append(part(s.box(-90, -40, 24, 112), 14.0, 20.0))
    p.append(part(s.box(-86, -61, 76, 99), 20.0, 24.0, 4.0, 'pyramidal'))
    # The visitor centre at the gate.
    visit = [(-73.5, 155.0), (-58.5, 155.3), (-58.6, 163.8), (-50.8, 163.6), (-50.6, 196.6), (-83.0, 195.1), (-82.9, 163.4),
             (-73.5, 163.8)]
    p.append(part(s.ring(visit), 0, 9.0))
    o = [s.box(-12.5, 61.5, -23, 14), s.ring(hist), s.box(-4.5, 57.7, -116.2, -100.7), s.ring(spec), s.ring(art), s.ring(visit)]
    # Its mark: the old hall from the forecourt, the curled ridge ends, the hipped roof, the columns, the terrace.
    mark = ['.#.......#.',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '...#####...',
            '###########']
    # Seen from the forecourt, looking north up the axis at the hall's front.
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
