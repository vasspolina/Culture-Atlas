"""Montresso Art Foundation, Jardin Rouge, Jnane Al'ahmar Ouidane, Douar Ouled Zbir, on the road to Fes east of
Marrakech: Jean-Louis Haguenauer's artists' residency (land bought 2002, opened 2009). Haguenauer, who has no
architectural training, designed the buildings himself, among them the 1,300 m2 exhibition space of 2016 (Arterritory,
2020). The foundation now lists nine studios (montresso.com).

Where it stands: the record's pin (31.745, -7.87) is a rounded figure about 15 km from the site. The address is
montresso.com's own (contact page and FAQ). GeoNames puts several Douar Oulad Zbir points at about 31.61-31.63 N,
7.81-7.86 W. Google's place for the foundation has the plus code J58J+V38 (31.6167, -7.8140), which falls on a gravel
pit beside the road. About 400 m southwest of that point, Esri World Imagery shows a walled compound in olive groves,
and its layout matches the site plan on montresso.com (assets/img/amap.png): a long bar at a slant along the south
edge (red studio cells in the west, then a taller box, then a wing with a long open slot), an L-shaped red block to
the northwest, a small square building round a courtyard to the northeast, a square pavilion on the axis between them,
and steps and a basin between the pavilion and the bar. The OpenStreetMap node "Foundation Montresso - Jardim Rouge"
(31.6478, -7.9047, beside the RN8 at M'Hamdia) has nothing like this near it and is taken to be misplaced.

Photographs: montresso.com's banner (a tall box of rough red render with a René Char text in steel and a glazed slit
at its foot; beyond it a plaza, steps, the pavilion and low brick walls carrying large letters) and its "l'agora"
picture (taken from the passage through the bar, looking north past a fountain basin and a carved column, up steps,
to the pavilion: a square block of pink render with its corners raised in points and a tall door, flanked by the
lettered brick walls); Arterritory's photographs by Cyril Boixel (a crenellated block above the olive trees, a
pointed tower in the garden). No dimensions are published apart from the 1,300 m2. The plan is measured from the
imagery at about 0.5 m a pixel: the bar is about 92 by 11 to 17 m; its parts and the northern buildings are placed
from the same image. All heights are estimates: studio cells 4.5 m, the box 7 m, the slotted wing 5 m with a 6 m east
end, the L block 5.5 m with its north wing 6.5 m, the courtyard building 4 m, the pavilion 6 m to its parapet and
7.2 m at its raised corners, with its door as scale. The basin, steps, lettered walls, the column and the garden
tower are not drawn. The imagery may predate parts of the site, the pavilion among them.

Two frames: for the bar, `along` runs east-southeast (bearing 110.3) along its north wall from its northwest
corner, and `out` runs south-southwest across it. For the northern buildings, `along` runs a little south of east
(bearing 97) from the centre of the pavilion, and `out` runs south (negative `out` is north of the pavilion).
"""


def draw(h):
    s = h.site(110.3, 31.614625, -7.818505)     # the bar, from its northwest corner
    n = h.site(97, 31.614772, -7.817894)        # the northern buildings, from the pavilion's centre
    part = h.part
    p = []
    # The long bar along the south edge. West: the row of studio cells under red roofs.
    p.append(part(s.ring([(0, 0), (45, 0), (45.8, 9.6), (0.2, 11.3)]), 0, 4.5))
    # A narrow passage through the bar, open (the axis the agora photograph looks along), then the tall box of rough
    # red render, standing out a little to the north and to the south of the bar.
    p.append(part(s.box(47.5, 55.6, -4.2, 12.5), 0, 7.0))
    # The east wing: walls around a long open slot, and a taller block at the east end.
    p.append(part(s.box(55.6, 82.4, -1.8, 4.5), 0, 5.0))
    p.append(part(s.box(55.6, 82.4, 8.0, 11.9), 0, 5.0))
    p.append(part(s.box(55.6, 60.5, 4.5, 8.0), 0, 5.0))
    p.append(part(s.box(82.4, 92.4, -1.0, 11.2), 0, 6.0))
    # Northwest: the L-shaped red block, a long range and a wing running north from its west end.
    p.append(part(n.box(-43.0, -16.5, -14.6, -6.4), 0, 5.5))
    p.append(part(n.box(-40.2, -32.2, -24.4, -14.6), 0, 6.5))
    # Northeast: the small square building round a courtyard.
    p.append(part(n.box(11.5, 22.5, -12.7, -10.0), 0, 4.0))
    p.append(part(n.box(11.5, 22.5, -6.2, -3.3), 0, 4.0))
    p.append(part(n.box(11.5, 14.4, -10.0, -6.2), 0, 4.0))
    p.append(part(n.box(19.4, 22.5, -10.0, -6.2), 0, 4.0))
    # The pavilion on the axis: a square block, its four corners raised in points above the parapet.
    p.append(part(n.box(-3.8, 3.5, -4.2, 4.0), 0, 6.0))
    for a, o in ((-3.8, -4.2), (2.3, -4.2), (2.3, 2.8), (-3.8, 2.8)):
        p.append(part(n.box(a, a + 1.2, o, o + 1.2), 6.0, 7.2, 1.2, 'pyramidal'))
    outline = [s.ring([(0, 0), (45, 0), (45.8, 9.6), (0.2, 11.3)]),
               s.ring([(47.5, -4.2), (55.6, -4.2), (55.6, -1.8), (82.4, -1.8), (82.4, -1.0), (92.4, -1.0),
                       (92.4, 11.2), (82.4, 11.2), (82.4, 11.9), (55.6, 11.9), (55.6, 12.5), (47.5, 12.5)]),
               n.ring([(-43.0, -14.6), (-40.2, -14.6), (-40.2, -24.4), (-32.2, -24.4), (-32.2, -14.6),
                       (-16.5, -14.6), (-16.5, -6.4), (-43.0, -6.4)]),
               n.box(11.5, 22.5, -12.7, -3.3),
               n.box(-3.8, 3.5, -4.2, 4.0)]
    # Its mark: the agora view, the pavilion with its pointed corners and tall door between the lettered walls, the
    # steps below it and the fountain basin in front.
    mark = ['...#...#...',
            '...#####...',
            '...#####...',
            '...##.##...',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '..#######..',
            '.#########.',
            '...#.#.#...',
            '..#######..']
    # Seen from the passage through the bar: the camera looks north up the axis at the pavilion.
    return {'o': outline, 'p': p, 'v': 10, 'g': mark}
