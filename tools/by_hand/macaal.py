"""MACAAL, Musée d'Art Contemporain Africain Al Maaden, Al Maaden, Sidi Youssef Ben Ali, Marrakech (Didier Lefort;
opened 2016; renovated after the 2023 earthquake by Lazraq Studio, architect Manar Charoub, reopened 2025).

From the photograph of the entrance court on macaal.org (2025, by Ayoub El Bardii), the 2019 picture in the Wikipedia
article ("Bâtiment MACAAL.png") and aerial imagery of the site (Google and Esri), read against OpenStreetMap's footprint
(way 1238878729, named MACAAL), which the aerial view confirms. A box of ochre brick and rendered walls on two floors,
about 31 by 24 m, its long side running from northwest to southeast; on its northwest face two tall rendered towers
with slit louvres at the top stand either side of a glazed entrance bay; to their left a one-storey gallery wing runs
out into the court, its roof a terrace of parasols and palms behind a planted parapet; to their right the main block
shows a plain brick face. In front, a court with a round fountain and a palm. On the main roof a long glazed lantern
runs down the middle. Only the footprint (from OpenStreetMap) and the two floors (Wikipedia) are published; the
heights are estimated from the photographs (towers about 13 m, main block about 10 m, wing about 5.5 m), and the
wing, the towers and the lantern are placed from the aerial view.
`along` runs down the northeast face from the north corner (0) to the east corner (31 m), southeast; `out` runs
square to it, southwest across the building (the southwest face at out = 23.7 to 24.5). The entrance face is at
along = 0, the wing reaches out into the court to along = -15.
"""


def draw(h):
    s = h.site(136.5, 31.6002674, -7.9498367)     # the north corner of the mapped footprint
    part = h.part
    # The mapped footprint: north, east, south and west corners.
    main = [(0.0, 0.0), (31.13, 0.0), (32.05, 24.51), (0.08, 23.69)]
    p = []
    # The main block on two floors, with a low parapet round its roof terrace.
    p.append(part(s.ring(main), 0, 10.0))
    p.append(part(s.box(0, 31.1, 0, 0.5), 10.0, 10.9))
    p.append(part(s.ring([(0.08, 23.69), (32.05, 24.51), (32.03, 24.0), (0.07, 23.19)]), 10.0, 10.9))
    p.append(part(s.box(0, 0.6, 0, 23.7), 10.0, 10.9))
    p.append(part(s.ring([(31.13, 0.0), (32.05, 24.51), (31.45, 24.5), (30.53, 0.0)]), 10.0, 10.9))
    # The glazed lantern down the middle of the roof.
    p.append(part(s.box(8, 23, 8, 12), 10.0, 11.6))
    # The low structure at the southeast end of the roof (a stair head, from the aerial view).
    p.append(part(s.box(25, 29, 10.5, 14.5), 10.0, 12.4))
    # The two towers either side of the entrance bay, standing a little forward of the face.
    p.append(part(s.box(-0.6, 4.4, 2.4, 7.4), 0, 13.0))
    p.append(part(s.box(-0.6, 4.4, 11.0, 16.0), 0, 13.0))
    # The glazed entrance bay between them, set back, and the thin black canopy that runs to it along the wing.
    p.append(part(s.box(0.4, 4.4, 7.4, 11.0), 0, 9.6))
    p.append(part(s.box(-5.5, 0, 7.0, 9.6), 3.3, 3.6))
    # The one-storey gallery wing in the court, with the planted parapet along its court side and the parasols' roof.
    p.append(part(s.box(-15, 0, 0, 7.0), 0, 5.5))
    p.append(part(s.box(-15, 0, 5.6, 7.0), 5.5, 6.2))
    p.append(part(s.box(-15, 0, 0, 0.4), 5.5, 6.2))
    p.append(part(s.box(-15, -14.6, 0, 7.0), 5.5, 6.2))
    o = s.ring([(-15, 0), (31.13, 0.0), (32.05, 24.51), (0.08, 23.69), (0.04, 16.0), (-0.6, 16.0), (-0.6, 7.0), (-15, 7.0)])
    # Its mark: the entrance face as the court sees it, the wing low on the left, the two towers, the brick block.
    mark = ['....##.##..',
            '....##.##..',
            '....##.####',
            '....##.####',
            '....##.####',
            '######.####',
            '######.####',
            '###########']
    # Seen from the court with the fountain, as in the photographs: the camera looks east-southeast at the towers.
    return {'o': [o], 'p': p, 'v': 110, 'g': mark}
