"""Palazzo Madama, Piazza Castello, Turin (the castle of the Acaja, built about the Roman Porta Decumana from the
late 13th century and squared with four round corner towers by Ludovico d'Acaja in the 15th; the court covered for
Christine of France in 1637; the west front by Filippo Juvarra, drawn 1716 to 1718 and built to 1721, never finished
past this one block).

OpenStreetMap maps the palace as one outline (way 154342592, building=castle) and no heights; that outline is kept as
`o` and matches the satellite image. The volumes are stood on it: Juvarra's white stone block along the whole west
front, flat behind its balustrade; the two lower plain wings that join its back corners to the castle; the brick
castle with its hipped roofs and the raised roof over the covered court; the two tall round towers on the east side
(drawn where the outline draws them) and the tops of the two west towers, which rise just above Juvarra's
balustrade.
Sources: it.wikipedia and en.wikipedia (four cylindrical corner towers; the court cover rising one storey above the
rest; the front one bay deep, with a balustrade, vases and statues), a report on the 2022 to 2024 restoration
(scaffold tour to 28 m), photographs on Wikimedia Commons (the front square on, twice, and from both corners; the east
side with both towers from Via Po; a tower close up; the north side; a 1930s view from the Torre Littoria looking
north-east over the front and the south-east tower) and the Esri satellite image (the west tower roofs, the grey roof
behind the balustrade, the court roof).
Published: nothing in metres; the plan is OpenStreetMap's. Estimated from the photographs, scaled from the outline
(front 63 m, east towers 12 m across and 45 m apart): the front's cornice at 23 m and balustrade at 27.5 m, nine bays
with the middle three on columns standing slightly forward; the block about 16 m deep (satellite); the side wings
eaves 17 m, roofs to 20; the castle's eaves 23.5 m, roof ridge 28; the court cover walls to 27, ridge 30.5; the east
towers 31 m to the arched top gallery, gallery to 35, low cone to 38.5; the west towers' drums (about 10 m across, at
along 16 and 46, out 17, from the satellite) to 29.5, cones to 32.5.
`along` runs north-north-east along Juvarra's front, from its south corner (0) to its north corner (63); `out` runs
east-south-east from the front (0) back through the castle to the east towers (out 55).
"""

OUTLINE = [[
    [7.6859749, 45.0712275], [7.6859385, 45.0711781], [7.6859072, 45.0711356], [7.6861812, 45.0710409],
    [7.6861877, 45.0710506], [7.6862016, 45.0710611], [7.6862288, 45.0710714], [7.6862567, 45.0710736],
    [7.6862869, 45.0710676], [7.6863088, 45.0710556], [7.686324, 45.0710381], [7.6863288, 45.071016],
    [7.6863206, 45.070994], [7.6863051, 45.0709792], [7.6862763, 45.0709668], [7.6862477, 45.0709639],
    [7.6862257, 45.0709669], [7.686199, 45.070978], [7.6861936, 45.0709825], [7.6860983, 45.0708479],
    [7.6860041, 45.070715], [7.6860334, 45.0707092], [7.6860553, 45.0706972], [7.6860705, 45.0706797],
    [7.6860753, 45.0706576], [7.6860671, 45.0706356], [7.6860516, 45.0706208], [7.6860228, 45.0706084],
    [7.6859942, 45.0706055], [7.6859722, 45.0706085], [7.6859455, 45.0706196], [7.685932, 45.0706308],
    [7.6859209, 45.0706513], [7.6859215, 45.0706603], [7.685689, 45.0707584], [7.6856405, 45.0707789],
    [7.6856145, 45.0707461], [7.6855554, 45.0707639], [7.6855322, 45.0707283], [7.6854488, 45.0707576],
    [7.6854583, 45.0707709], [7.6854184, 45.0707861], [7.6853211, 45.0708231], [7.6855084, 45.0710729],
    [7.6856956, 45.0713226], [7.6857993, 45.0712861], [7.6858061, 45.0712956], [7.6859171, 45.0712559],
    [7.6859127, 45.0712498], [7.6859749, 45.0712275]]]


def draw(h):
    s = h.site(27.8, 45.0708231, 7.6853211)     # the south corner of Juvarra's front
    part = h.part
    p = []

    # Juvarra's block: the front to the cornice and the balustrade above it, flat behind; the returns' end bays
    # stand out from the sides between out 9 and 19.6, as the outline draws them.
    front = s.ring([(0, 0), (63, 0), (63.1, 9.2), (64.4, 9.2), (64.5, 16), (-1.7, 16), (-1.8, 12.3), (-0.1, 8.7)])
    p.append(part(front, 0, 27.5))
    p.append(part(s.box(-1.8, 0, 16, 19.6), 0, 23))
    p.append(part(s.box(63.7, 64.5, 16, 19), 0, 23))
    # The middle three bays on their columns, a little forward of the rest.
    p.append(part(s.box(21, 42, -1.2, 0), 0, 23))
    p.append(part(s.box(21, 42, -1.2, 0.5), 23, 27.5))

    # The plain wings that join the back corners of the block to the castle.
    p.append(part(s.ring([(52.3, 16), (63.7, 16), (63.7, 19), (63.8, 24.5), (52.3, 24.5)]), 0, 20, 3, 'hipped'))
    p.append(part(s.ring([(-1.6, 16), (7.4, 16), (7.4, 24.5), (3.2, 24.4), (2.8, 19.4), (-1.6, 19.6)]), 0, 20, 3,
                  'hipped'))

    # The castle: brick walls about the covered court, hipped roofs; the walls follow the outline to the towers.
    castle = s.ring([(7.4, 16), (52.3, 16), (52.3, 24.5), (53.0, 48.5), (47.7, 52.4), (30.9, 52.8), (14.4, 53.1),
                     (6.0, 50.2), (7.1, 28.9), (7.4, 24.5)])
    p.append(part(castle, 0, 28, 4.5, 'hipped'))
    # The 1637 cover of the court, a storey higher, its roof's ridge running east to west.
    p.append(part(s.box(19, 41, 22, 46), 23.5, 30.5, 3.5, 'hipped'))

    # The east towers: drum, the arched gallery standing out at the top, a low cone.
    for a, o in ((53.4, 54.6), (8.6, 56.0)):
        p.append(part(s.circle(a, o, 6.1, 24), 0, 31))
        p.append(part(s.circle(a, o, 6.6, 24), 31, 35))
        p.append(part(s.circle(a, o, 7.0, 24), 35, 38.5, 3.5, 'cone'))
    # The west towers, inside the building: only their tops show above the balustrade.
    for a, o in ((46, 17), (16, 17)):
        p.append(part(s.circle(a, o, 5.0, 20), 20, 29.5))
        p.append(part(s.circle(a, o, 5.5, 20), 29.5, 32.5, 3, 'cone'))

    # Its mark: Juvarra's front with its balustrade and statues, the tower tops behind it at both ends.
    mark = ['#.........#',
            '##.......##',
            '##.#.#.#.##',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The front faces west-north-west onto the Piazza Castello and Via Garibaldi: the camera looks east-south-east.
    return {'o': OUTLINE, 'p': p, 'v': 118, 'g': mark}
