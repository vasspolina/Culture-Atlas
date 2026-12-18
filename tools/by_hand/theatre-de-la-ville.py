"""Theatre de la Ville (Theatre Sarah-Bernhardt), 2 place du Chatelet (Gabriel Davioud, 1860 to 1862; rebuilt inside
after the fire of 1871, 1874; auditorium remade by Valentin Fabre and Jean Perrottet, 1967 to 1968; restored 2016 to
2023). Facade and roof listed in 1990.

From the views across the Seine from the south-west and of the quai de Gesvres front (Wikimedia Commons,
"Theatre Sarah-Bernhardt 1.jpg" and "DSC 7140-theatre-de-la-Vill.jpg") and OpenStreetMap's outline, which is right:
a square block about 42 m along the place by 45 m deep, an arcade and four storeys to a cornice, with a low slate roof;
out of it, set back about 7 m from the place and 8 m from the quai and flush with the back wall, the auditorium's
upper storey with its row of oculi, under a curved hipped zinc roof that carries an octagonal lantern; and small
glazed cafe fronts at the two corners on the place; chimney stacks stand on the low roof of the quai side (the north
side was not seen, so none are drawn there). No heights are published: the cornice (19.5 m), the upper
storey's cornice (25.5 m), its ridge (29.5 m) and the lantern (to 33.2 m) are scaled from the photographs, with the
46 m quai front as the measure. `along` runs up the place du Chatelet front, from the quai corner north-north-east to
the avenue Victoria corner; `out` runs from that front into the building, east-south-east, to the rue Adolphe-Adam side
at out = 45.
"""


def draw(h):
    s = h.site(21.5, 48.857186, 2.347681)
    part = h.part
    p = []
    # The block: arcade and four storeys to the cornice, its low slate roof hidden under the upper storey in the middle.
    block = s.ring([(0.0, 0.0), (41.6, -0.3), (40.8, 44.9), (-1.2, 44.1)])
    p.append(part(block, 0, 19.5))
    p.append(part(block, 19.5, 24.0, 4.5, 'hipped'))
    # The auditorium's upper storey with the oculi, set back from the place and the quai, flush with the back wall.
    upper = s.ring([(8.3, 6.7), (33.5, 7.3), (32.5, 45.0), (7.5, 44.5)])
    p.append(part(upper, 0, 25.5))
    # Its curved hipped zinc roof, the ridge running back from the place.
    p.append(part(upper, 25.5, 29.5, 4.0, 'hipped'))
    # The octagonal lantern on the ridge, under a low pointed cap.
    p.append(part(s.circle(20.2, 24.0, 2.3, 8), 28.8, 31.8))
    p.append(part(s.circle(20.2, 24.0, 2.6, 8), 31.8, 33.2, 1.4, 'pyramidal'))
    # The chimney stacks on the low roof of the quai side, where the quai photograph shows them.
    for o in (7.5, 14.0, 18.0, 28.5, 39.5):
        p.append(part(s.box(3.2, 4.4, o - 0.8, o + 0.8), 19.5, 22.5))
    # The glazed cafe fronts at the two corners on the place, as OpenStreetMap maps them.
    p.append(part(s.ring([(8.0, -0.3), (8.0, -2.2), (-1.6, -1.9), (-1.9, 11.2), (-0.2, 11.3), (0.0, 0.0)]), 0, 3.2))
    p.append(part(s.ring([(33.7, -0.1), (41.6, -0.3), (41.5, 8.2), (44.2, 8.2), (44.2, -2.2), (43.3, -3.0),
                          (33.6, -2.7)]), 0, 3.2))
    # The ground it covers: OpenStreetMap's outline, cafe fronts included.
    outline = s.ring([(-0.9, 44.4), (-0.2, 11.3), (-1.9, 11.2), (-1.6, -1.9), (8.0, -2.2), (8.1, 0.0), (33.7, -0.1),
                      (33.6, -2.7), (43.3, -3.0), (44.2, -2.2), (44.2, 8.2), (41.5, 8.2), (40.6, 45.2)])
    # Its mark: the front on the place, the lantern over the upper storey's oculi, the loggia over the tall arches.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the place du Chatelet, a little from the Seine side: the camera looks east at the arcaded front.
    return {'o': [outline], 'p': p, 'v': 80, 'g': mark}
