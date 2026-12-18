"""National Gallery, Sofia: Kvadrat 500, 1 19 February St., behind St Alexander Nevsky (former State Printing House,
Friedrich Schwanberg, 1881 to 1883; damaged in the 1944 air raids, rebuilt for the Technical University, which added
the wings that close the block; rebuilt by Nikola Nikolov in the 1980s as the National Gallery for Foreign Art; turned
into one museum block by Yanko Apostolov Architects, competition 2010, built 2012 to 2014, 18,250 m2, opened 2015).

The record's pin and address are Kvadrat 500 (OpenStreetMap relation 2087604, name 'Квадрат 500'), not the former
royal palace on Knyaz Alexander I Square. OpenStreetMap outlines the block well, with its open court and the central
pavilion on the square (assets/buildings/national-gallery-sofia.json), but stands it all at 8 m. Here the outline is
kept and the parts are laid out on it, from: the west front on the square (Wikimedia Commons,
National_Gallery_for_Foreign_Art_Eola.jpg), the architects' photographs of the court and the model seen from above
(ArchDaily 592331), and an old aerial view. Published: the dates, the architects, the area. Estimated: every height,
scaled in the photograph of the west front against the central pavilion's mapped width, 22.5 m: the wings' cornice
18 m under a low slate mansard to 21 m; the central pavilion to 27.5 m with its two small bell domes at the front
corners, 30 m, and spires to 35 m; the corner pavilions' domes and lanterns to 31 m; Apostolov's stone east wing,
four tall storeys, 21.5 m; the glass hall closing the north end of the court, 20 m, under its louvred canopy.

`along` runs north-north-east up the west front, from the south-west corner; `out` runs east-south-east into the
block, away from the square. The open court lies between along = 19 and 74.7, out = 14 and 40.4.
"""


def draw(h):
    s = h.site(10.27, 42.695782, 23.333976)
    part = h.part
    outline = [
        s.ring([(98.2, 0.0), (98.1, 13.9), (92.1, 13.9), (92.1, 63.1), (69.4, 63.1), (69.4, 59.7), (25.6, 59.7),
                (25.6, 60.6), (14.6, 60.7), (14.6, 74.4), (0.0, 74.4), (0.0, 0.0), (37.7, 0.0), (37.6, -2.7),
                (60.2, -2.7), (60.2, 0.1)]),
        s.ring([(74.7, 14.1), (74.7, 40.3), (19.0, 40.4), (19.0, 14.7), (37.6, 14.7), (37.7, 18.9), (60.2, 18.9),
                (60.3, 14.2)]),
    ]
    p = []
    # Schwanberg's printing house: the west wing on the square, three tall storeys under a low slate mansard.
    p.append(part(s.box(0, 98.2, 0, 14.2), 0, 21.0, 3.0, 'mansard'))
    # The central pavilion, standing forward of the front and into the court, under its tall mansard,
    # with the arched gable in the middle of the front.
    p.append(part(s.ring([(37.7, 18.9), (37.6, -2.7), (60.2, -2.7), (60.2, 18.9)]), 0, 27.5, 5.0, 'mansard'))
    p.append(part(s.box(45.0, 53.0, -2.7, 2.0), 22.5, 28.5, 2.5, 'gabled'))
    # Its two small bell domes at the front corners, and their spires.
    for a in (39.8, 58.0):
        p.append(part(s.circle(a, -0.5, 2.6, 16), 22.5, 30.0, 4.5, 'dome'))
        p.append(part(s.circle(a, -0.5, 0.35, 8), 30.0, 35.0, 5.0, 'cone'))
    # The corner pavilions, each under a bell dome with a lantern; the north one stands out past the north wing.
    for a0, a1 in ((0, 14.6), (83.6, 98.2)):
        ac = (a0 + a1) / 2
        p.append(part(s.box(a0, a1, 0, 14.4), 0, 27.5, 7.0, 'dome'))
        p.append(part(s.circle(ac, 7.2, 1.6, 12), 27.0, 31.0, 1.4, 'dome'))
        p.append(part(s.circle(ac, 7.2, 0.3, 8), 31.0, 34.0, 3.0, 'cone'))
    # The Technical University wing along the south side, running out past the east wing.
    p.append(part(s.ring([(0, 14.2), (0, 74.4), (14.6, 74.4), (14.6, 60.7), (19.0, 60.7), (19.0, 14.2)]), 0, 20.0))
    # Apostolov's stone east wing across the court, four tall storeys.
    p.append(part(s.ring([(14.6, 40.4), (14.6, 60.7), (25.6, 60.6), (25.6, 59.7), (69.4, 59.7), (69.4, 63.1),
                          (92.1, 63.1), (92.1, 40.4)]), 0, 21.5))
    # The north wing behind the glass hall.
    p.append(part(s.box(86.0, 92.1, 14.2, 40.4), 0, 21.0))
    # The glass hall closing the north end of the court, and its louvred canopy reaching out over the court.
    p.append(part(s.box(74.7, 86.0, 14.2, 40.4), 0, 20.0))
    p.append(part(s.box(71.5, 90.0, 13.8, 40.8), 20.0, 20.8))
    # Its mark: the west front, the central pavilion with its two small domes and spires, the corner domes.
    mark = ['...#...#...',
            '..###.###..',
            '..#######..',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    # Seen from St Alexander Nevsky Square, looking east-south-east at the front with the central pavilion.
    return {'o': outline, 'p': p, 'v': 100, 'g': mark}
