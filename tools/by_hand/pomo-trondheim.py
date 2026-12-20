"""PoMo (Post Office Modern), Dronningens gate 10, Trondheim: the former head post office (Karl Norum, 1911; museum
conversion by Erik Langdalen with interiors by India Mahdavi, opened February 2025).

PoMo fills the whole building (4,000 m2 from basement to fourth floor, per designboom and Wallpaper), so the whole
building is drawn. Sources: two photographs of the Dronningens gate front published by designboom (October 2024: a
straight-on view of the full facade and a closer view of the roof), and OpenStreetMap way 89345081 (bygningsnr
182167304), whose outline is kept as the ground: about 31 m along Dronningens gate and 28 m deep, the rounded corner
at Apotekerveita where the turret stands. The photographs show a granite and green plaster front of four storeys under
a slate roof: a tall gabled granite pavilion in the middle with the clock and a spire, a narrower gabled pavilion at the
west end, and a round granite turret on the east corner with a copper bell roof, lantern and finial. No heights are
published; all are scaled from the straight-on photograph against the 31 m frontage: cornice about 19.5 m, middle gable
25 m, its spire about 30 m, turret finial about 29 m, west gable 21 m. The roof over the back and any court are not
seen in the photographs; the whole block is given one slate roof with a flat top (mansard, 3.3 m), kept below the
gables as the photographs show. Ugo Rondinone's rainbow sign on the roof is an artwork and is left out. `along` runs east along Dronningens gate; `out` runs south,
towards the street; the frontage is at out = 11.8, the plot from along = -17.6 (west neighbour) to 13.7 (Apotekerveita).
"""

# OpenStreetMap way 89345081, metres east / north of the pin.
RING = [(-17.4, 16.5), (-17.4, 15.6), (-17.1, 15.5), (-17.3, 7.5), (-17.9, -8.4), (-17.8, -11.5), (-15.8, -11.5),
        (-14.5, -11.6), (-13.7, -11.5), (-3.8, -11.8), (-0.6, -11.8), (-0.6, -12.6), (0.9, -12.6), (2.4, -12.6),
        (2.4, -11.8), (5.6, -11.9), (10.1, -11.9), (10.7, -12.1), (11.2, -12.1), (11.7, -12.0), (12.2, -11.8),
        (12.8, -11.3), (13.2, -10.8), (13.5, -10.2), (13.5, -9.6), (13.4, -8.9), (13.4, -7.0), (13.7, 1.6), (14.3, 9.8),
        (14.7, 16.6), (5.3, 16.7), (5.3, 16.9), (2.6, 16.5), (-2.5, 16.6), (-2.5, 16.1)]


def draw(h):
    s = h.site(90)
    part = h.part
    ground = s.ring([(e, -n) for e, n in RING])
    p = []
    # The block: four storeys to the cornice, then one slate roof with a flat top.
    p.append(part(ground, 0, 19.5))
    p.append(part(s.box(-17.6, 13.4, -16.5, 11.8), 19.5, 22.8, 3.3, 'mansard'))
    # The middle pavilion: granite, a step forward of the front, its gable to the street with the clock, and the spire.
    p.append(part(s.box(-3.0, 6.6, 0.0, 12.4), 0, 25.0, 5.5, 'gabled'))
    p.append(part(s.box(1.5, 2.1, 11.6, 12.2), 24.0, 30.0, 6.0, 'pyramidal'))
    # The west pavilion: a narrow granite bay with its own small gable.
    p.append(part(s.box(-17.6, -12.6, 2.0, 11.9), 0, 21.0, 2.5, 'gabled'))
    # The corner turret on Apotekerveita: a granite drum, a copper bell roof, a lantern, a small cap and the finial.
    ta, to = 10.8, 9.3
    p.append(part(s.circle(ta, to, 3.0, 24), 0, 19.8))
    p.append(part(s.circle(ta, to, 3.2, 24), 19.8, 23.6, 3.4, 'onion'))
    p.append(part(s.circle(ta, to, 1.4, 16), 23.6, 25.0))
    p.append(part(s.circle(ta, to, 1.7, 16), 25.0, 26.4, 1.4, 'dome'))
    p.append(part(s.circle(ta, to, 0.25, 8), 26.4, 29.0, 2.6, 'cone'))
    # Its mark: the front, the spired middle gable, the small west gable and the bell-roofed turret on the right.
    mark = ['.....#...#.',
            '.....#..###',
            '....###.###',
            '#..#####.#.',
            '###########',
            '###########',
            '###########',
            '#####.#####']
    # Seen from Dronningens gate a little to the east, so the front and the corner turret both show.
    return {'o': [ground], 'p': p, 'v': 345, 'g': mark}
