"""Musée de la Faïence et des Beaux-Arts Frédéric Blandin, 16 rue Saint-Genest, Nevers.

Several joined buildings, old and new: the long tiled range of the abbey of Notre-Dame, the Hôtel Roussignhol (1810, under a slate
hipped roof), a tiled wing running north from them with a low glazed hall, a slate-roofed link, and on the street the wooden entrance
pavilion with its steep slates, open clerestory and flat-roofed porch. The stone house north of the gate belongs to it too.

Sources: the architects' roof and floor plans (pictures from d'architectures seen as search thumbnails) for what belongs to the
museum; IGN LiDAR HD for heights and for the walls mapped short or not at all; OpenStreetMap's outlines for the rest; the IGN aerial;
photographs from the street, with the museum's sign, and from the garden (nevers-tourisme.com, my-loire-valley.com, varinavolk.com).
Measured above the street (182.6 m above sea) at the entrance: pavilion 7.2, its porch 3.1; link 9.2; hôtel eaves 8.4, ridge 13.0;
long range eaves 4.3 to 5.2, ridges 12.9 and 12.3; tiled wing 9.4; house eaves 8.5, ridge 12.1. The garden lies 3.7 m below the
street, so seen from there the walls are that much higher than drawn. The pavilion's profile (slates from 2.5 to 6.0, the
clerestory leaning out above) is read from a square-on photograph of its street end, scaled to the scan. Left out: chimneys, balcony, street fence, the small bays; the porch is drawn closed, as its slats show it.

`along` runs east-north-east towards the street, `out` south-south-east, from a point near the middle of the group.
"""


def draw(h):
    s = h.site(61.7, 46.98618, 3.154608)
    p = []

    def half(edge, line, low, high):
        """walls up to the eaves on one side of a ridge, and the roof plane over them"""
        p.append(h.part(s.ring([edge[0], edge[1], line[1], line[0]]), 0, low))
        p.append(s.slope(edge, line, low, high))

    # the abbey range, in two roofs
    half([(-43.7, -0.3), (-21.8, -0.3)], [(-43.7, 4.6), (-21.8, 4.6)], 5.2, 12.9)
    half([(-43.7, 10.1), (-21.8, 10.1)], [(-43.7, 4.6), (-21.8, 4.6)], 4.7, 12.9)
    half([(-21.8, -1), (-1, -1)], [(-21.8, 3.7), (-1, 3.7)], 4.6, 12.3)
    half([(-21.8, 9.4), (-2.9, 9.4)], [(-21.8, 3.7), (-2.9, 3.7)], 4.4, 12.3)
    # Hôtel Roussignhol
    p.append(h.part(s.ring([(-3.1, 0.2), (10.8, 0), (11.3, 16), (-2.6, 16.6)]), 0, 13, 4.6, 'hipped'))
    # tiled wing to the north, its small side building, the glazed hall
    half([(2.5, -24.4), (2.5, -11.5)], [(-2.5, -22.5), (-2.5, -11.5)], 6.4, 9.4)
    half([(-7.7, -19.9), (-7.7, -0.8)], [(-2.5, -22.5), (-2.5, -0.8)], 4.8, 9.4)
    p.append(h.part(s.box(-10.4, -7.7, -18, -12.2), 0, 5.5, 0.6, 'hipped'))
    p.append(s.slope([(-16.8, -11.3), (-16.8, -0.8)], [(-7.7, -11.3), (-7.7, -0.8)], 0.1, 1.5))
    # slate-roofed link
    half([(-2.5, -11.6), (20.8, -11.6)], [(-2.5, -2.7), (20.8, -2.7)], 6.3, 9.2)
    half([(-2.5, 0.2), (20.8, -0.3)], [(-2.5, -2.7), (20.8, -2.7)], 7.4, 9.2)
    # entrance pavilion: south slope, clerestory leaning out over it in steps, north slope; the porch beside it
    half([(20.8, -0.4), (34.2, -1)], [(20.8, -2.9), (34.2, -3.3)], 2.5, 6)
    for back, low, high in ((3.0, 0, 6.3), (2.6, 6.3, 6.8), (2.2, 6.8, 7.2)):
        p.append(h.part(s.ring([(20.8, 0.1 - back), (34.2, -0.3 - back), (34.2, -4.3), (20.8, -4)]), low, high))
    half([(20.8, -6.5), (34.2, -6.8)], [(20.8, -4), (34.2, -4.3)], 2.9, 7.2)
    p.append(h.part(s.ring([(21.6, -11.8), (34, -12.3), (34.2, -6.8), (21.2, -6.5)]), 0, 3.1))
    # the stone house: gable at the back, hip to the street
    sw, se, ne, nw, r0, r1 = (20.7, -20.3), (33.9, -18.8), (33.7, -24.8), (21.3, -26.4), (21, -23.4), (30.6, -22.1)
    p.append(h.part(s.ring([sw, se, ne, nw]), 0, 8.4))
    p += [s.slope([sw, se], [r0, r1], 8.4, 12.1), s.slope([nw, ne], [r0, r1], 8.4, 12.1),
          s.slope([ne, se], [(30.6, -22.2), (30.6, -22)], 8.4, 12.1)]
    o = [(-43.7, -0.3), (-43.7, 10.1), (-21.8, 10.1), (-21.8, 9.4), (-2.9, 9.4), (-2.6, 16.6), (11.3, 16), (10.8, 0), (34.2, -1.2), (34, -12.3),
         (21.6, -11.8), (2.5, -11.6), (2.5, -24.4), (-7.7, -19.9), (-7.7, -18), (-10.4, -18), (-10.4, -11.3), (-16.8, -11.3), (-16.8, -0.8)]
    return {'o': [s.ring(o), s.ring([sw, se, ne, nw])], 'p': p, 'v': 275, 'g': [
        '....##.....',
        '....###....',
        '....####...',
        '...######..',
        '...#######.',
        '..########.',
        '###########',
        '###########',
        '#######.#.#',
        '#######.#.#',
    ]}
